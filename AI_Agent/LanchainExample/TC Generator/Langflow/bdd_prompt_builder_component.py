"""
Langflow Custom Component — BDD Gherkin Prompt Builder
------------------------------------------------------
Builds the structured prompt sent to the Ollama LLM node.
Receives the RAG context (retrieved chunks) + user instruction
(endpoint / method / notes) and outputs the final prompt string.
"""

from langflow.custom import Component
from langflow.inputs import StrInput, MultilineInput
from langflow.template import Output
from langflow.schema import Data


BDD_SYSTEM_PROMPT = """You are an expert Software Development Engineer in Test (SDET)
specialising in Behaviour-Driven Development (BDD). Your task is to generate
comprehensive Gherkin feature file test cases for a REST API endpoint.

Use the API context below (retrieved from the Swagger/OpenAPI spec) and the
user instruction to produce well-structured Gherkin scenarios.

=== SWAGGER CONTEXT ===
{context}
=======================

=== USER INSTRUCTION ===
{question}
========================

RULES:
1. Output ONLY a valid Gherkin .feature file — no markdown fences, no commentary.
2. Start with: Feature: <feature name>
3. Include a Background: section if auth / common headers are needed.
4. Write scenarios for:
   a) Happy path (200/201) with valid inputs
   b) Validation errors (400) — missing/invalid required fields
   c) Authentication / Authorisation failures (401 / 403)
   d) Not Found (404) — if applicable
   e) Edge cases and boundary values
   f) Scenario Outline with Examples table for data-driven cases
5. Use Given / When / Then / And / But correctly.
6. Tag each scenario: @smoke, @regression, @negative, @positive as appropriate.
7. Use realistic example data — not placeholders like \"<value>\".
8. Follow Gherkin format strictly.

Generate the Gherkin feature file now:"""


class BDDPromptBuilderComponent(Component):
    display_name = "BDD Prompt Builder"
    description  = (
        "Combines RAG-retrieved Swagger context with the user's endpoint/method "
        "instruction to build the final BDD Gherkin generation prompt."
    )
    icon = "file-text"

    inputs = [
        StrInput(
            name="rag_context",
            display_name="RAG context (from retriever)",
            required=True,
            info="Concatenated retrieved document chunks from ChromaDB",
        ),
        StrInput(
            name="endpoint",
            display_name="API endpoint",
            required=True,
            placeholder="/users/{id}",
        ),
        StrInput(
            name="http_method",
            display_name="HTTP method",
            required=True,
            placeholder="GET",
        ),
        MultilineInput(
            name="test_notes",
            display_name="Test notes / hints (optional)",
            required=False,
            placeholder="# Edge cases, special auth rules, boundary values ...",
        ),
    ]

    outputs = [
        Output(
            display_name="Formatted BDD prompt",
            name="prompt",
            method="build_prompt",
        )
    ]

    def build_prompt(self) -> Data:
        user_instruction = (
            f"Generate BDD Gherkin test cases for:\n"
            f"  HTTP Method : {self.http_method}\n"
            f"  Endpoint    : {self.endpoint}\n"
        )
        if self.test_notes:
            user_instruction += f"\nAdditional test notes:\n{self.test_notes}\n"

        full_prompt = BDD_SYSTEM_PROMPT.format(
            context=self.rag_context,
            question=user_instruction,
        )
        return Data(text=full_prompt)
