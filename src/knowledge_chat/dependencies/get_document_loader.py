"""Dependency provider for the document loader.

This module defines a factory function that initializes and returns
a DocumentLoader implementation using application settings.

Returns a UniversalDocumentLoader that supports .txt, .pdf, and .docx files.
"""

from src.knowledge_chat.domain.interfaces.document_loader import DocumentLoader
from src.knowledge_chat.infrastructure.document_loader.universal_loader import \
    UniversalDocumentLoader


def get_document_loader() -> DocumentLoader:
    """Create and return a configured DocumentLoader instance.

    Returns a UniversalDocumentLoader that can handle multiple document formats
    including text files (.txt), PDFs (.pdf), and Word documents (.docx).

    Returns:
        DocumentLoader: An initialized universal loader for reading documents.
    """

    return UniversalDocumentLoader()
