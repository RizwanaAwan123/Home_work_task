import asyncio
from connection import config
from agents import Agent, Runner, function_tool, RunContextWrapper
from pydantic import BaseModel


class Book(BaseModel):
    id: str
    title: str
    writer: str
    available: bool

book = Book(
    id="BOOK-357",
    title="Python Programming",
    writer="John doe",
    available=True
)


@function_tool
def book_info(wrapper: RunContextWrapper[dict]):
    b = Book(**wrapper.context)  
    status = "✅ Available" if b.available else "❌ Not Available"
    return f"📚 {b.title} by {b.writer}\nStatus: {status}"


book_agent = Agent(
    name="LibraryHelper",
    instructions="Answer questions about books using the tool.",
    tools=[book_info]
)


async def main():
    result = await Runner.run(
        book_agent,
        "Is Python Programming book available?",
        run_config=config,
        context=book.model_dump()   
    )
    print(result.final_output)

if __name__ == "__main__":   
    asyncio.run(main())