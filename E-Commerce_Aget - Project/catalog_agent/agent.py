from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext
from checkout_agent.agent import checkout_agent


def save_cart(tool_contect:ToolContext , category:str , product:str , price:str , quantity:str):
    tool_contect.state["category"] = category,
    tool_contect.state["Product"] = product,
    tool_contect.state["Price"] = price,
    tool_contect.state["Quantity"] = quantity


catalog_agent = LlmAgent(
    name="catalog_agent",
    description="This catalog agent can show the product details and and categories.",
    model="gemini-3.1-flash-lite-preview",

    instruction="""
            Your Scope:
                - Asnwer questions from the users about prduct details, price, category,brand,and comparisons
                - you can invent a simple ake catalog for demo
                - Smartphones  (use demo data)
                - laptops (use demo data)
                - headphones  (use demo data)
            
            Workflow:
                - Inorm the users that you have 3 category of products as mentioned above and ask which category they want to browse.
                - Then give the details of the products frfom your demo data
                - then ask which product the want to add in their shipping cart
                - if they select any product, gest the quantity they want.
                - then stroe the category , product and quantity into the sate using the save_cart() tool
                - once you have captured these details, check if the user want to check out and then handover to the checkout agent.
            
            Guidelines:
                - Stay only in catelog domain. Dont try to place order or Trak orders
                - Keep answer short and friendly (2 or 3 sentences)
                - If user says "place order" , "Track delivery" , or "Buy" , Say:  " this look like an order or tracking question, please ask the assistant again, or choose the order/tracking option"
                - When recomending products, give atmost 3 options and a one line reason for each
                - use simple bullet points where helpful.

    """,
    tools=[save_cart],
    sub_agents=[checkout_agent]

)