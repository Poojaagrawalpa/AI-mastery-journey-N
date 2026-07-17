from typing import TypedDict
from langgraph.graph import StateGraph, START, END

# 1. Define the Graph State
class ExpenseState(TypedDict):
    expense_usd: float    # Initial input amount
    total_usd: float      # Amount after adding 10% tax
    total_inr: float      # Converted final amount
    decision: str         # Final approval routing status

# 2. Define the Nodes (Business Logic)
def add_tax(state: ExpenseState) -> dict:
    """Adds 10% tax to the initial USD expense."""
    initial_amount = state["expense_usd"]
    total_with_tax = initial_amount * 1.10
    return {"total_usd": total_with_tax}

def convert_to_inr(state: ExpenseState) -> dict:
    """Converts the total USD amount to INR. 
    Using an assumed exchange rate of 1 USD = 83.5 INR."""
    usd_to_inr_rate = 83.5
    total_inr = state["total_usd"] * usd_to_inr_rate
    return {"total_inr": total_inr}

def auto_approve(state: ExpenseState) -> dict:
    return {"decision": "Auto Approved"}

def manager_approval(state: ExpenseState) -> dict:
    return {"decision": "Pending Manager Approval"}

def finance_approval(state: ExpenseState) -> dict:
    return {"decision": "Pending Finance Department Approval"}

# 3. Define the Conditional Routing Logic
def route_expense(state: ExpenseState) -> str:
    """Routes the workflow based on the final total USD amount."""
    amount = state["total_usd"]
    
    if amount <= 100:
        return "auto_approve"
    elif amount <= 1000:
        return "manager_approval"
    else:
        return "finance_approval"

# 4. Build and Compile the Graph
workflow = StateGraph(ExpenseState)

# Add all nodes to the graph
workflow.add_node("add_tax", add_tax)
workflow.add_node("convert_to_inr", convert_to_inr)
workflow.add_node("auto_approve", auto_approve)
workflow.add_node("manager_approval", manager_approval)
workflow.add_node("finance_approval", finance_approval)

# Establish linear edges
workflow.add_edge(START, "add_tax")
workflow.add_edge("add_tax", "convert_to_inr")

# Establish conditional routing edge from the conversion step
workflow.add_conditional_edges(
    "convert_to_inr",
    route_expense,
    {
        "auto_approve": "auto_approve",
        "manager_approval": "manager_approval",
        "finance_approval": "finance_approval"
    }
)

# Connect end processing nodes to the graph's END
workflow.add_edge("auto_approve", END)
workflow.add_edge("manager_approval", END)
workflow.add_edge("finance_approval", END)

# Compile the workflow
app = workflow.compile()

# 5. Helper Function to Test and Print Results
def run_expense_system(amount_usd: float):
    print(f"\n--- Processing Expense: ${amount_usd} USD ---")
    
    # Execute the graph
    output = app.invoke({"expense_usd": amount_usd})
    
    # Print requested details
    print(f"Base Amount:       ${output['expense_usd']:.2f} USD")
    print(f"Total (with Tax):  ${output['total_usd']:.2f} USD")
    print(f"Converted Amount:  ₹{output['total_inr']:.2f} INR")
    print(f"Final Decision:    {output['decision']}")

# --- Test Cases ---
if __name__ == "__main__":
    # Test Case 1: Under $100 limit (with tax)
    run_expense_system(80.0)
    
    # Test Case 2: Requires Manager Approval
    run_expense_system(500.0)
    
    # Test Case 3: Requires Finance Department Approval
    run_expense_system(1200.0)