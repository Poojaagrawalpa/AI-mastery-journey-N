import json
import requests

# =====================================================================
# Article Analysis Class
# =====================================================================
class ArticleAnalysisSystem:
    def __init__(self, api_url: str, api_key: str, model_name: str = "gpt-4o-mini"):
        """
        Initialize the analyzer with the company's hosted API details.
        (Often company-hosted APIs follow the standard OpenAI-compatible format)
        """
        self.api_url = api_url
        self.api_key = api_key
        self.model_name = model_name

    def _build_prompt(self, article_text: str) -> str:
        """Constructs a strict system/user prompt forcing JSON output."""
        return f"""
You are an expert content analyzer. Analyze the provided article and return your analysis strictly in a valid JSON format. Do not include any markdown styling (like ```json), commentary, or extra text outside the JSON object itself.

Constraints:
1. "summary": A concise summary of the article, strictly limited to 150 words.
2. "important_points": Array of 5 to 10 strings representing clearly written core ideas of the article.
3. "key_themes": Array of 3 to 5 strings. These must be short, conceptual phrases (NOT full sentences).
4. "target_audience": A brief string identifying the most relevant target audience.

Strict JSON Schema Output:
{{
    "summary": "string",
    "important_points": ["string", "string", ...],
    "key_themes": ["string", "string", ...],
    "target_audience": "string"
}}

Article Content to Analyze:
\"\"\"{article_text}\"\"\"
"""

    def analyze(self, article_text: str) -> dict:
        """Sends the article to the LLM, parses the response, and validates constraints."""
        if not article_text.strip():
            return {"error": "Input article is empty."}

        prompt = self._build_prompt(article_text)

        # Standard OpenAI-compatible payloads (used by most company gateways)
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        
        payload = {
            "model": self.model_name,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.1  # Low temperature for highly structured compliance
        }

        # 1. API Call Handling
        try:
            response = requests.post(self.api_url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()
            response_data = response.json()
            raw_content = response_data['choices'][0]['message']['content'].strip()
        except requests.exceptions.RequestException as e:
            return {"error": f"API Request Failed: {str(e)}"}
        except (KeyError, IndexError):
            return {"error": "Failed to parse choices from the API response."}

        # 2. JSON Parsing & Clean-up
        try:
            # Strip potential markdown codeblock backticks if the LLM ignored instructions
            if raw_content.startswith("```"):
                raw_content = raw_content.strip("`").replace("json\n", "", 1)
            
            parsed_json = json.loads(raw_content)
        except json.JSONDecodeError:
            return {
                "error": "Failed to parse response as JSON.",
                "raw_response": raw_content
            }

        # 3. Data Validation
        validation_errors = []
        required_keys = ["summary", "important_points", "key_themes", "target_audience"]

        # Check for missing keys
        for key in required_keys:
            if key not in parsed_json:
                validation_errors.append(f"Missing required JSON key: '{key}'")

        if validation_errors:
            return {"error": "Validation Failed", "details": validation_errors, "parsed_data": parsed_json}

        # Validate summary length (<= 150 words)
        summary_words = len(parsed_json["summary"].split())
        if summary_words > 150:
            validation_errors.append(f"Summary exceeds 150 words (is {summary_words} words).")

        # Validate important points count (5 to 10)
        points_count = len(parsed_json["important_points"])
        if not (5 <= points_count <= 10):
            validation_errors.append(f"Important points count must be between 5 and 10 (got {points_count}).")

        # Validate key themes count (3 to 5)
        themes_count = len(parsed_json["key_themes"])
        if not (3 <= themes_count <= 5):
            validation_errors.append(f"Key themes count must be between 3 and 5 (got {themes_count}).")

        if validation_errors:
            return {
                "error": "Constraint Violation",
                "details": validation_errors,
                "parsed_data": parsed_json
            }

        return {"status": "success", "data": parsed_json}


# =====================================================================
# Test Execution
# =====================================================================
if __name__ == "__main__":
    # Mock Sample Article for local testing
    sample_article = """
    Artificial Intelligence (AI) is transforming modern healthcare systems at an unprecedented rate. 
    By leveraging deep learning algorithms, clinicians can now analyze medical imaging with higher 
    accuracy, allowing for the early detection of anomalies like malignant tumors and cardiovascular issues. 
    Furthermore, automated natural language systems help physicians organize unstructured electronic 
    health records, significantly reducing administrative overhead and burnout. 
    However, the transition is not without friction. Machine learning tools require massive, highly structured 
    datasets, raising privacy concerns regarding patient data consent. There is also the critical challenge 
    of algorithmic bias, which can lead to unequal diagnostic accuracy across diverse demographic populations. 
    To ensure a safe future, global health agencies are establishing ethical frameworks demanding model 
    transparency, robust validation, and co-designed solutions with healthcare practitioners.
    """

    # Replace these with your actual company-hosted LLM endpoint configurations
    API_URL = "https://api.openai.com/v1/chat/completions"  # e.g., company internal endpoint
    API_KEY = "your-api-key-here"

    analyzer = ArticleAnalysisSystem(api_url=API_URL, api_key=API_KEY)
    
    print("--- Sending Article to Analysis System ---")
    # If using placeholders, this will return an API failure, which demonstrates the graceful error handling:
    result = analyzer.analyze(sample_article)
    
    print("\nSystem Output:")
    print(json.dumps(result, indent=4))