import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables securely
load_dotenv()

def run_assignment_1():
    # 1. Create a PromptTemplate with a strict formatting instruction
    prompt = ChatPromptTemplate.from_template(
        "Analyze the following product review and extract the core information. "
        "Output ONLY a comma-separated string in this exact format: "
        "Sentiment: [Positive/Negative], Core Issue: [Brief summary of the problem].\n\n"
        "Review: {messy_review}"
    )

    # 2. Initialize the LLM (Setting temperature to 0 for highly deterministic output)
    llm = ChatOpenAI(model="gpt-4o", temperature=0)

    # 3. Build the chain using LCEL (LangChain Expression Language)
    chain = prompt | llm | StrOutputParser()

    # 4. Test the chain with the messy review
    messy_review = "I bought this blender yesterday and it's absolutely terrible! The lid flew off while I was making a smoothie and my whole kitchen is covered in spinach. I want a refund!"
    
    result = chain.invoke({"messy_review": messy_review})
    
    print("--- Assignment 1 Result ---")
    print(result)

if __name__ == "__main__":
    run_assignment_1()