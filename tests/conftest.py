"""Test configuration and fixtures for pytest."""

import pytest
from src.knowledge_chat.dependencies.get_vector_store import get_vector_store
from src.knowledge_chat.dependencies.get_embedding_service import get_embedding_service
from src.knowledge_chat.dependencies.get_llm_service import get_llm_service


@pytest.fixture
def vector_store():
    """Fixture for vector store."""
    return get_vector_store()


@pytest.fixture
def embedding_service():
    """Fixture for embedding service."""
    return get_embedding_service()


@pytest.fixture
def llm_service():
    """Fixture for LLM service."""
    return get_llm_service()


@pytest.fixture
def sample_documents():
    """Fixture for sample documents."""
    return [
        "Phép cộng 1+1=2 là phép tính cơ bản",
        "Phép trừ 3-1=2 cũng là toán học cơ bản",
        "Modern teaching methods include active learning",
    ]


@pytest.fixture
def sample_messages():
    """Fixture for sample messages."""
    from src.knowledge_chat.domain.entities.message import Message, MessageType
    return [
        Message(type=MessageType.USER, content="1+1 bằng bao nhiêu?"),
    ]
