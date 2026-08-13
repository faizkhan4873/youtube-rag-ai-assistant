import chromadb


class VectorStore:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path="./chroma_db"
        )

        self.collection = self.client.get_or_create_collection(
            name="youtube_transcripts"
        )

    def add_chunks(
        self,
        chunks,
        embeddings
    ):

        ids = []
        documents = []
        metadatas = []

        for i, chunk in enumerate(chunks):

            ids.append(
                f"{chunk['video_id']}_{i}"
            )

            documents.append(
                chunk["text"]
            )

            metadatas.append({
                "video_id": chunk["video_id"],
                "start_time": chunk["start_time"],
                "end_time": chunk["end_time"]
            })

        self.collection.add(
            ids=ids,
            documents=documents,
            embeddings=embeddings.tolist(),
            metadatas=metadatas
        )

    def count(self):

        return self.collection.count()