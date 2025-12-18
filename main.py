from allAgents.sales_manager import sales_manager
from agents import Runner, trace
import asyncio

message = "Send out a cold sales email addressed to Dear CEO from Alice"

async def main():
    with trace("Automated SDR"):
        result = await Runner.run(sales_manager, message)
    print(result)


if __name__ == "__main__":
    asyncio.run(main())