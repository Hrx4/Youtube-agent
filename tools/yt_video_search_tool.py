from crewai.tools import BaseTool
from typing import List, Type
from pydantic import BaseModel, Field
import requests
import os
from datetime import datetime,timezone

class VideoSearchResult(BaseModel):
    video_id: str
    title: str
    channel_id: str
    channel_title: str
    day_since_published: int

class youtubeVideoSearchToolInput(BaseModel):
    """Input for the YoutubeVideoSearchTool"""
    keyword:str = Field(... , description="The search keyword")
    max_results: int = Field(
        10 , description="The maximum number of results to return"
    )

class YoutubeVideoSearchTool(BaseTool):
    name:str = "Search Youtube Videos"
    description:str = "Search youtube videos based on a keyword and returns a list of video search results"
    args_schema: Type[BaseModel] = youtubeVideoSearchToolInput
    
    def _run(self, keyword:str , max_results:int) -> List[VideoSearchResult]:
        api_key = os.getenv("YOUTUBE_API_KEY")
        url = "https://www.googleapis.com/youtube/v3/search"
        params = {
            "part": "snippet",
            "maxResults": max_results,
            "q": keyword,
            "key": api_key,
            "type": "video"
        }
        response = requests.get(url , params=params)
        response.raise_for_status()
        items = response.json().get("items", [])
        
        results = []
        for item in items:
            video_id = item["id"]["videoId"]
            title = item["snippet"]["title"]
            channel_id = item["snippet"]["channelId"]
            channel_title = item["snippet"]["channelTitle"]
            publish_date = datetime.fromisoformat(
                item["snippet"]["publishedAt"].replace("Z", "+00:00")).astimezone(timezone.utc)
            day_since_published = (datetime.now(timezone.utc)- publish_date).days
            results.append(
                VideoSearchResult(
                    video_id=video_id,
                    title=title,
                    channel_id=channel_id,
                    channel_title=channel_title,
                    day_since_published=day_since_published
                )
            )
        return results
        
        
    