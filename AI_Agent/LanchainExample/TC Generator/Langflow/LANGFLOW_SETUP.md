# BDD Gherkin Generator — Langflow Setup Guide

## Prerequisites

```bash
# 1. Install Langflow
pip install langflow

# 2. Pull Ollama models
ollama pull mistral
ollama pull nomic-embed-text

# 3. Start Ollama (if not running)
ollama serve

# 4. Start Langflow
langflow run
# → opens http://localhost:7860
```

---

## Project files

| File | Purpose |
|---|---|
| `bdd_gherkin_langflow.json` | Import this into Langflow as a new flow |
| `swagger_parser_component.py` | Custom component — Swagger → Documents |
| `bdd_prompt_builder_component.py` | Custom component — builds Gherkin prompt |

---

## Import steps

1. Open **http://localhost:7860**
2. Click **New Flow → Import**
3. Select `bdd_gherkin_langflow.json`
4. Copy `swagger_parser_component.py` and `bdd_prompt_builder_component.py`
   into Langflow's custom components folder:
   - Default path: `~/.langflow/components/`
   - Or set via env: `LANGFLOW_COMPONENTS_PATH=/your/path`
5. Restart Langflow — the two custom nodes will appear in the sidebar

---

## Node-by-node configuration

### Swagger loader
- Upload `swagger.json` **or** paste a URL (e.g. Petstore)
- Both inputs are optional — whichever is connected wins

### Text splitter
- `chunk_size = 1000` · `chunk_overlap = 150` (safe defaults)
- Increase chunk_size for very verbose specs

### Ollama embeddings
- Model: `nomic-embed-text` (fast, accurate, 768-dim)
- Base URL: `http://localhost:11434`

### Chroma vector store
- `persist_directory = ./chroma_swagger_db`
- `search_type = mmr` (Max Marginal Relevance — diverse retrieval)
- `number_of_results = 5`

### BDD Prompt Builder (custom)
- Receives `rag_context` from Chroma retriever output
- Receives `endpoint`, `http_method`, `test_notes` from user input nodes
- Outputs the full formatted Gherkin prompt

### Ollama LLM
- Model: `mistral` (or `llama3`, `codellama`)
- `temperature = 0.2` — deterministic, structured output
- `num_predict = 2048`

---

## Running the flow

1. Click the **Swagger file loader** node → upload your spec
2. Fill in **API endpoint** node: e.g. `/users/{id}`
3. Fill in **HTTP method** node: e.g. `GET`
4. (Optional) Fill in **Test notes**: edge cases, auth rules
5. Click **▶ Run** (top right)
6. The **Gherkin .feature output** node shows the generated test cases

---

## Re-using the vector store

Once embedded, you can skip re-indexing:
- Disconnect the Swagger loader and text-splitter nodes
- Keep the Chroma node pointing at the same `persist_directory`
- Langflow will load from disk automatically

---

## Switching LLM models

In the **Ollama LLM** node, change `model` to:
- `llama3` — better reasoning, slightly slower
- `codellama` — tuned for code/structured output
- `mistral` — fastest, default recommendation

---

## Output

The flow outputs a Gherkin `.feature` file like:

```gherkin
@regression
Feature: GET /users/{id} — User retrieval

  Background:
    Given the API base URL is "https://api.example.com/v1"
    And I have a valid JWT bearer token

  @smoke @positive
  Scenario: Successfully retrieve an existing user
    Given a user with ID "usr_abc123" exists in the system
    When I send a GET request to "/users/usr_abc123"
    Then the response status code should be 200
    And the response body should contain "id": "usr_abc123"

  @negative
  Scenario: Return 404 for non-existent user
    When I send a GET request to "/users/nonexistent-999"
    Then the response status code should be 404
    And the response body should contain "error": "User not found"

  @negative
  Scenario: Return 401 for missing authentication
    Given I do not include an Authorization header
    When I send a GET request to "/users/usr_abc123"
    Then the response status code should be 401

  @negative
  Scenario Outline: Return 400 for invalid user ID format
    When I send a GET request to "/users/<id>"
    Then the response status code should be 400

    Examples:
      | id        |
      | 0         |
      | -1        |
      | abc!@#    |
      | 99999999999999 |
```
