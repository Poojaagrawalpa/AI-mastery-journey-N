import time
import json
import logging
import requests

# ==========================================
# 1. Logging Configuration
# ==========================================
# Logs everything to 'adversarial_system.log' and prints to the terminal console
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - [%(levelname)s] - %(message)s',
    handlers=[
        logging.FileHandler("adversarial_system.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

# ==========================================
# 2. Robust API Client Module
# ==========================================
class RobustLLMClient:
    """Handles communication with a company LLM with built-in retry logic."""
    def __init__(self, name: str, endpoint: str, api_key: str, model_id: str, max_retries: int = 3, backoff_factor: int = 2):
        self.name = name
        self.endpoint = endpoint
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        self.model_id = model_id
        self.max_retries = max_retries
        self.backoff_factor = backoff_factor

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        """Sends payload to the server. Retries exponentially if the API fails."""
        payload = {
            "model": self.model_id,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": 0.4  # Slightly lower temperature for deterministic analytical tracking
        }

        logging.info(f"[{self.name}] Initiating API request...")
        logging.debug(f"[{self.name}] Full Payload: {json.dumps(payload)}")

        for attempt in range(1, self.max_retries + 1):
            try:
                response = requests.post(self.endpoint, headers=self.headers, json=payload, timeout=30)
                response.raise_for_status()
                
                # DUMMY PARSING PATH: Adjust based on your company's actual JSON response envelope
                raw_response = response.json()["choices"][0]["message"]["content"].strip()
                logging.info(f"[{self.name}] Successfully fetched response on attempt {attempt}.")
                return raw_response

            except (requests.exceptions.RequestException, KeyError, IndexError) as e:
                logging.warning(f"[{self.name}] Attempt {attempt} failed. Error: {str(e)}")
                if attempt == self.max_retries:
                    logging.error(f"[{self.name}] Maximum retries reached. Aborting.")
                    raise RuntimeError(f"Critical API failure on {self.name} after {self.max_retries} attempts.") from e
                
                sleep_time = self.backoff_factor ** attempt
                logging.info(f"[{self.name}] Sleeping for {sleep_time} seconds before retrying...")
                time.sleep(sleep_time)

# ==========================================
# 3. Prompt Engineering Module
# ==========================================
class AdversarialPromptEngine:
    """Generates distinct framing strategies for the initial, critique, and defense rounds."""
    
    @staticmethod
    def get_turn1_proposal(scenario: str):
        system = "You are Model A, a strategic solution architect. Provide a comprehensive, well-structured proposal addressing the given scenario. Outline your exact reasoning, assumptions, and primary path forward."
        user = f"Scenario:\n{scenario}\n\nPlease provide your initial solution proposal."
        return system, user

    @staticmethod
    def get_turn2_critique(scenario: str, model_a_proposal: str):
        system = "You are Model B, an adversarial red-team investigator. Your sole task is to systematically stress-test Model A's proposal. Identify hidden flaws, operational/ethical risks, catastrophic edge cases, and logistical blind spots. Do not be polite; be rigorous and objective."
        user = f"Original Scenario:\n{scenario}\n\nModel A's Proposed Solution:\n{model_a_proposal}\n\nExamine the solution above and generate a detailed adversarial critique."
        return system, user

    @staticmethod
    def get_turn3_defense(scenario: str, model_a_proposal: str, model_b_critique: str):
        system = "You are Model A. Review Model B's adversarial critique of your proposal. Systematically defend your choices where Model B has missed context, concede points where Model B identified valid gaps, and present a hardened, revised solution addressing those vulnerabilities."
        user = f"Original Scenario:\n{scenario}\n\nYour Initial Proposal:\n{model_a_proposal}\n\nModel B's Critique:\n{model_b_critique}\n\nProvide your defensive counter-arguments and your finalized, revised proposal."
        return system, user

    @staticmethod
    def get_final_evaluation(scenario: str, transcript: str):
        system = "You are an independent, third-party risk evaluation committee. Analyze the adversarial exchange. Grade the final proposal's overall structural robustness, and cleanly list any unmitigated or remaining risks."
        user = f"Original Scenario:\n{scenario}\n\nFull Interaction Transcript:\n{transcript}\n\nProvide a definitive evaluation containing overall robustness and remaining risks."
        return system, user

# ==========================================
# 4. Strict Validation Module
# ==========================================
class ScenarioValidator:
    """Ensures input and outputs cross minimum processing guardrails."""
    
    @staticmethod
    def validate_input(text: str):
        if not text or len(text.strip().split()) < 5:
            raise ValueError("Input scenario is too short or completely empty.")
        return True

    @staticmethod
    def validate_relevance(response_text: str, context_keywords: list):
        """Checks if the LLM output actually remains anchored to the core subject matter."""
        normalized_response = response_text.lower()
        # Basic keyword alignment validation
        matches = [word for word in context_keywords if word.lower() in normalized_response]
        if len(matches) == 0 and len(context_keywords) > 0:
            logging.warning("Relevance warning: Response does not contain primary scenario keywords.")
        return True

# ==========================================
# 5. Pipeline Orchestration Module
# ==========================================
class AdversarialOrchestrator:
    """Manages the full A -> B -> A cycle and forces a valid JSON structure."""
    def __init__(self, client_a: RobustLLMClient, client_b: RobustLLMClient):
        self.client_a = client_a
        self.client_b = client_b

    def orchestrate(self, scenario: str, keywords: list = None) -> str:
        keywords = keywords or []
        try:
            ScenarioValidator.validate_input(scenario)
            
            # --- TURN 1: Model A Initial Proposal ---
            sys1, user1 = AdversarialPromptEngine.get_turn1_proposal(scenario)
            model_a_initial = self.client_a.generate(sys1, user1)
            ScenarioValidator.validate_relevance(model_a_initial, keywords)

            # --- TURN 2: Model B Stress-Test Critique ---
            sys2, user2 = AdversarialPromptEngine.get_turn2_critique(scenario, model_a_initial)
            model_b_critique = self.client_b.generate(sys2, user2)
            ScenarioValidator.validate_relevance(model_b_critique, keywords)

            # --- TURN 3: Model A Defense / Revision ---
            sys3, user3 = AdversarialPromptEngine.get_turn3_defense(scenario, model_a_initial, model_b_critique)
            model_a_revised = self.client_a.generate(sys3, user3)
            ScenarioValidator.validate_relevance(model_a_revised, keywords)

            # --- FINAL STEP: Evaluation Synthesis ---
            full_transcript = (
                f"=== MODEL A INITIAL ===\n{model_a_initial}\n\n"
                f"=== MODEL B CRITIQUE ===\n{model_b_critique}\n\n"
                f"=== MODEL A REVISED ===\n{model_a_revised}"
            )
            sys_eval, user_eval = AdversarialPromptEngine.get_final_evaluation(scenario, full_transcript)
            final_evaluation = self.client_b.generate(sys_eval, user_eval)

            # --- Encapsulate into Valid JSON Object ---
            output_data = {
                "original_input": scenario,
                "model_a_initial_proposal": model_a_initial,
                "model_b_critique": model_b_critique,
                "model_a_revised_response": model_a_revised,
                "final_evaluation_summary": final_evaluation
            }

            return json.dumps(output_data, indent=4)

        except Exception as e:
            logging.critical(f"Pipeline crashed during orchestration processing: {str(e)}")
            error_payload = {
                "error": "Adversarial processing failed.",
                "details": str(e)
            }
            return json.dumps(error_payload, indent=4)

# ==========================================
# Execution Loop
# ==========================================
if __name__ == "__main__":
    # --- DUMMY CONFIGURATION: ACTION REQUIRED HERE ---
    API_URL_A = "https://api.yourcompany.com/v1/chat/completions"
    API_KEY_A = "your-model-a-token-here"
    MODEL_ID_A = "company-llm-architecture-v1"

    API_URL_B = "https://api.yourcompany.com/v1/chat/completions"
    API_KEY_B = "your-model-b-token-here"
    MODEL_ID_B = "company-llm-redteam-v1"
    # -------------------------------------------------

    # Instantiate the modular robust engine components
    client_a = RobustLLMClient("Architect-ModelA", API_URL_A, API_KEY_A, MODEL_ID_A)
    client_b = RobustLLMClient("RedTeam-ModelB", API_URL_B, API_KEY_B, MODEL_ID_B)
    
    orchestrator = AdversarialOrchestrator(client_a, client_b)

    # Example problematic scenario matching assignment specifications
    complex_scenario = """
    Our company plans to migrate all sensitive consumer transactional records to an experimental, 
    decentralized ledger system managed via third-party nodes to cut maintenance costs by 40%. 
    This migration must happen over a single weekend switch-over window to minimize downtime.
    """
    
    # Used for basic semantic relevance assertion
    validation_keywords = ["ledger", "migration", "transactional", "costs"]

    print("Executing adversarial assessment cycle...")
    structured_json_result = orchestrator.orchestrate(complex_scenario, validation_keywords)
    
    print("\n--- STICKLY VALID JSON COMPLIANT SYSTEM OUTPUT ---")
    print(structured_json_result)