from crewai import Crew, Process
from agents import YoutubeAutomationAgent
from tasks import YoutubeAutomationTasks
from tools.yt_video_details_tool import YoutubeVideoDetailsTool
from tools.yt_video_search_tool import YoutubeVideoSearchTool
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

OpenAIGPT = ChatOpenAI(
    base_url="http://localhost:11434",
    api_key="None",
    model_name="ollama/llama3.1"
)

youtube_video_search_tool = YoutubeVideoSearchTool()
youtube_video_details_tool = YoutubeVideoDetailsTool()

agent = YoutubeAutomationAgent()

youtube_manager = agent.youtube_manager()
research_manager = agent.research_manager(
    youtube_video_details_tool=youtube_video_details_tool , 
    youtube_video_search_tool=youtube_video_search_tool
)
title_creator = agent.title_creator()
description_creator = agent.description_creator()
email_creator = agent.email_creator()

video_topic = "Automating Tasks using CrewAi"
video_details= """
In this video, we're diving into the innovative ways I'm using CrewAI 
to automate my YouTube channel. From conducting thorough research to 
streamline video preparation, CrewAI is revolutionizing how I create 
content. But that's not all - I'm also exploring how to harness the power 
of CrewAI to generate personalized emails for my subscribers. Join me on this journey as 
I unlock the potential of AI to enhance my YouTube channel and connect with my audience like never before.
"""

tasks = YoutubeAutomationTasks()

manage_youtube_video_creation = tasks.manage_youtube_video_creation(
    agent=youtube_manager,
    video_topic=video_topic,
    video_details=video_details
)

create_youtube_video_description = tasks.create_youtube_video_description(
    agent=description_creator,
    video_topic=video_topic,
    video_details=video_details
)

create_youtube_video_title = tasks.create_youtube_video_title(
    agent=title_creator,
    video_topic=video_topic,
    video_details=video_details
)

manage_youtube_video_research = tasks.manage_youtube_video_research(
    agent=research_manager,
    video_topic=video_topic,
    video_details=video_details
)

create_email_announcement = tasks.create_email_announcement(
    agent=email_creator,
    video_topic=video_topic,
    video_details=video_details
)

crew = Crew(
    agents=[
        youtube_manager,
        research_manager,
        title_creator,
        description_creator,
        email_creator
    ],
    tasks=[
        manage_youtube_video_creation,
        create_youtube_video_description,
        create_youtube_video_title,
        manage_youtube_video_research,
        create_email_announcement
    ],
    process= Process.hierarchical,
    manager_llm=OpenAIGPT
)

results = crew.kickoff()

print("Crew useage" , crew.usage_metrics)

print("Results" , results)
