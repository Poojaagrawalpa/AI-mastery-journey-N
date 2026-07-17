import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

def run_assignment_2():
    llm = ChatOpenAI(model="gpt-4o", temperature=0.7)

    # Step 1: Chain for English Slogan
    prompt1 = ChatPromptTemplate.from_template("Generate a catchy, exactly 5-word English slogan for this product: {product_name}")
    chain1 = prompt1 | llm | StrOutputParser()

    # Step 2: Chain for French Translation
    prompt2 = ChatPromptTemplate.from_template("Translate this English slogan into French: {slogan}")
    chain2 = prompt2 | llm | StrOutputParser()

    # Step 3: Combine into a single assembly line pipeline
    # The output of chain1 is assigned to the "slogan" key expected by prompt2
    assembly_line = {"slogan": chain1} | chain2

    # Execute the entire sequence
    result = assembly_line.invoke({"product_name": "Super Fast Running Shoes"})
    
    print("--- Assignment 2 Result ---")
    print(result)

if __name__ == "__main__":
    run_assignment_2()