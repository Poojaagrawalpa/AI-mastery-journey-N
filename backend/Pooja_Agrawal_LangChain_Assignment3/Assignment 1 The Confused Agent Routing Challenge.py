import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool

# Load environment keys safely from your .env file
load_dotenv()

# ==========================================
# 1. Tool Creation with Ambiguity-Crushing Docstrings
# ==========================================
@tool
def refund_order(transaction_id: str) -> str:
    """
    Use this tool ONLY when a user explicitly requests to reverse a past, historical financial charge, 
    wants their money back for a transaction already made, or states a mistake was made on a past invoice.
    Input MUST be a transaction ID string (e.g., TXN991). Do NOT use for stopping future recurring charges.
    """
    return f"[TOOL EXECUTION_SUCCESS] Successfully processed a one-time refund for transaction: {transaction_id}"

@tool
def cancel_subscription(email: str) -> str:
    """
    Use this tool ONLY when a user wants to stop future recurring payments, prevent automated billing cycles, 
    close an ongoing membership account, or stop the platform from taking money going forward.
    Input MUST be a valid user email address string. Do NOT use for past transactions or refunding historical money.
    """
    return f"[TOOL EXECUTION_SUCCESS] Successfully canceled all future recurring billing cycles for user: {email}"


# ==========================================
# 2. Routing Engine & Dynamic Orchestration
# ==========================================
def run_routing_agent(user_prompt: str):
    # Initialize the core chat model (Temperature 0 forces precise keyword matching)
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    
    tools = [refund_order, cancel_subscription]
    
    # Bind the tools directly to the LLM engine
    llm_with_tools = llm.bind_tools(tools)
    
    print(f"\nEvaluating User Prompt: '{user_prompt}'")
    
    # Invoke the model to extract the tool selection call based on docstring tracking
    response = llm_with_tools.invoke(user_prompt)
    
    # 3. Dynamic Routing Execution (Zero Manual If/Else Statements)
    if response.tool_calls:
        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            
            print(f" -> [Autonomous Decision] Selected Tool: {tool_name}")
            print(f" -> [Extracted Arguments] Parameters Passed: {tool_args}")
            
            # Map the string name straight to the tool object (Dictionary Lookup/Polymorphism)
            tool_map = {t.name: t for t in tools}
            execution_result = tool_map[tool_name].invoke(tool_args)
            print(f" -> {execution_result}")
    else:
        print(" -> [Autonomous Decision] No appropriate financial tool matched the user intent.")


# ==========================================
# 3. Execution / Test Cases
# ==========================================
if __name__ == "__main__":
    print("--- Starting Assignment 1: Intent Routing Challenge ---")
    
    # Test Case 1: Cancel Test
    run_routing_agent("I don't want to use your software anymore, stop charging john@email.com.")
    
    print("-" * 60)
    
    # Test Case 2: Refund Test
    run_routing_agent("My last charge of $50 on ID #TXN991 was a mistake, give it back.")