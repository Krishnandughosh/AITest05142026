from langchain_ollama import ChatOllama

try:
    llm = ChatOllama(
        base_url="http://localhost:11434",
        model="gpt-oss:20b-cloud",
    )
    print("ChatOllama initialized.")
    
    print("Invoking model...")
    response = llm.invoke("Hello, how are you?")
    
    print("Model response:")
    print(response.content)
    
except Exception as e:
    print(f"An error occurred: {e}")
