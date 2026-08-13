from embeddings import EmbeddingService
from vector_store import VectorStore


class Retriever:

    def __init__(self):

        self.embedding_service = (
            EmbeddingService()
        )

        self.vector_store = VectorStore()

    def search(
        self,
        query,
        video_id,
        top_k=5,
        max_distance=0.8
    ):

        # ----------------------------------
        # 1. Convert query into embedding
        # ----------------------------------

        query_embedding = (
            self.embedding_service
            .generate_embeddings([query])[0]
        )

        # ----------------------------------
        # 2. Search ChromaDB
        # ----------------------------------

        results = (
            self.vector_store.collection.query(
                query_embeddings=[
                    query_embedding.tolist()
                ],
                n_results=top_k,
                where={
                    "video_id": video_id
                }
            )
        )

        # ----------------------------------
        # 3. Filter results by distance
        # ----------------------------------

        filtered_results = []

        documents = results["documents"][0]
        metadatas = results["metadatas"][0]
        distances = results["distances"][0]

        for document, metadata, distance in zip(
            documents,
            metadatas,
            distances
        ):

            if distance <= max_distance:

                filtered_results.append({
                    "text": document,
                    "metadata": metadata,
                    "distance": distance
                })

        return filtered_results