import re

class SimpleTokenizer:
    def __init__(self):
        # Dictionary to store unique words and their assigned IDs
        self.vocab = {}
        # Counter to track the next available ID (1-based index)
        self.next_id = 1

    def _clean_and_split(self, text):
        # Convert text to lowercase
        text = text.lower()
        # Remove common punctuation (periods, commas, exclamation marks, etc.)
        cleaned_text = re.sub(r'[^\w\s]', '', text)
        # Split by whitespace to get individual words
        return cleaned_text.split()

    def encode(self, text):
        tokens = self._clean_and_split(text)
        encoded_ids = []

        for token in tokens:
            # If the word is new, add it to the vocabulary with a new unique ID
            if token not in self.vocab:
                self.vocab[token] = self.next_id
                self.next_id += 1
            # Append the token's ID to the output list
            encoded_ids.append(self.vocab[token])

        return tokens, encoded_ids

    def get_vocabulary(self):
        return self.vocab


# --- Run and Test in VS Code ---
if __name__ == "__main__":
    tokenizer = SimpleTokenizer()
    
    # Sample Input
    input_text = "This is a test. This test is simple."
    
    # Run Tokenizer
    tokens, encoded_ids = tokenizer.encode(input_text)
    
    print("--- Tokenizer Execution ---")
    print(f"Input Text:  \"{input_text}\"")
    print(f"Tokens:      {tokens}")
    print(f"Encoded IDs: {encoded_ids}")
    print(f"Vocabulary:  {tokenizer.get_vocabulary()}")