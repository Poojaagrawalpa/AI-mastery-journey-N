import json
import logging
import sys
import requests
from typing import Dict, Any

# Configure logging to write exclusively to stderr so stdout remains clean JSON
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    stream=sys.stderr
)


# =====================================================================
# 1. API Clients
# =====================================================================
class LLMClient:
    """Handles communication with a specific hosted LLM API endpoint."""
    def __init__(self, name: str, api_url: str, api_key: str, model_name: str):
        self.name = name
        self.api_url = api_url
        self.api_key = api_key
        self.model_name = model_name

    def generate(self, prompt: str) -> str:
        """Sends a prompt to the LLM and returns the raw string response."""
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        payload = {
            "model": self.model_name,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7
        }

        logging.info(f"[{self.name}] Sending prompt...")
        logging.debug(f"[{self.name}] Raw Prompt:\n{prompt}")

        try:
            response = requests.post(self.api_url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()
            response_json = response.json()
            raw_output = response_json["choices"][0]["message"]["content"].strip()
            
            logging.info(f"[{self.name}] Received raw output successfully.")
            logging.debug(f"[{self.name}] Raw Output:\n{raw_output}")
            return raw_output

        except requests.exceptions.RequestException as e:
            logging.error(f"[{self.name}] API request failed: {e}")
            raise RuntimeError(f"API request failed for {self.name}: {e}")
        except (KeyError, IndexError) as e:
            logging.error(f"[{self.name}] Failed to parse response payload: {e}")
            raise ValueError(f"Malformed API response from {self.name}")


# =====================================================================
# 2. Prompt Construction Logic
# =====================================================================
class PromptConstructor:
    """Manages system and dialogue instructions for the structured debate."""
    @staticmethod
    def initial_prompt(topic: str) -> str:
        return f"""
You are Model A. Establish a clear argument, thesis, or technical position on the following topic:
Topic: "{topic}"
Provide a well-reasoned, concise explanation of your perspective.
"""

    @staticmethod
    def critique_prompt(topic: str, model_a_response: str) -> str:
        return f"""
You are Model B. Review the following initial position on the topic.
Topic: "{topic}"
Model A's Argument:
\"\"\"{model_a_response}\"\"\"

Critique, question, or expand upon Model A's stance. Point out any weaknesses, alternative paradigms, or missing constraints.
"""

    @staticmethod
    def reply_prompt(topic: str, model_b_critique: str) -> str:
        return f"""
You are Model A. Defend your original position or adapt it in response to Model B's critique.
Topic: "{topic}"
Model B's Critique:
\"\"\"{model_b_critique}\"\"\"

Address the key points of the critique directly and deliver your final, refined argument.
"""

    @staticmethod
    def synthesis_prompt(topic: str, a_init: str, b_crit: str, a_final: str) -> str:
        return f"""
Synthesize a short, objective conclusion (under 100 words) capturing the main points of consensus or unresolved tension in this discussion.
Topic: "{topic}"
Model A Initial: {a_init}
Model B Critique: {b_crit}
Model A Final: {a_final}
"""


# =====================================================================
# 3. Validation Logic
# =====================================================================
class TopicValidator:
    """Validates that model outputs remain relevant to the user-supplied topic."""
    @staticmethod
    def is_relevant(topic: str, text: str) -> bool:
        # Simple token intersection as a heuristic validation
        topic_words = set(topic.lower().split())
        # Filter out common short stop words
        filtered_topic_words = {w for w in topic_words if len(w) > 3}
        text_lower = text.lower()
        
        # If the topic is extremely short, skip or use fallback check
        if not filtered_topic_words:
            return len(text.strip()) > 20
            
        # Ensure at least one core topical term appears in the response
        return any(word in text_lower for word in filtered_topic_words)


# =====================================================================
# 4. Interaction Orchestration
# =====================================================================
class InteractionOrchestrator:
    """Coordinates state transitions and data flows between Model A and B."""
    def __init__(self, client_a: LLMClient, client_b: LLMClient):
        self.client_a = client_a
        self.client_b = client_b

    def run_discussion(self, topic: str) -> Dict[str, Any]:
        logging.info(f"Initializing discussion orchestration for topic: '{topic}'")
        
        try:
            # --- Turn 1: Model A Initial Argument ---
            prompt_a1 = PromptConstructor.initial_prompt(topic)
            response_a1 = self.client_a.generate(prompt_a1)
            if not TopicValidator.is_relevant(topic, response_a1):
                raise ValueError("Model A's initial response failed topic relevancy check.")

            # --- Turn 2: Model B Critique ---
            prompt_b1 = PromptConstructor.critique_prompt(topic, response_a1)
            response_b1 = self.client_b.generate(prompt_b1)
            if not TopicValidator.is_relevant(topic, response_b1):
                raise ValueError("Model B's critique response failed topic relevancy check.")

            # --- Turn 3: Model A Final Reply ---
            prompt_a2 = PromptConstructor.reply_prompt(topic, response_b1)
            response_a2 = self.client_a.generate(prompt_a2)
            if not TopicValidator.is_relevant(topic, response_a2):
                raise ValueError("Model A's reply response failed topic relevancy check.")

            # --- Synthesis: Synthesized Conclusion ---
            prompt_syn = PromptConstructor.synthesis_prompt(topic, response_a1, response_b1, response_a2)
            # Use Model B to generate the synthesis
            synthesis = self.client_b.generate(prompt_syn)

            # Build and return the structured response
            return {
                "original_topic": topic,
                "model_a_initial": response_a1,
                "model_b_critique": response_b1,
                "model_a_final": response_a2,
                "synthesized_conclusion": synthesis
            }

        except Exception as e:
            logging.critical(f"Orchestration failure: {e}")
            return {
                "error": "OrchestrationFailed",
                "message": str(e)
            }


# =====================================================================
# 5. Execution Wrapper
# =====================================================================
if __name__ == "__main__":
    # Define target topic
    user_topic = "Should compiled languages totally replace interpreted languages in enterprise web development?"

    # Placeholder API Configurations (Change these to your company-hosted endpoints)
    API_URL_A = "https://api.openai.com/v1/chat/completions" 
    API_URL_B = "https://api.openai.com/v1/chat/completions"
    
    API_KEY_A = "your-model-a-key"
    API_KEY_B = "your-model-b-key"

    # Instantiate the modular client adapters
    model_a = LLMClient(name="Model A", api_url=API_URL_A, api_key=API_KEY_A, model_name="gpt-4o-mini")
    model_b = LLMClient(name="Model B", api_url=API_URL_B, api_key=API_KEY_B, model_name="gpt-4o-mini")

    # Run orchestrator
    orchestrator = InteractionOrchestrator(model_a, model_b)
    final_output = orchestrator.run_discussion(user_topic)

    # Output STRICTLY valid JSON to stdout
    print(json.dumps(final_output, indent=4))