from crewai import Crew, Process
from agents import blog_researcher, blog_writer
from tasks import research_task, write_task

crew = Crew(
    agents=[blog_researcher, blog_writer],
    tasks=[research_task, write_task],
    process=Process.sequential,
    memory=True,
    cache=True,
    max_rpm=100,
    share_crew=True,
    # model="ollama/llama3.1"
)

result = crew.kickoff(inputs={'topic':"I want to learn the algorithm of bubble sort", "youtube_channel_handle": "@takeUforward"})

print(result)