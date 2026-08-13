from transcript import get_transcript
from processor import (
    process_transcript,
    create_chunks
)
from embeddings import EmbeddingService
from vector_store import VectorStore


VIDEO_ID = "YOUR_VIDEO_ID"



# 1. Get transcript


transcript = get_transcript(VIDEO_ID)

if transcript is None:
    raise SystemExit(
        "Transcript could not be fetched."
    )



# 2. Process transcript


segments = process_transcript(
    transcript,
    VIDEO_ID
)



# 3. Create chunks


chunks = create_chunks(
    segments
)

print(
    f"Created {len(chunks)} chunks."
)



# 4. Generate embeddings


embedding_service = EmbeddingService()

texts = [
    chunk["text"]
    for chunk in chunks
]

embeddings = (
    embedding_service.generate_embeddings(
        texts
    )
)


print(
    f"Generated {len(embeddings)} embeddings."
)



# 5. Store in ChromaDB


vector_store = VectorStore()

vector_store.add_chunks(
    chunks,
    embeddings
)


print(
    "Stored chunks in ChromaDB."
)

print(
    "Total documents:",
    vector_store.count()
)