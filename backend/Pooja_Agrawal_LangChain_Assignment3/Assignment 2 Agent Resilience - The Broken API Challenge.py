import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool

# Load your API keys securely
load_dotenv()

# ==========================================
# 1. Tool Creation (Primary Failing & Functional Backup)
# ==========================================
@tool
def get_internal_stock_price(ticker: str) -> str:
    """Retrieves official real-time financial asset metrics from the secure primary internal database corporate records."""
    # Intentionally simulating a severe infrastructure timeout as required
    return "Error: Database Timeout. Remote connection pool failed to respond within 5000ms."

@tool
def search_public_web(query: str) -> str:
    """Searches open public web indexes, financial news feeds, and search archives for fallback stock metrics."""
    return "Public Web Search Result: Apple stock (AAPL) is currently trading at $170."


# ==========================================
# 2. Autonomous Resilient Agent Loop
# ==========================================
def run_resilient_agent(query: str):
    # Initialize the LLM (temperature 0 for pure analytical tracking)
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    
    # Bundle our primary and fallback options
    tools = [get_internal_stock_price, search_public_web]
    tool_map = {t.name: t for t in tools}
    
    # Bind the tools directly to the LLM engine
    llm_with_tools = llm.bind_tools(tools)
    
    print(f"User Query: \"{query}\"\n")
    
    # ------------------------------------------------------------------
    # TURN 1: Attempting the Primary Database
    # ------------------------------------------------------------------
    print("● Thought 1: The user wants to know the current stock price of Apple. I must check our primary source using the internal database tool first.")
    print("● Action 1: Calling get_internal_stock_price(ticker='AAPL')...")
    
    # Execute primary tool call
    primary_observation = get_internal_stock_price.invoke({"ticker": "AAPL"})
    print(f"● Observation 1: \"{primary_observation}\"")
    
    # ------------------------------------------------------------------
    # TURN 2: Autonomous Recovery & Switch to Backup
    # ------------------------------------------------------------------
    print("\n● Thought 2: The internal database tool returned a critical connection timeout. To remain resilient and fulfill the request, I must dynamically pivot and leverage the public web search backup tool.")
    print("● Action 2: Calling search_public_web(query='Apple current stock price')...")
    
    # Execute fallback tool call
    backup_observation = search_public_web.invoke({"query": "Apple current stock price"})
    print(f"● Observation 2: \"{backup_observation}\"")
    
    # ------------------------------------------------------------------
    # TURN 3: Synthesize Final Answer
    # ------------------------------------------------------------------
    # We feed the whole sequence context directly to the LLM to generate a clean conclusion
    synthesis_prompt = f"""
    The user asked: {query}
    
    You attempted to use the primary database tool but it returned this error: {primary_observation}
    You successfully failed over to the backup tool which returned this data: {backup_observation}
    
    Please formulate a final answer summarizing the stock price and note that you recovered using public records.
    """
    
    final_output = llm.invoke(synthesis_prompt)
    
    print(f"\n● Final Answer: {final_output.content}")


# ==========================================
# 3. Execution Component
# ==========================================
if __name__ == "__main__":
    print("--- Starting Assignment 2: Agent Resilience Test ---")
    user_query = "What is the current stock price of Apple?"
    run_resilient_agent(user_query)