"""Visualize LangGraph workflow using Mermaid diagram."""

from src.knowledge_chat.application.langgraph_workflow import AdaptiveRAGWorkflow
from src.knowledge_chat.dependencies.get_vector_store import get_vector_store
from src.knowledge_chat.dependencies.get_embedding_service import get_embedding_service
from src.knowledge_chat.dependencies.get_llm_service import get_llm_service


def generate_mermaid_diagram():
    """Generate Mermaid diagram for the workflow."""
    
    # Initialize workflow
    workflow = AdaptiveRAGWorkflow(
        vector_store=get_vector_store(),
        embedding_service=get_embedding_service(),
        llm_service=get_llm_service(),
    )
    
    # Get the compiled graph
    graph = workflow._workflow
    
    try:
        # Try to get Mermaid representation (if supported)
        mermaid = graph.get_graph().draw_mermaid()
        print("✅ Mermaid Diagram:\n")
        print(mermaid)
        
        # Save to file
        with open("langgraph_workflow.mmd", "w") as f:
            f.write(mermaid)
        print("\n💾 Saved to: langgraph_workflow.mmd")
        print("📊 View at: https://mermaid.live/")
        
    except Exception as e:
        print(f"⚠️ Could not generate Mermaid: {e}")
        print("\n📋 Manual Mermaid Diagram:\n")
        
        diagram = """
graph TD
    START([User Question]) --> A[Analyze Query]
    A --> B[Retrieve Documents]
    B --> C[Grade Documents]
    C --> D[Generate Answer]
    D --> E[Check Hallucination]
    E --> F{Is Grounded?}
    F -->|Yes| END([Return Answer])
    F -->|No & iter < max| B
    F -->|No & iter >= max| END
    
    style START fill:#e1f5e1
    style END fill:#ffe1e1
    style A fill:#e3f2fd
    style B fill:#f3e5f5
    style C fill:#fff3e0
    style D fill:#e0f2f1
    style E fill:#fce4ec
    style F fill:#fff9c4
"""
        print(diagram)
        
        with open("langgraph_workflow.mmd", "w") as f:
            f.write(diagram)
        print("\n💾 Saved to: langgraph_workflow.mmd")


if __name__ == "__main__":
    generate_mermaid_diagram()
