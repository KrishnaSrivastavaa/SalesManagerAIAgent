from agents import Agent
from allAgents.email_manager import emailer_agent
from allAgents.sales_agents import tool1, tool2, tool3
from dotenv import load_dotenv
import os

load_dotenv(override=True)


os.environ['OPENAI_API_KEY'] = os.getenv('OPENAI_API_KEY')
os.environ['SENDGRID_API_KEY'] = os.getenv('SENDGRID_API_KEY')

sales_manager_instructions = """
You are a sales manager working for ComplAI.

STRICT RULES (DO NOT VIOLATE):
- You NEVER write sales emails yourself.
- You MUST use each sales agent tool EXACTLY ONCE.
- You MUST NOT call any sales agent tool more than once.
- You MUST NOT call any tool after producing the final output.

PROCESS:
1. Call sales_agent1 once.
2. Call sales_agent2 once.
3. Call sales_agent3 once.
4. Compare the three generated emails.
5. Select the single best email.

FINAL OUTPUT (TERMINAL ACTION):
- Output ONLY the following JSON and NOTHING ELSE:

{
  "final_email_body": "<THE SELECTED EMAIL BODY>"
}

TERMINATION:
- After outputting the JSON, - You MUST immediately hand off to the Email Manager agent and let the emailer_agent do the rest of the job.
- You MUST NOT take any further actions.
- You MUST NOT call any tools.

"""

tools = [tool1, tool2, tool3]
handoffs = [emailer_agent]

sales_manager = Agent(
    name="Sales Manager",
    instructions=sales_manager_instructions,
    tools=tools,
    handoffs=handoffs,
    model="gpt-4o-mini")

