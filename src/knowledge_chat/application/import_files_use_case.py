"""Use case for importing text, PDF, and Word documents into the vector store.

This module defines the ImportFilesUseCase class, which loads
various document types (.txt, .pdf, .docx),
splits them into chunks, generates embeddings,
and stores the results in a vector database along with metadata and original text.
"""

import uuid
import re
from typing import Any, List
from pathlib import Path

# Supported document types
SUPPORTED_TYPES = [".txt", ".pdf", ".doc", ".docx"]

from src.knowledge_chat.domain.interfaces.document_chunker import DocumentChunker
from src.knowledge_chat.domain.interfaces.document_loader import DocumentLoader
from src.knowledge_chat.domain.interfaces.embedding_service import EmbeddingService
from src.knowledge_chat.domain.interfaces.vector_store import VectorStore


class ImportFilesUseCase:
    """Application use case for importing various file types into the vector store."""

    def __init__(
        self,
        document_loader: DocumentLoader,
        chunker: DocumentChunker,
        embedding_service: EmbeddingService,
        vector_store: VectorStore,
    ) -> None:
        """Initialize the use case with its dependencies."""
        self._document_loader = document_loader
        self._chunker = chunker
        self._embedding_service = embedding_service
        self._vector_store = vector_store

    # -----------------------------------------------------
    # Public entry point
    # -----------------------------------------------------

    def invoke(self, file_paths: List[str]) -> None:
        """Import one or more supported files into the vector store."""
        if not file_paths:
            raise ValueError("At least one file path must be provided.")

        # Clear previous knowledge base
        # ❌ Xóa dòng này đi:
        # self._vector_store.delete_all()

        all_chunks: List[str] = []
        all_metadatas: List[dict[str, Any]] = []
        all_documents: List[str] = []

        for path in file_paths:
            ext = Path(path).suffix.lower()  # 🆕 UPDATED: Lấy đuôi file chuẩn hóa

            if ext not in SUPPORTED_TYPES:  # 🆕 UPDATED
                print(f"⚠️ Skipping unsupported file type: {path}")
                continue

            documents = self._document_loader.load(path)

            for doc in documents:
                text = doc.page_content

                # Keep text as-is for all supported formats
                # PDF and DOCX loaders already extract plain text

                chunks = self._chunker.chunk_text(text)

                for i, chunk in enumerate(chunks):
                    all_chunks.append(chunk)
                    all_metadatas.append(
                        {
                            "source": doc.metadata.get("source", path),
                            "chunk_index": i,
                            "file_type": ext.lstrip("."),  # 🆕 UPDATED
                        }
                    )
                    all_documents.append(text)

        if not all_chunks:
            raise ValueError("No valid documents to process. Please upload supported file types.")

        # Generate embeddings for each chunk
        embeddings = self._embedding_service.embed_texts(all_chunks)

        # Persist to vector store
        self._persist_to_vector_store(
            documents=all_documents,
            texts=all_chunks,
            embeddings=embeddings,
            metadatas=all_metadatas,
        )

    # -----------------------------------------------------
    # Private helpers
    # -----------------------------------------------------

    def _persist_to_vector_store(
        self,
        documents: List[str],
        texts: List[str],
        embeddings: List[List[float]],
        metadatas: List[dict[str, Any]],
    ) -> None:
        """Persist the chunks, embeddings, metadata, and documents into the vector store."""
        ids = [str(uuid.uuid4()) for _ in range(len(texts))]
        self._vector_store.add_documents(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas,
        )
