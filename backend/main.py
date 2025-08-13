from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import httpx
from youtube_transcript_api import (
    YouTubeTranscriptApi,
    TranscriptsDisabled,
    NoTranscriptFound,
)

app = FastAPI()

# Thêm CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class YoutubeLink(BaseModel):
    url: str


async def summarize_text(text: str) -> str:
    """Gọi API summarize để tóm tắt text."""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "https://0e746c1e279c.ngrok-free.app/summarize",
                json={"text": text},
                headers={"Content-Type": "application/json"},
                timeout=60.0,
            )
            if response.status_code == 200:
                return response.json().get("summary", "Không thể tóm tắt")
            else:
                return f"Lỗi API summarize: {response.status_code}"
    except Exception as e:
        return f"Lỗi khi gọi API summarize: {str(e)}"


def extract_video_id(url: str) -> str:
    """Extract the video ID from a YouTube URL."""
    import re

    # Hỗ trợ nhiều dạng link YouTube
    patterns = [
        r"youtu\.be/([\w-]{11})",
        r"youtube\.com/watch\?v=([\w-]{11})",
        r"youtube\.com/embed/([\w-]{11})",
        r"youtube\.com/v/([\w-]{11})",
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    raise ValueError("Không thể lấy video ID từ link YouTube.")


@app.post("/get-transcript")
async def get_transcript(link: YoutubeLink):
    try:
        video_id = extract_video_id(link.url)
        ytt_api = YouTubeTranscriptApi()
        transcript = ytt_api.fetch(video_id, languages=["vi", "en"])
        text = " ".join([item.text for item in transcript])

        # Gọi API summarize để tóm tắt
        summary = await summarize_text(text)

        return {"transcript": text, "summary": summary}
    except (TranscriptsDisabled, NoTranscriptFound):
        raise HTTPException(
            status_code=404, detail="Không tìm thấy transcript cho video này."
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
