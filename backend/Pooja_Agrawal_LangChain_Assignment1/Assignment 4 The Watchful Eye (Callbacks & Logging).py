import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.callbacks.manager import get_openai_callback

load_dotenv()

def run_assignment_4():
    # Setup the chain from Assignment 1
    prompt = ChatPromptTemplate.from_template(
        "Analyze the following product review and extract the core information. "
        "Output ONLY a comma-separated string in this exact format: "
        "Sentiment: [Positive/Negative], Core Issue: [Brief summary of the problem].\n\n"
        "Review: {messy_review}"
    )
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    chain = prompt | llm | StrOutputParser()

    messy_review = "I bought this blender yesterday and it's absolutely terrible! The lid flew off while I was making a smoothie and my whole kitchen is covered in spinach. I want a refund!"

    # Execute the chain inside the callback handler's context
    with get_openai_callback() as cb:
        result = chain.invoke({"messy_review": messy_review})

    # Print the clean, formatted receipt
    print("--- Assignment 4 Result ---")
    print(f"Output: {result}\n")
    print("=== TOKEN USAGE RECEIPT ===")
    print(f"Total Tokens Used:   {cb.total_tokens}")
    print(f"Prompt Tokens:       {cb.prompt_tokens}")
    print(f"Completion Tokens:   {cb.completion_tokens}")
    print(f"Total Cost (USD):   ${cb.total_cost:.6f}")
    print("===========================")

if __name__ == "__main__":
    run_assignment_4()