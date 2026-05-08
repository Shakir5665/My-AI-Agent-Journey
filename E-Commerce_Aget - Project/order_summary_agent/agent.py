from google.adk.agents import LlmAgent


order_summary_agent = LlmAgent(
    name="order_summary_agent",
    model="gemini-3.1-flash-lite-preview",

    description=" This order summary agent give the complete summary of the complete summary of the order",

    instruction="""
        Goal:
            - Read the complete order information frfom the session state.
            - Present the friendly and clear summary of the order to the user.
            -
        Use the following inormation from the state object and generate the order summary. the summary should be user friendly should look like hoe amazon generate them print the total price by multiplying with the quantity in the sessiona state with the summary.

            {Name} {E-mail} {Mobile Number}
            {Product} {Quantity} {Price} {category} {Shipping Address}
        
        
        Rule :
            - Read only from state; don't invent random information that are not in session sate
            - if user ask for any updates in their order you should call the curresponding agent and intruct to change the details with the user need andinsrruct to update the ssate with new data.
""" ,
 tools=[] ,
 sub_agents= []
)