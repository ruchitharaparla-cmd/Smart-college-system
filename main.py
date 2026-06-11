from dotenv import load_dotenv

from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

from tools import (
    attendance_calculator,
    result_calculator,
    fee_balance_calculator,
    library_fine_calculator,
    hostel_fee_calculator
)

load_dotenv()

# LLM
llm = ChatGroq(
    model="llama-3.1-8b-instant"
)

# Tools
tools = [
    attendance_calculator,
    result_calculator,
    fee_balance_calculator,
    library_fine_calculator,
    hostel_fee_calculator
]

# Prompt
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are an AI College Assistant.

            Use tools whenever required.
            Automatically identify the user's request.
            """
        ),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ]
)

# Agent
agent = create_tool_calling_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)

# Executor
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)

# Chat Loop
while True:

    query = input("\nEnter Query: ")

    if query.lower() == "exit":
        break

    response = agent_executor.invoke(
        {"input": query}
    )

    print("\nResponse:")
    print(response["output"])