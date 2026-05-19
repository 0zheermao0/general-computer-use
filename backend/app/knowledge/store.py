from __future__ import annotations

import uuid
from typing import cast

import chromadb
from chromadb.api.types import Metadata
from sentence_transformers import SentenceTransformer

from .policy import RetrievalHit

_CHUNK_SIZE = 512
_CHUNK_OVERLAP = 64
_EMBED_MODEL = "all-MiniLM-L6-v2"


def _chunk_text(text: str, size: int = _CHUNK_SIZE, overlap: int = _CHUNK_OVERLAP) -> list[str]:
    """Split *text* into overlapping character-level chunks."""
    chunks: list[str] = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        if end >= len(text):
            break
        start += size - overlap
    return chunks


class KnowledgeStore:
    """Chroma-backed vector store for knowledge-base documents."""

    def __init__(
        self,
        persist_dir: str = ".data/chroma",
        collection: str = "default",
    ) -> None:
        self._client = chromadb.PersistentClient(path=persist_dir)
        self._collection = self._client.get_or_create_collection(collection)
        self._model = SentenceTransformer(_EMBED_MODEL)

    # ------------------------------------------------------------------
    # Ingestion
    # ------------------------------------------------------------------

    def ingest(self, text: str, source: str, metadata: dict | None = None) -> int:
        """Chunk *text* and add chunks to the collection.

        Returns the number of chunks added.
        """
        if metadata is None:
            metadata = {}

        chunks = _chunk_text(text)
        if not chunks:
            return 0

        embeddings = self._model.encode(chunks).tolist()

        ids = [str(uuid.uuid4()) for _ in chunks]
        metadatas: list[Metadata] = [
            cast(Metadata, {**metadata, "source": source})
            for _ in chunks
        ]

        self._collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=chunks,
            metadatas=metadatas,
        )
        return len(chunks)

    # ------------------------------------------------------------------
    # Retrieval
    # ------------------------------------------------------------------

    def retrieve(self, query: str, n_results: int = 3) -> list[RetrievalHit]:
        """Query the collection and return the top *n_results* hits."""
        count = self._collection.count()
        if count == 0:
            return []

        actual_n = min(n_results, count)
        query_embedding = self._model.encode([query]).tolist()

        results = self._collection.query(
            query_embeddings=query_embedding,
            n_results=actual_n,
            include=["documents", "metadatas", "distances"],
        )

        hits: list[RetrievalHit] = []
        documents = results.get("documents") or [[]]
        metadatas = results.get("metadatas") or [[]]
        distances = results.get("distances") or [[]]

        for doc, meta, dist in zip(documents[0], metadatas[0], distances[0]):
            # Convert L2 distance to a 0-1 similarity score
            score = float(1.0 / (1.0 + dist))
            source_id = str(meta.get("source", "unknown")) if meta else "unknown"
            hits.append(RetrievalHit(source_id=source_id, snippet=doc, score=score))

        return hits
