import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.agent_toolkits.load_tools import load_tools
from langchain.agents import create_react_agent, AgentExecutor
from langchain_core.prompts import PromptTemplate

load_dotenv()

def run_assignment_1():
    # 1. Initialize the LLM
    llm = ChatOpenAI(model="gpt-4o", temperature=0)

    # 2. Load the Calculator and Wikipedia Search tools
    tools = load_tools(["llm-math", "wikipedia"], llm=llm)

    # 3. The exact internal reasoning prompt required for a ReAct Agent
    template = """Answer the following questions as best you can. You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought:{agent_scratchpad}"""

    prompt = PromptTemplate.from_template(template)

    # 4. Initialize the modern ReAct Agent and its Executor
    agent = create_react_agent(llm, tools, prompt)
    
    # The Executor is what actually runs the loop and prints the verbose Thought/Action trace
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

    print("--- Assignment 1: Self-Correcting Agent ---")
    query = "Multiply the birth year of Albert Einstein by 5."
    
    # 5. Execute the agent using .invoke() instead of .run()
    agent_executor.invoke({"input": query})

if __name__ == "__main__":
    run_assignment_1()