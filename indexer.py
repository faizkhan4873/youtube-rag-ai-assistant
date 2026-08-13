from transcript import extract_video_id, get_transcript
from processor import process_transcript, create_chunks
from embeddings import EmbeddingService
from vector_store import VectorStore


embedding_service = EmbeddingService()
vector_store = VectorStore()


def index_video(youtube_url):

    # ----------------------------------
    # 1. Extract video ID
    # ----------------------------------

    video_id = extract_video_id(youtube_url)

    if not video_id:
        raise ValueError("Invalid YouTube URL.")

    # ----------------------------------
    # 2. Get transcript
    # ----------------------------------

    transcript = get_transcript(video_id)

    if transcript is None:
        raise ValueError(
            "Could not retrieve transcript."
        )
        
        
    existing = vector_store.collection.get(
    where={
        "video_id": video_id
    }
)

    # ----------------------------------
    # 3. Process transcript
    # ----------------------------------

    segments = process_transcript(
        transcript,
        video_id
    )

    # ----------------------------------
    # 4. Create chunks
    # ----------------------------------

    chunks = create_chunks(
        segments
    )

    if not chunks:
        raise ValueError(
            "No chunks were created."
        )

    # ----------------------------------
    # 5. Generate embeddings
    # ----------------------------------

    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    embeddings = (
        embedding_service
        .generate_embeddings(texts)
    )

    # ----------------------------------
    # 6. Store in ChromaDB
    # ----------------------------------

    vector_store.add_chunks(
        chunks,
        embeddings
    )

    return {
        "video_id": video_id,
        "chunks_created": len(chunks)
    }