from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from retriever import Retriever
from rag import answer_question
from indexer import index_video


app = FastAPI(
    title="AI YouTube Assistant",
    description="RAG-based question answering over YouTube videos",
    version="1.0.0"
)


retriever = Retriever()


# ----------------------------------
# Request Models
# ----------------------------------

class QuestionRequest(BaseModel):

    video_id: str
    question: str


class VideoRequest(BaseModel):

    youtube_url: str


# ----------------------------------
# Basic endpoints
# ----------------------------------

@app.get("/")
def root():

    return {
        "message": "AI YouTube Assistant API is running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


# ----------------------------------
# Process YouTube Video
# ----------------------------------

@app.post("/process-video")
def process_video(request: VideoRequest):

    try:

        result = index_video(
            request.youtube_url
        )

        return {
            "message": "Video processed successfully.",
            "video_id": result["video_id"],
            "chunks_created": result["chunks_created"]
        }

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Failed to process video."
        )


# ----------------------------------
# Ask Question
# ----------------------------------

@app.post("/ask")
def ask_question(request: QuestionRequest):

    results = retriever.search(
        query=request.question,
        video_id=request.video_id,
        top_k=5,
        max_distance=0.8
    )

    if not results:

        return {
            "answer": (
                "I couldn't find enough information "
                "in the video to answer this question."
            ),
            "sources": []
        }

    answer = answer_question(
        request.question,
        results
    )

    sources = []

    for result in results:

        metadata = result["metadata"]

        sources.append({
            "start_time": metadata["start_time"],
            "end_time": metadata["end_time"]
        })

    return {
        "answer": answer,
        "sources": sources
    }