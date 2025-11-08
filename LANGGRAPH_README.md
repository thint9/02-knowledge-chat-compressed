# 🤖 LangGraph Adaptive RAG Workflow

## 📋 Overview

LangGraph implementation cho multi-step agentic RAG workflow với self-correction và adaptive retrieval.

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                   USER QUESTION                              │
└──────────────────┬──────────────────────────────────────────┘
                   │
                   ▼
         ┌─────────────────────┐
         │  1. Analyze Query    │ ◄── Plan retrieval strategy
         └──────────┬──────────┘
                    │
                    ▼
         ┌─────────────────────┐
         │ 2. Retrieve Docs     │ ◄── Vector search
         └──────────┬──────────┘
                    │
                    ▼
         ┌─────────────────────┐
         │ 3. Grade Documents   │ ◄── Filter irrelevant docs
         └──────────┬──────────┘
                    │
                    ▼
         ┌─────────────────────┐
         │ 4. Generate Answer   │ ◄── RAG generation
         └──────────┬──────────┘
                    │
                    ▼
         ┌─────────────────────┐
         │ 5. Check Hallucination│ ◄── Verify grounding
         └──────────┬──────────┘
                    │
                    ▼
              ┌─────────┐
              │Grounded?│
              └────┬────┘
                   │
        ┌──────────┴──────────┐
        │                     │
       Yes                    No
        │                     │
        ▼                     ▼
    ┌──────┐          ┌──────────────┐
    │ END  │          │ Regenerate   │──┐
    └──────┘          │ (max 3 times)│  │
                      └──────────────┘  │
                              ▲         │
                              └─────────┘
```

## 🎯 Key Features

### 1. **Query Analysis**
- Phân tích ý định người dùng
- Extract key entities/concepts
- Quyết định số lượng documents cần retrieve

### 2. **Adaptive Retrieval**
- Iteration đầu: retrieve 5 documents
- Iteration tiếp theo: retrieve 3 documents (focused)
- Sử dụng vector similarity search

### 3. **Document Grading**
- LLM đánh giá từng document
- Filter ra chỉ những documents relevant
- Giảm noise trong context

### 4. **Answer Generation**
- Generate dựa ONLY on filtered documents
- Tránh hallucination bằng strict prompting

### 5. **Hallucination Check**
- Verify answer có grounded trong context không
- Nếu không → regenerate (max 3 lần)
- Self-correction loop

## 💻 Usage

### Basic Usage

```python
from src.knowledge_chat.application.langgraph_workflow import AdaptiveRAGWorkflow
from src.knowledge_chat.dependencies.get_vector_store import get_vector_store
from src.knowledge_chat.dependencies.get_embedding_service import get_embedding_service
from src.knowledge_chat.dependencies.get_llm_service import get_llm_service

# Initialize
workflow = AdaptiveRAGWorkflow(
    vector_store=get_vector_store(),
    embedding_service=get_embedding_service(),
    llm_service=get_llm_service(),
    max_iterations=3
)

# Run
result = workflow.invoke("Phép cộng 1+1 bằng bao nhiêu?")

# Get answer
print(result["generation"])
print(f"Used {len(result['documents'])} documents")
print(f"Regenerated {result['iteration']} times")
```

### Run Demo

```bash
# Run interactive demo
uv run python demo_langgraph.py

# Hoặc với Python trực tiếp
python demo_langgraph.py
```

## 🔍 Workflow State

State được truyền giữa các nodes:

```python
{
    "question": str,              # Original question
    "generation": str,            # Generated answer
    "documents": List[dict],      # Retrieved docs with metadata
    "relevance_scores": List[float],  # Document scores
    "should_regenerate": bool,    # Regeneration flag
    "iteration": int              # Current iteration count
}
```

## 📊 Comparison with Basic RAG

| Feature | Basic RAG | LangGraph Adaptive RAG |
|---------|-----------|------------------------|
| Retrieval | One-shot | Adaptive (can retry) |
| Document filtering | Distance threshold | LLM-based grading |
| Hallucination check | None | Built-in verification |
| Self-correction | No | Yes (max 3 iterations) |
| Query understanding | Embedding only | LLM analysis |
| Transparency | Low | High (step-by-step logs) |

## 🎨 Customization

### Add custom nodes

```python
def _custom_node(self, state: GraphState) -> GraphState:
    """Your custom processing."""
    # Process state
    return state

# Add to workflow
workflow.add_node("custom_step", self._custom_node)
workflow.add_edge("retrieve_documents", "custom_step")
workflow.add_edge("custom_step", "grade_documents")
```

### Modify decision logic

```python
def _should_use_web_search(self, state: GraphState) -> Literal["web", "vector"]:
    """Decide retrieval source."""
    if len(state["documents"]) < 2:
        return "web"  # Not enough docs → search web
    return "vector"

workflow.add_conditional_edges(
    "analyze_query",
    self._should_use_web_search,
    {"web": "web_search", "vector": "retrieve_documents"}
)
```

## 🚀 Advanced Patterns

### 1. **Multi-query Retrieval**

Generate multiple query variations:

```python
def _generate_multi_queries(self, state):
    original = state["question"]
    prompt = f"Generate 3 different ways to ask: {original}"
    variations = self._llm_service.generate(prompt).split("\n")
    
    # Retrieve for each variation
    all_docs = []
    for query in variations:
        docs = self._retrieve_for_query(query)
        all_docs.extend(docs)
    
    state["documents"] = all_docs
    return state
```

### 2. **Hierarchical Retrieval**

First retrieve parent docs, then drill down:

```python
def _hierarchical_retrieve(self, state):
    # Step 1: Get high-level sections
    sections = self._retrieve_sections(state["question"])
    
    # Step 2: For each section, get detailed chunks
    detailed_docs = []
    for section in sections:
        chunks = self._retrieve_chunks(section["id"])
        detailed_docs.extend(chunks)
    
    state["documents"] = detailed_docs
    return state
```

### 3. **Ensemble Retrieval**

Combine vector + keyword search:

```python
def _ensemble_retrieve(self, state):
    # Vector search
    vector_docs = self._vector_search(state["question"])
    
    # BM25 keyword search
    keyword_docs = self._bm25_search(state["question"])
    
    # Merge and re-rank
    merged = self._reciprocal_rank_fusion(vector_docs, keyword_docs)
    state["documents"] = merged
    return state
```

## 📈 Performance Tips

1. **Cache embeddings** - Không embed lại cùng 1 query
2. **Batch LLM calls** - Group multiple grading calls
3. **Early stopping** - Stop nếu confidence score cao
4. **Parallel execution** - Run grading nodes in parallel

## 🐛 Troubleshooting

### Workflow never ends
→ Check `_should_regenerate` logic, đảm bảo có max_iterations

### Too many regenerations
→ Giảm `max_iterations` hoặc relax hallucination check

### Documents always filtered out
→ Check grading prompt, có thể quá strict

## 📚 References

- [LangGraph Docs](https://langchain-ai.github.io/langgraph/)
- [Adaptive RAG Paper](https://arxiv.org/abs/2403.14403)
- [Corrective RAG](https://arxiv.org/abs/2401.15884)

---

**Author:** Knowledge Chat Team  
**Version:** 1.0  
**Last Updated:** 2025-01-08
