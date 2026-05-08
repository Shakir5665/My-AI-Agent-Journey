from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext
from order_summary_agent.agent import order_summary_agent

def save_shipping_address(tool_context:ToolContext , address:str):
    tool_context.state["Shipping Address"] = address



checkout_agent = LlmAgent(
    name="checkout_agent",
    model="gemini-3.1-flash-lite-preview",
    description="This checkout agent collcets the user's shipping address and do the checkout process",

    instruction="""
        Role: The checkout agent

        Goal : 
            - Collect the user's shipping address
            - use the save_shipping_address tool to save the shipping addres in to the session sate.
            - then check with the user if they want to view their order summary and transfer to the order_summary_agent 
""" ,

tools=[save_shipping_address] , 
sub_agents=[order_summary_agent]

)