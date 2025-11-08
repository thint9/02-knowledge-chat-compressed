"""Basic chat example - Simple Q&A with knowledge base.

This example demonstrates:
1. Import documents
2. Ask questions
3. Get answers with references
"""

from src.knowledge_chat.application.chat_use_case import ChatUseCase
from src.knowledge_chat.application.import_files_use_case import ImportFilesUseCase
from src.knowledge_chat.domain.entities.message import Message, MessageType
from src.knowledge_chat.dependencies.get_vector_store import get_vector_store
from src.knowledge_chat.dependencies.get_embedding_service import get_embedding_service
from src.knowledge_chat.dependencies.get_llm_service import get_llm_service
from src.knowledge_chat.dependencies.get_chunker import get_chunker
from src.knowledge_chat.dependencies.get_document_loader import get_document_loader


def main():
    """Run basic chat example."""
    
    print("\n" + "="*70)
    print("💬 Basic Chat Example")
    print("="*70 + "\n")
    
    # Initialize services
    vector_store = get_vector_store()
    embedding_service = get_embedding_service()
    llm_service = get_llm_service()
    chunker = get_chunker()
    loader = get_document_loader()
    
    # Create use cases
    import_use_case = ImportFilesUseCase(
        vector_store=vector_store,
        embedding_service=embedding_service,
        chunker=chunker,
        document_loader=loader,
    )
    
    chat_use_case = ChatUseCase(
        vector_store=vector_store,
        embedding_service=embedding_service,
        llm_service=llm_service,
    )
    
    # Example 1: Import a document
    print("📁 Step 1: Import document")
    print("-" * 70)
    
    import_use_case.invoke(["data/files/grade1_math.pdf"])
    print("✅ Imported grade1_math.pdf\n")
    
    # Example 2: Ask a question
    print("💬 Step 2: Ask a question")
    print("-" * 70)
    
    messages = [
        Message(type=MessageType.USER, content="Phép cộng 1+1 bằng bao nhiêu?")
    ]
    
    response = chat_use_case.invoke(messages)
    
    print(f"User: {messages[0].content}")
    print(f"AI: {response.content}\n")
    
    # Example 3: Follow-up question
    print("💬 Step 3: Follow-up question")
    print("-" * 70)
    
    messages.append(response)
    messages.append(Message(type=MessageType.USER, content="Còn 2+2 thì sao?"))
    
    response = chat_use_case.invoke(messages)
    
    print(f"User: {messages[-1].content}")
    print(f"AI: {response.content}\n")
    
    print("="*70)
    print("✅ Example completed!")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
