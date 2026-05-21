import os
from collections import defaultdict

# --- Mock Data Store (simulating a knowledge base) ---
# In a real system, this would be a vector database or search index.
knowledge_base = {
    "company_policy_v1.txt": [
        "Our company policy states that all employees must complete mandatory training by the end of Q3.",
        "Remote work is permitted with manager approval and a designated workspace.",
        "Travel expenses require pre-approval and submission of itemized receipts."
    ],
    "product_faq.txt": [
        "The product supports integration with Salesforce and HubSpot.",
        "Our latest version, v2.1, includes enhanced security features.",
        "Customer support is available 24/7 via email and phone."
    ]
}

# --- Mock LLM (simulating a language model) ---
# In a real system, this would be an API call to OpenAI, Anthropic, etc.
def mock_llm_generate(prompt, retrieved_docs):
    """Simulates an LLM generating a response based on a prompt and retrieved documents."""
    context = " ".join(retrieved_docs)
    # Simple generation logic: answer based on context if possible, otherwise acknowledge lack of info.
    if "training deadline" in prompt.lower() and "company policy" in context.lower():
        return "The company policy states that mandatory training must be completed by the end of Q3."
    elif "remote work" in prompt.lower() and "company policy" in context.lower():
        return "Remote work is allowed with manager approval and a suitable workspace."
    elif "product integrations" in prompt.lower() and "product faq" in context.lower():
        return "The product integrates with Salesforce and HubSpot."
    elif "new features" in prompt.lower() and "product faq" in context.lower():
        return "The latest version, v2.1, offers enhanced security features."
    else:
        return "I could not find specific information about that in the provided documents."

# --- Simple RAG System Implementation ---
def retrieve(query):
    """Simulates retrieving relevant documents from the knowledge base."""
    relevant_docs = []
    # Very basic keyword matching for demonstration
    for filename, content_lines in knowledge_base.items():
        for line in content_lines:
            if any(keyword.lower() in line.lower() for keyword in query.split()):
                relevant_docs.append(line)
    # In a real RAG, this would involve embeddings and similarity search.
    return relevant_docs

def rag_query(query):
    """Performs a RAG query: retrieve relevant documents and then generate an answer."""
    print(f"\n--- User Query: {query} ---")

    # Step 1: Retrieval
    retrieved_documents = retrieve(query)
    print(f"Retrieved Documents: {retrieved_documents}")

    # Step 2: Generation
    # The prompt to the LLM includes the original query and the retrieved context.
    # In a real scenario, this prompt engineering is crucial.
    llm_prompt = f"Based on the following information: {retrieved_documents}\nAnswer the question: {query}"
    generated_answer = mock_llm_generate(query, retrieved_documents)

    print(f"Generated Answer: {generated_answer}")
    return generated_answer

# --- Example Usage ---
if __name__ == "__main__":
    print("--- Starting Simple RAG Demo ---")

    # Example 1: Query about training deadline
    rag_query("What is the training deadline?")

    # Example 2: Query about remote work policy
    rag_query("Can I work remotely?")

    # Example 3: Query about product integrations
    rag_query("What integrations does the product support?")

    # Example 4: Query about a topic not explicitly in the mock data
    rag_query("What is the company's vacation policy?")

    print("\n--- RAG Demo Finished ---")
