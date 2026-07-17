import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Global Cache Dictionary
query_cache = {}

def fast_and_grounded_qa(question: str, context: str, chain) -> str:
    """Checks cache first. If miss, calls LLM securely."""
    # 1. Latency Component: Check Cache
    if question in query_cache:
        return f"Returned from Cache: {query_cache[question]}"
    
    # 2. If not in cache, call the LLM
    response = chain.invoke({"context": context, "question": question})
    
    # Store in cache for next time
    query_cache[question] = response
    
    return response

def run_assignment_4():
    # 1. Grounding Component: Strict System Prompt
    template = """
    You are a strict company assistant. You must answer the user's question using ONLY the provided Context.
    CRITICAL INSTRUCTION: If the answer cannot be found in the Context, you must reply with exactly: "I do not have enough information". Do not guess or hallucinate.
    
    Context: {context}
    
    Question: {question}
    """
    prompt = ChatPromptTemplate.from_template(template)
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    chain = prompt | llm | StrOutputParser()

    # Sample standard context
    secure_context = "The company holiday party will be held on December 15th at the Grand Hotel."

    print("--- Assignment 4: Fast & Grounded System ---")
    
    # Scenario 1 (First Ask)
    print("\nScenario 1: Asking a valid question (Cache Miss)...")
    q1 = "When is the holiday party?"
    print(f"LLM Response: {fast_and_grounded_qa(q1, secure_context, chain)}")
    
    # Scenario 2 (Cache Hit)
    print("\nScenario 2: Asking the exact same question (Cache Hit)...")
    print(fast_and_grounded_qa(q1, secure_context, chain))
    
    # Scenario 3 (Grounding Test)
    print("\nScenario 3: Asking an out-of-context question (Grounding Test)...")
    q3 = "What is the recipe for a chocolate cake?"
    print(f"LLM Response: {fast_and_grounded_qa(q3, secure_context, chain)}")

if __name__ == "__main__":
    run_assignment_4()