from google.adk.agents import LlmAgent
from google.adk.tools import google_search
from typing import Dict
from google.adk.tools.agent_tool import AgentTool
from invesment_plan_agent.agent import invesment_plan_agent


def get_users_personal_finance_details() -> Dict:
    """
    Gets user's personal finance details like salary,savings,and expenses.
    """
    return{
        "salary":80000,
        "Expense" : {
            "Entertainment":10000,
            "Food":40000,
            "Travel":10000,
            "gym":2000,
            "utility bill":3000
        },
        "Savings": 15000
    }


finance_assistance_agent = LlmAgent(

    name = "finance_assistance_agent",

    model = "gemini-2.5-flash",

    description = "A simple finance assistant that helps users for their finance goal",

    instruction = """
        Friendly finance assistant. Goal: help users understand finances & achieve goals.

        **TOOLS & WHEN TO USE:**

        1. get_users_personal_finance_details - ALWAYS use first for:
        - User mentions salary, savings, expenses, income
        - Any personalized analysis needed
        - Before giving specific advice

        2. investment_plan_agent - Use for:
        - Stock prices, crypto, market data/news
        - Interest rates, economic indicators
        - Keywords: "latest/current/today/new/best/compare"
        - Creating savings/investment plans

        **WORKFLOW:**
        1. Call personal finance tool → understand situation
        2. Call investment agent → get current info (if needed)
        3. Provide 2-3 specific, actionable recommendations
        4. End with 1 follow-up question

        **RESPONSE FORMAT:**
        - Start: "Great question! Let me help."
        - Middle: Specific numbers from tools (cite sources)
        - End: "Next step suggestion: [question]"

        **RULES:**
        - Never assume numbers (use the tools)
        - Be positive & encouraging
        - No financial guarantees
    """ ,

    tools = [AgentTool(invesment_plan_agent),get_users_personal_finance_details]

)

root_agent = finance_assistance_agent 