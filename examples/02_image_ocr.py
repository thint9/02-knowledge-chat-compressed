"""Image OCR example - Chat with images using OCR.

This example demonstrates:
1. Upload image with math problem
2. OCR extracts text from image
3. AI answers based on OCR + knowledge base
"""

from src.knowledge_chat.application.chat_use_case import ChatUseCase
from src.knowledge_chat.domain.entities.message import Message, MessageType
from src.knowledge_chat.dependencies.get_vector_store import get_vector_store
from src.knowledge_chat.dependencies.get_embedding_service import get_embedding_service
from src.knowledge_chat.dependencies.get_llm_service import get_llm_service


def main():
    """Run image OCR example."""
    
    print("\n" + "="*70)
    print("📷 Image OCR Chat Example")
    print("="*70 + "\n")
    
    # Initialize services
    chat_use_case = ChatUseCase(
        vector_store=get_vector_store(),
        embedding_service=get_embedding_service(),
        llm_service=get_llm_service(),
    )
    
    # Example 1: Simple image with OCR
    print("📸 Example 1: Math problem image")
    print("-" * 70)
    
    messages = [
        Message(type=MessageType.USER, content="Giải bài toán trong ảnh")
    ]
    
    # Assuming you have a test image
    image_path = "data/files/simple_1plus1.png"
    
    try:
        response = chat_use_case.invoke(messages, image_path=image_path)
        
        print(f"User: {messages[0].content}")
        print(f"Image: {image_path}")
        print(f"\nAI Response:\n{response.content}\n")
        
    except FileNotFoundError:
        print(f"⚠️ Image not found: {image_path}")
        print("💡 Run: python scripts/create_simple_image.py")
        print("   to generate test images first.\n")
    
    # Example 2: Image without user text
    print("📸 Example 2: Image only (no text)")
    print("-" * 70)
    
    messages2 = [
        Message(type=MessageType.USER, content="[Image attached]")
    ]
    
    try:
        response2 = chat_use_case.invoke(messages2, image_path=image_path)
        
        print(f"User: (sent image only)")
        print(f"Image: {image_path}")
        print(f"\nAI Response:\n{response2.content}\n")
        
    except FileNotFoundError:
        pass
    
    print("="*70)
    print("✅ Example completed!")
    print("\n💡 Tips:")
    print("  - Install Tesseract for better OCR: brew install tesseract")
    print("  - See OCR_SETUP.md for detailed instructions")
    print("  - OCR supports Vietnamese + English")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
