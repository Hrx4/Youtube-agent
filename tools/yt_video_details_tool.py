from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import requests
import os

class VideoDetails(BaseModel):
    title: str
    view_count: int
    like_count: int
    # dislike_count: int
    comment_count: int
    channel_subscriber_count: int

class YoutubeVideoDetailsToolInput(BaseModel):
    video_id:str = Field(... , description="The Youtube video ID")


class YoutubeVideoDetailsTool(BaseTool):
    name:str = "Get Youtube Video Details"
    description:str = "Retrives details for a specific Youtube video"
    args_schema: Type[BaseModel] = YoutubeVideoDetailsToolInput
    
    def _run(self , video_id:str) -> VideoDetails:
        api_key = os.getenv("YOUTUBE_API_KEY")
        url = "https://www.googleapis.com/youtube/v3/videos"
        params = {
            "part" : "snippet,statistics",
            "id" : video_id,
            "key" : api_key
        }
        response = requests.get(url , params=params)
        response.raise_for_status()
        items = response.json().get("items", [])[0]
        if len(items) == 0:
            raise ValueError(f"No video found with ID {video_id}")
        
        title = items["snippet"]["title"]
        view_count = int(items["statistics"].get("viewCount", 0))
        like_count = int(items["statistics"].get("likeCount", 0))
        # dislike_count = items["statistics"]["dislikeCount"]
        comment_count = int(items["statistics"].get("commentCount", 0))
        channel_id = items["snippet"]["channelId"]
        
        channel_url = "https://www.googleapis.com/youtube/v3/channels"
        channel_params = {
            "part" : "statistics",
            "id" : channel_id,
            "key" : api_key
        }
        
        channel_response = requests.get(channel_url , params=channel_params)
        channel_response.raise_for_status()
        channel_items = channel_response.json().get("items", [])[0]
        channel_subscriber_count = int(
            channel_items["statistics"]["subscriberCount"]
        )
        
        # channel_subscriber_count = items["statistics"]["subscriberCount"]
        
        return VideoDetails(
            title=title,
            view_count=view_count,
            like_count=like_count,
            # dislike_count=dislike_count,
            comment_count=comment_count,
            channel_subscriber_count=channel_subscriber_count
        )
        
        