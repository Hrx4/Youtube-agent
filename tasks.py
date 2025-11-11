from crewai import Task
from textwrap import dedent
# from agents import blog_researcher, blog_writer
# from tools import yt_tools

# research_task = Task(
#     description= "Identify the most relevant video content for the topic {topic} from yt channel {youtube_channel_handle}",
#     expected_output="A comprehensive and insightful 3 paragraph long report based on video content for the topic {topic} from yt channel",
#     tools=[yt_tools],
#     agent=blog_researcher 
# )

# write_task = Task(
#     description= "Write a blog post for the topic {topic} from yt channel",
#     expected_output="Summerize the information from the video content for the topic {topic} from yt channel {youtube_channel_handle} and create the content for the blog",
#     tools=[yt_tools],
#     agent=blog_writer,
#     async_execution=False,
#     output_file="blog_post.md"
# )


class YoutubeAutomationTasks():
    def manage_youtube_video_creation(self , agent , video_topic , video_details):
        return Task(
            description=dedent(f"""Oversee the YouTube prepration process including market research, title ideation, description creation, and email creation reqired to make a YouTube video. The ultimate goal is for you to generate a report including a research table, potential high click-through-rate titles, a YouTube video description, and an emails newsletter update about the new video.
                The video topic is: {video_topic}
                The video details are: {video_details}

                Here is an example report that you can use as a template:
                - It is important to note that the example report only contains 2 videos, but the final report should contain 15 videos.
                - It is important to note that the example report only contains 3 potential high CTRO titles, but the final report should contain 10 titles.

                Example Report:
                #YouTube Competition Research Table:
                -Video 1:
                    - Title: "How to Make a YouTube Video"
                    - View Count: 100,000
                    - Days Since Published: 30
                    - Channel Subscriber Count: 1,000
                    - Video URL: https://www.youtube.com/watch?v=1234
                    
                -Video 2:
                    - Title: "How to Make a YouTube Video"
                    - View Count: 100,000
                    - Days Since Published: 30
                    - Channel Subscriber Count: 1,000
                    - Video URL: https://www.youtube.com/watch?v=1234

                # Potential High CTRO Titles:
                    - How to Make a YouTube Video
                    - How to Make a YouTube Video in 2021
                    - How to Make a YouTube Video for Beginners
                    [THE REST OF THE POTENTIAL HIGH CTRO TITLES GO HERE]

                # YouTube Video Description:
                    Download the CrewAI Source Code Here:
                    https://google.com/crewai-updated-tutorial-hierarchical

                    Don't forget to Like and Subscribe if you're a fan of free source code

                    Ready to lead an AI revolution? Watch and learn how to build your own CrewAI from the ground up using the latest CrewAI fe

                    Stay updated with my latest projects and insights:
                    LinkedIn: https://www.linkedin.com/in/kamal_4256/
                    Twitter: https://twitter.com/kamal_ai 
                    
                    Resources:

                    https://github.com/hrx4/crewAI-examples/
                    https://www.crewai.io/
                    https://twitter.com/kamal_ai
                    https://serper.dev/
                    
                    Email Announcement:

                    Subject: New CrewAI Tutorial: Learn How To Use the Latest CrewAI Features

                    Hey [FIRST NAME GOES HERE]!

                    Exciting update: CrewAI's new version is here, making it quicker and more dependable!

                    You loved our first CrewAI tutorial, so I just published a new one for you.

                    In this tutorial, you'll get up to speed with CrewAI's new features. We'll then apply these updates by building an AI News

                    [VIDEO PREVIEW HERE]

                    Here's what's in store:
                    
                    Learn to manage a team with CrewAI's new Hierarchical workflow.
                    Discover how asynchronous tasks can boost your efficiency.
                    Find out how the Expected Output feature ensures accuracy and reliability.
                    Plus, lots more insights!
                    Dive into the tutorial to explore CrewAI's enhanced functions:

                    [VIDEO PREVIEW HERE]

                    Questions or want to share how you're doing? Email me or comment on YouTube.

                    Happy coding!

                    Cheers,
                    Kamal paul
                """),
            agent=agent,
            output_file="output/youtube_video_report.txt",
            expected_output=dedent(f"""
                        Generate a report that is formatted exactly like the example report provided to you earlier.
                        Make sure the report contains 15 videos, 10 potential high CTRO titles, a YouTube video description, and an email newslett The researched video should have all the required details and valid URLs.         
                 """)  
        )
    
    def manage_youtube_video_research(self , agent , video_topic , video_details):
        return Task(
            description=dedent(f"""For a given video topic and description, search youtube videos to find
                15 high-performing YouTube videos on the same topic. Once you have found the videos, research the YouTube video details to finish populate the missing fields in the research CSV. When delegating tasks to other agents, make sure you include the URL of the video that you need them to research.
                
                This research CSV which will be used by other agents to help them generate titles and other aspects of the new YouTube video that we are planning to create.
                Research CSV Outline:
                - Title of the video
                - View count
                - Days since published
                - Channel subscriber count
                - Video URL

                The video topic is: {video_topic} 
                The video details is: {video_details}

                Important Notes:
                - Make sure the CSV uses; as the delimiter
                - Make sure the final Research CSV Outline doesn't contain duplicate videos
                - It is SUPER IMPORTANT that you properly match up view counts, subscriber counts, and everything else to the video URL.
                - It is SUPER IMPORTANT that you only populate the research CSV with real YouTube videos and YouTube URLs that actually link to the YouTube Video.
            """),
            agent=agent,
            expected_output=dedent(f"""
                    Video Title; View Count; Days Since Published; Channel Subscriber Count; Video URL 
                    How to Make a YouTube Video; 100,000; 30; 1,000; https://www.youtube.com/watch?v=1234; 
                    How to Get Your First 1000 Subscribers; 100,000; 30; 1,000; https://www.youtube.com/watch?v=1234; 
                """)
        )
        
    def create_youtube_video_title(self , agent , video_topic , video_details):
        return Task(
            description=dedent(f"""Create 10 potential titles for a given YouTube video topic and description.
                    It is also very important to use researched videos to help you generate the titles.
                    The titles should be less than 70 characters and should have a high click-through-rate.
                    
                    Video Topic: {video_topic}
                    Video Details: {video_details}
                    """),
            agent=agent,
            expected_output=dedent(f"""
                    - CrewAI Tutorial for Beginners: Learn How To Use Latest CrewAI Features
                    - CrewAI Tutorial: Complete Crash Course for Beginners
                    - How To Connect Local LLMS to CrewAI [Ollama, Llama2, Mistral]
                    - How to Use CrewAI to Automate Your Workflow
                    - CrewAI Tutorial: How to Build a Digital Workforce
                """)
        )
        
    def create_youtube_video_description(self , agent , video_topic , video_details):
        return Task(
            description=dedent(f"""Create a description for a given YouTube video topic and description.
                
                Video Topic: {video_topic}
                Video Details: {video_details}
                """),
            agent=agent,
            expected_output=dedent(f"""
                Download the CrewAI Source Code Here:
                https://google.com/crewai-updated-tutorial-hierarchical

                Don't forget to Like and Subscribe if you're a fan of free source code

                Ready to lead an AI revolution? Watch and learn how to build your own CrewAI from the ground up using the latest CrewAI fe

                Stay updated with my latest projects and insights:
                LinkedIn: https://www.linkedin.com/in/kamal_4256/
                Twitter: https://twitter.com/kamal_ai

                Resources:
                [LEAVE BLANK]

                Timestamps: [LEAVE BLANK]
            """)
        )
        
    def create_email_announcement(self , agent , video_topic , video_details):
        return Task(
        description=dedent(f"""Create an engaging email announcement for a new YouTube video release based on the provided topic and details. 
            The goal is to write a short, attention-grabbing email newsletter that encourages subscribers to watch the new video.

            The email should include:
            - A catchy subject line that increases open rates.
            - A personalized greeting (use [FIRST NAME GOES HERE] as a placeholder).
            - A concise summary of what the video covers and why it’s valuable.
            - A clear call-to-action with a link to the YouTube video.
            - A friendly and professional sign-off with the creator’s name and contact links.

            Keep the tone friendly, concise, and informative — aim for excitement and clarity.
            
            Video Topic: {video_topic}
            Video Details: {video_details}

            Important Notes:
            - Make sure the subject line is short and has high click potential.
            - Keep the email body under 200 words.
            - Use markdown formatting for readability (e.g., bold key phrases, bullet points).
            - Use placeholders [VIDEO LINK HERE] and [FIRST NAME GOES HERE] where applicable.
        """),
        agent=agent,
        expected_output=dedent(f"""
            Subject: New CrewAI Tutorial Just Dropped 🚀 — Learn the Latest Features!

            Hey [FIRST NAME GOES HERE]! 👋

            Exciting news — I’ve just published a brand-new tutorial on **CrewAI’s latest update**!  
            This video dives into the new hierarchical task system, async execution, and expected output features that make CrewAI even more powerful.

            🎥 Watch it here: [VIDEO LINK HERE]

            Here's what you'll learn:
            - How to build your own digital workforce with CrewAI
            - Manage AI agents like a pro
            - Boost efficiency with new asynchronous workflows

            Don’t miss out — this tutorial will level up your AI automation game.

            Cheers,  
            Kamal Paul  
            [LinkedIn] | [Twitter] | [Website]
        """)
        )