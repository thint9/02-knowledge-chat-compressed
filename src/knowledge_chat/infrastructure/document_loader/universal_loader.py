"""Universal document loader supporting multiple file formats.

This module provides a unified loader for .txt, .pdf, and .docx files
using appropriate LangChain loaders for each format.
"""

from pathlib import Path
from typing import List

from langchain_community.document_loaders import (
    TextLoader,
    PyPDFLoader,
    Docx2txtLoader,
)
from langchain_core.documents import Document

from src.knowledge_chat.domain.interfaces.document_loader import DocumentLoader


class UniversalDocumentLoader(DocumentLoader):
    """Universal document loader for text, PDF, and Word files."""

    def load(self, file_path: str) -> List[Document]:
        """Load a document and return its content as LangChain Documents.

        Args:
            file_path (str): Path to the document file.

        Returns:
            List[Document]: A list containing one or more LangChain
                Document objects, each with text content and metadata.

        Raises:
            ValueError: If the file type is not supported.
        """
        file_ext = Path(file_path).suffix.lower()
        
        # Select appropriate loader based on file extension
        if file_ext == ".txt":
            loader = TextLoader(file_path, encoding="utf-8")
        elif file_ext == ".pdf":
            loader = PyPDFLoader(file_path)
        elif file_ext in [".doc", ".docx"]:
            loader = Docx2txtLoader(file_path)
        else:
            raise ValueError(f"Unsupported file type: {file_ext}")
        
        # Load documents
        documents = loader.load()

        # Ensure each document has the filename in metadata
        filename = Path(file_path).name
        for doc in documents:
            doc.metadata["source"] = filename
            doc.metadata["file_type"] = file_ext.lstrip(".")

        return documents
