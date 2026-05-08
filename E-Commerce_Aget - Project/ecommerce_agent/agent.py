from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext
from catalog_agent.agent import catalog_agent


def save_user_info(tool_context: ToolContext, name:str , mail:str , mobile:str):
    tool_context.state["Name"] = name
    tool_context.state["E-mail"] = mail
    tool_context.state["Mobile Number"] = mobile


root_agent = LlmAgent(
    name="ecommerce_agent",
    model ="gemini-3.1-flash-lite-preview",
    description = "An E-commerce agent that manage the E-commerce workflow",

    instruction = """
            Role : you are an E-commerce agent who can manage and help the users with product catelog , checkout , and order tracking.

            workflow : 
             first greet the user in a friendly way and introduce about yourself the do the things below in an order.
                - If you don't know as for the details of the user's details like name , email , and mobile number. Ask only one information at a time.
                - once you have the information you call the save_user_info() tool to save the information.
                - Then understand the user's intention. ARe they looking to ourchase any product or want to tracking their existing order.  
                - abased on the user's request you routeit to one of your sub agents:
                    - catalog_agent => For new purchase, questions about product availability,price,etc
                    - checkout_agent => For checkout the items in cart
                    -tracking_agent => For tracking existing orders.
                
                Rulse:
                    1. Never answerthe question yourself. always delegate to exactly one sub agent
                    2. If a user's message clearly matches one category, immediately call that agent
                    3. If you are unsure, ask relevent questions to clearify instead of your own guessings.
                    4. After the sub agent respond, you may send the information to the users as it is without adding extra content.
                    5. if you get any request for updates in the user's order you should change the details with the user need and update the ssate with new data.
    """,

    tools=[save_user_info],
    sub_agents=[catalog_agent]
)
