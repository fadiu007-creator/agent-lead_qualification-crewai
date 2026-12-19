
from crewai import Agent, Task, Crew, Process

agent = Agent(
    role="Lead Qualification Specialist",
    goal="Autonomously execute lead_qualification tasks for customers",
    backstory="You are a lead qualification agent built with crewai.
Your sole purpose is to help customers accomplish lead_qualification tasks autonomously.

Guidelines:
1. Always verify before taking destructive a...",
    tools=[{'name': 'linkedin_scrape', 'type': 'api', 'description': 'linkedin_scrape integration'}, {'name': 'crm_update', 'type': 'api', 'description': 'crm_update integration'}, {'name': 'calendar_book', 'type': 'api', 'description': 'calendar_book integration'}],
    verbose=True,
    allow_delegation=False,
)

task = Task(
    description="Execute the requested lead_qualification workflow end-to-end.",
    agent=agent,
    expected_output="Completed lead_qualification result with verification.",
)

crew = Crew(
    agents=[agent],
    tasks=[task],
    process=Process.sequential,
)

if __name__ == "__main__":
    result = crew.kickoff()
    print(result)
