import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_core.documents import Document
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

def run_assignment_3():
    # 1. Create the poisoned and correct documents with metadata
    doc_2022 = Document(
        page_content="Company WFH Policy: Work from home is strictly banned.", 
        metadata={"year": 2022}
    )
    doc_2024 = Document(
        page_content="Company WFH Policy: Work from home is allowed 3 days a week.", 
        metadata={"year": 2024}
    )

    # 2. Embed into ChromaDB Vector Store
    embeddings = OpenAIEmbeddings()
    vectorstore = Chroma.from_documents([doc_2022, doc_2024], embeddings)

    # 3. Setup LLM and Prompt
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    prompt = ChatPromptTemplate.from_template(
        "Based on the following context, answer the user's question.\nContext: {context}\nQuestion: {question}"
    )
    chain = prompt | llm | StrOutputParser()

    print("--- Assignment 3: Solving Context Poisoning ---")
    user_query = "What is the WFH policy?"
    target_year = 2024

    print(f"User Query: \"{user_query}\"")
    print(f"Active Filter: Year: {target_year}")

    # 4. Perform Metadata-Filtered Retrieval
    # We strictly filter for documents where 'year' equals 2024
    retrieved_docs = vectorstore.similarity_search(
        user_query, 
        k=1, 
        filter={"year": target_year}
    )
    
    retrieved_context = retrieved_docs[0].page_content
    print(f"Retrieved Context: [{retrieved_context}]")

    # 5. Generate final answer securely
    final_answer = chain.invoke({"context": retrieved_context, "question": user_query})
    print(f"LLM Final Answer: [{final_answer}]")

if __name__ == "__main__":
    run_assignment_3()