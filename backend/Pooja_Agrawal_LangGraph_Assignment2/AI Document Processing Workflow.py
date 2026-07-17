from typing import TypedDict
from langgraph.graph import StateGraph, START, END

# 1. Define the Graph State
# This holds all the data as it flows through the workflow branches.
class SRSState(TypedDict):
    input_srs: str
    analysis_summary: str
    requirements: str
    risks: str
    architecture: str
    test_cases: str
    merged_results: str
    human_approved: bool
    final_report: str

# 2. Define the Nodes (Agents & Tools)

def document_analyzer(state: SRSState) -> dict:
    """Reads the input SRS and sets up the base analysis."""
    print("-> [Document Analyzer] Processing input SRS...")
    return {"analysis_summary": f"Analyzed context of: {state['input_srs']}"}

def requirement_agent(state: SRSState) -> dict:
    """Extracts business and technical requirements."""
    print("-> [Requirement Agent] Extracting requirements...")
    return {"requirements": "1. User Auth\n2. Database Setup"}

def risk_agent(state: SRSState) -> dict:
    """Identifies potential project risks."""
    print("-> [Risk Agent] Identifying security and operational risks...")
    return {"risks": "1. Data breach risk\n2. High latency"}

def architecture_agent(state: SRSState) -> dict:
    """Designs architecture based on the extracted requirements."""
    print("-> [Architecture Agent] Designing system architecture...")
    return {"architecture": f"Microservices architecture addressing: {state['requirements']}"}

def test_case_agent(state: SRSState) -> dict:
    """Creates test cases based on the identified risks."""
    print("-> [Test Case Agent] Generating security and load test cases...")
    return {"test_cases": f"Test suite covering: {state['risks']}"}

def merge_results(state: SRSState) -> dict:
    """Combines the architecture and test cases into a single draft."""
    print("-> [Merge Results] Combining architecture and test cases...")
    merged = (
        f"--- Architecture Proposal ---\n{state.get('architecture', '')}\n\n"
        f"--- Test Case Plan ---\n{state.get('test_cases', '')}"
    )
    return {"merged_results": merged}

def human_review(state: SRSState) -> dict:
    """
    Simulates a Human-in-the-loop (HITL) review process.
    In a real app, this would pause execution using a checkpointer.
    """
    print("-> [Human Review (HITL)] Reviewing merged results...")
    # Simulating a successful human approval
    return {"human_approved": True}

def generate_final_report(state: SRSState) -> dict:
    """Publishes the finalized, approved report."""
    print("-> [Final Report] Generating final output...")
    report = (
        f"*** FINAL SYSTEM REPORT ***\n"
        f"Status: {'Approved by Human' if state['human_approved'] else 'Rejected'}\n\n"
        f"{state['merged_results']}"
    )
    return {"final_report": report}

# 3. Build the Graph Engine
workflow = StateGraph(SRSState)

# Add Nodes
workflow.add_node("document_analyzer", document_analyzer)
workflow.add_node("requirement_agent", requirement_agent)
workflow.add_node("risk_agent", risk_agent)
workflow.add_node("architecture_agent", architecture_agent)
workflow.add_node("test_case_agent", test_case_agent)
workflow.add_node("merge_results", merge_results)
workflow.add_node("human_review", human_review)
workflow.add_node("final_report", generate_final_report)

# Add Edges (Mapping to your diagram)
workflow.add_edge(START, "document_analyzer")

# Parallel Branching
workflow.add_edge("document_analyzer", "requirement_agent")
workflow.add_edge("document_analyzer", "risk_agent")

workflow.add_edge("requirement_agent", "architecture_agent")
workflow.add_edge("risk_agent", "test_case_agent")

# Fan-in / Merging
workflow.add_edge("architecture_agent", "merge_results")
workflow.add_edge("test_case_agent", "merge_results")

# Final Sequence
workflow.add_edge("merge_results", "human_review")
workflow.add_edge("human_review", "final_report")
workflow.add_edge("final_report", END)

# 4. Compile the Workflow
app = workflow.compile()

# --- Test Execution ---
if __name__ == "__main__":
    print("\nStarting AI Document Processing Workflow...\n" + "="*45)
    
    # Run the graph with a simulated SRS document
    initial_input = {"input_srs": "E-Commerce System v2.0 Requirements"}
    final_state = app.invoke(initial_input)
    
    print("\n" + "="*45)
    print(final_state["final_report"])