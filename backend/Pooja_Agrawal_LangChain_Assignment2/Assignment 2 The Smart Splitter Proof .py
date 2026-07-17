from langchain_text_splitters import RecursiveCharacterTextSplitter

def extract_overlap(chunk1, chunk2):
    """Programmatically finds the longest matching suffix of chunk1 and prefix of chunk2."""
    max_overlap = ""
    # Check suffixes of chunk1 up to 100 characters long
    for i in range(1, min(100, len(chunk1))):
        suffix = chunk1[-i:]
        if chunk2.startswith(suffix):
            max_overlap = suffix
    return max_overlap

def run_assignment_2():
    # 1. Create a dense input document
    dense_text = (
        "Artificial intelligence relies heavily on data quality. Poor data leads to inaccurate models, "
        "which can cause massive failures in production environments. Therefore, data engineers spend "
        "most of their time cleaning datasets. Machine learning algorithms, such as neural networks, "
        "require massive amounts of structured information to identify patterns effectively. "
        "Without this structure, the models act unpredictably. Finally, deploying these models requires "
        "robust cloud infrastructure. Scalability ensures that as user demand grows, the AI system "
        "remains responsive and accurate."
    )

    # 2. Configure the Splitter strictly to assignment parameters
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=50,
        separators=[" ", ""] # Forcing it to break aggressively to prove overlap
    )

    # 3. Split the text
    chunks = text_splitter.split_text(dense_text)

    print("--- Assignment 2: Smart Splitter Proof ---")
    
    # 4. Prove the overlap programmatically
    for i in range(len(chunks) - 1):
        chunk_1 = chunks[i]
        chunk_2 = chunks[i+1]
        overlap_str = extract_overlap(chunk_1, chunk_2)
        
        print(f"\nChunk {i+1}: [{chunk_1}]")
        print(f"Chunk {i+2}: [{chunk_2}]")
        print(f"Extracted Overlap: [{overlap_str}]")
        print(f"Overlap Length: {len(overlap_str)} characters")

if __name__ == "__main__":
    run_assignment_2()