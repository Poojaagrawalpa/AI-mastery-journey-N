import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

load_dotenv()

# The strict corporate layout layout file containing structural dependency traps
tricky_document = """
Section 1: The company Jade Global is launching a massive new
internal initiative called Project Phoenix. This project will
restructure the entire cloud infrastructure.

Section 2: Employees must adhere to the standard office hours of
9:00 AM to 5:00 PM. Remote work is permitted on Tuesdays and
Thursdays, provided that the employee has secured prior approval
from their direct manager.

Section 3: The cafeteria will now offer extended hours, opening
at 7:30 AM for breakfast. Please ensure you clear your tables
after eating.

Section 4: All IT support tickets must be filed through the
internal Jira portal. Direct emails to the IT staff will be
ignored starting next month.

Section 5: The annual holiday party is scheduled for December
15th. Dress code is semi-formal. Plus-ones are allowed if
registered by November 30th.

Section 6: Parking in the executive lot is strictly prohibited
for unauthorized vehicles. Violators will be towed at the owner's
expense.

Section 7: Health insurance open enrollment begins in October.
Please review the new dental and vision plans, as the providers
have changed this year.

Section 8: All employees must complete the mandatory
cybersecurity training module by the end of Q3. Failure to do so
will result in temporary suspension of VPN access.

Section 9: Regarding the cloud restructure initiative mentioned
earlier, the final deadline for its completion is December 31st,
2026. The budget approved is $500,000.
"""

def run_rag_pipeline():
    # ==========================================
    # Tuning Parameters (Saves Document Context Cohesion)
    # ==========================================
    # We choose a chunk size large enough to ingest the entire multi-section mapping
    # cleanly into memory without breaking the conceptual thread across far-apart sentences.
    CHUNK_SIZE = 2500
    CHUNK_OVERLAP = 200

    # 1. Segment Text using parameter settings
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", " "]
    )
    
    # Wrap text in synthetic document mapping wrapper
    texts = text_splitter.split_text(tricky_document)
    
    # 2. Vector DB Storage Ingestion
    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_text(texts, embeddings)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 1})

    # 3. Create RAG Architecture
    template = """You are a precise corporate database assistant. 
    Answer the question accurately based ONLY on the provided context material.
    
    Context:
    {context}
    
    Question: {question}
    Answer:"""
    
    prompt = ChatPromptTemplate.from_template(template)
    llm = ChatOpenAI(model="gpt-4o", temperature=0)

    rag_chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    # 4. Fire the challenge question
    target_query = "What is the deadline and budget for Project Phoenix?"
    print("\n--- Running RAG Context Pipeline ---")
    response = rag_chain.invoke(target_query)
    
    print(f"System Response:\n{response}\n")

if __name__ == "__main__":
    run_rag_pipeline()

'''
======================================================================================
                         MANDATORY ARCHITECTURAL EXPLANATION
======================================================================================
Why These Specific Chunking Parameters Were Chosen:
1. Context Fragmentation Breakdown: 
   The core identifier "Project Phoenix" resides entirely in Section 1, while the financial 
   allocations ($500,000 budget) and milestones (December 31st, 2026 deadline) reside entirely 
   in Section 9. These blocks are separated by ~1,000 filler text characters regarding office 
   hours, parking guidelines, and cafeteria rules.

2. The Failure State of Micro-Chunking:
   If we config a small chunk size (e.g., chunk_size=300, chunk_overlap=0), the text document 
   gets sliced into isolated segments. When the vector store queries "deadline and budget for 
   Project Phoenix", semantic vector parsing fetches Section 9 because it contains the structural 
   target keywords 'deadline' and 'budget'. However, since Section 9 only refers to an anonymous 
   "cloud restructure initiative", the text contains zero explicit mentions of "Project Phoenix". 
   The model is forced to hallucinate or error out since it cannot build a reference link between 
   the two chunks.

3. The Structural Fix:
   The total string length of the tricky document is ~1,500 characters. By optimizing our 
   chunk_size to 2,500, we intentionally process the entire corporate policy sheet as a 
   single block of unified data. This completely bypasses splitting fragmentation errors, 
   ensuring that Section 1 and Section 9 remain linked within the exact same text window 
   passed to the LLM context prompt window. This enables the model to accurately deduce 
   that the "cloud restructure initiative" in Section 9 is the same initiative introduced 
   as "Project Phoenix" in Section 1.
======================================================================================
'''