import asyncio
from connection import config
from agents import Agent, Runner, function_tool, RunContextWrapper
from pydantic import BaseModel


class Student(BaseModel):
    roll_no: str
    name: str
    courses: int
    department: str = "Unknown"  


student = Student(
    name="Muhammad Shazain",
    roll_no="STU-123",
    courses=3,
    department="Computer Science"
)


@function_tool
def student_profile(wrapper: RunContextWrapper[Student]):
    st = wrapper.context
    return (
        f"🎓 Student Profile\n"
        f"Name      : {st.name}\n"
         f"Roll No   : {st.roll_no}\n"
        f"Courses   : {st.courses}\n"
        f"Department : {st.department}\n"
        
    )


student_agent = Agent(
    name="StudentAssistant",
    instructions="Provide complete student info when asked.",
    tools=[student_profile]
)


async def main():
    result = await Runner.run(
        student_agent,
        "Can you show me my profile?",
        run_config=config,
        context=student
    )
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())