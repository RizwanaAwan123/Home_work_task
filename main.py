import asyncio
from connection import config
from agents import Agent, Runner, function_tool, RunContextWrapper
from pydantic import BaseModel


class BankAccount(BaseModel):
    acc_number: str
    holder_name: str
    balance: float
    acc_type: str


my_account = BankAccount(
    acc_number="ACC-98765",
    holder_name="Noor Awan",
    balance=75500.50,
    acc_type="Savings"
)


@function_tool
def show_account_info(wrapper: RunContextWrapper[dict]):
    acc = BankAccount(**wrapper.context)  
    return (
        f"🏦 Bank Account Information\n"
        f"Holder    : {acc.holder_name}\n"
        f"Number    : {acc.acc_number}\n"
        f"Type      : {acc.acc_type}\n"
        f"Balance   : PKR {acc.balance}\n"
    )

 
bank_agent = Agent(
    name="BankHelper",
    instructions="Always fetch account details using the tool.",
    tools=[show_account_info]
)

# runner
async def main():
    result = await Runner.run(
        bank_agent,
        "Give me my bank account details",
        run_config=config,
        context=my_account.model_dump()  
    )
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())