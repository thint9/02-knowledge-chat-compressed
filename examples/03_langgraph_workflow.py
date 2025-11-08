"""Demo script for LangGraph Adaptive RAG Workflow.

This demonstrates the multi-step agentic workflow with:
- Query analysis
- Adaptive retrieval
- Document grading
- Answer generation
- Hallucination checking
- Self-correction loop
"""

from src.knowledge_chat.application.langgraph_workflow import AdaptiveRAGWorkflow
from src.knowledge_chat.dependencies.get_vector_store import get_vector_store
from src.knowledge_chat.dependencies.get_embedding_service import get_embedding_service
from src.knowledge_chat.dependencies.get_llm_service import get_llm_service


def main():
    """Run demo of LangGraph workflow."""
    
    print("\n" + "="*70)
    print("🤖 LangGraph Adaptive RAG Workflow Demo")
    print("="*70 + "\n")
    
    # Initialize services
    print("📦 Initializing services...")
    vector_store = get_vector_store()
    embedding_service = get_embedding_service()
    llm_service = get_llm_service()
    
    # Create workflow
    workflow = AdaptiveRAGWorkflow(
        vector_store=vector_store,
        embedding_service=embedding_service,
        llm_service=llm_service,
        max_iterations=2,  # Allow 2 regeneration attempts
    )
    
    # Test questions
    questions = [
        "Phép cộng 1+1 bằng bao nhiêu?",
        "What are modern teaching methods?",
        "Giải thích về assessment strategies trong giáo dục",
    ]
    
    for i, question in enumerate(questions, 1):
        print(f"\n{'#'*70}")
        print(f"Question {i}/{len(questions)}")
        print(f"{'#'*70}\n")
        
        # Run workflow
        result = workflow.invoke(question)
        
        # Display results
        print(f"\n📝 FINAL ANSWER:\n")
        print(result["generation"])
        print(f"\n📊 Metadata:")
        print(f"  - Documents used: {len(result['documents'])}")
        print(f"  - Iterations: {result.get('iteration', 0)}")
        print(f"  - Regenerated: {'Yes' if result.get('iteration', 0) > 0 else 'No'}")
        
        if result.get('documents'):
            print(f"\n📚 Sources:")
            for j, doc in enumerate(result['documents'][:3], 1):
                source = doc.get('metadata', {}).get('source', 'Unknown')
                print(f"  [{j}] {source}")
        
        print()
        input("Press Enter to continue to next question...")


if __name__ == "__main__":
    main()
