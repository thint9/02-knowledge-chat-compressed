"""LangGraph-based multi-step agentic RAG workflow.

This module implements a sophisticated RAG pipeline using LangGraph for:
1. Query analysis and planning
2. Adaptive retrieval
3. Document grading
4. Answer generation with hallucination checking
5. Self-correction loop
"""

from typing import TypedDict, List, Literal, Any
from langgraph.graph import StateGraph, END


# Define state schema for the workflow
class GraphState(TypedDict):
    """State passed between nodes in the graph."""
    question: str  # User's original question
    generation: str  # Generated answer
    documents: List[dict]  # Retrieved documents
    relevance_scores: List[float]  # Document relevance scores
    should_regenerate: bool  # Whether to regenerate answer
    iteration: int  # Current iteration count


class AdaptiveRAGWorkflow:
    """LangGraph-based adaptive RAG workflow with multi-step reasoning."""
    
    def __init__(
        self,
        vector_store: Any,  # VectorStoreInterface
        embedding_service: Any,  # EmbeddingServiceInterface
        llm_service: Any,  # LLMServiceInterface
        max_iterations: int = 3,
    ):
        """Initialize the workflow.
        
        Args:
            vector_store: Vector store for document retrieval
            embedding_service: Service for embedding generation
            llm_service: LLM service for generation
            max_iterations: Maximum regeneration attempts
        """
        self._vector_store = vector_store
        self._embedding_service = embedding_service
        self._llm_service = llm_service
        self._max_iterations = max_iterations
        self._workflow = self._build_workflow()
    
    def _build_workflow(self) -> Any:  # Returns compiled graph
        """Build the LangGraph workflow."""
        workflow = StateGraph(GraphState)
        
        # Add nodes
        workflow.add_node("analyze_query", self._analyze_query)
        workflow.add_node("retrieve_documents", self._retrieve_documents)
        workflow.add_node("grade_documents", self._grade_documents)
        workflow.add_node("generate_answer", self._generate_answer)
        workflow.add_node("check_hallucination", self._check_hallucination)
        
        # Define edges
        workflow.set_entry_point("analyze_query")
        workflow.add_edge("analyze_query", "retrieve_documents")
        workflow.add_edge("retrieve_documents", "grade_documents")
        workflow.add_edge("grade_documents", "generate_answer")
        workflow.add_edge("generate_answer", "check_hallucination")
        
        # Conditional edge: regenerate or end
        workflow.add_conditional_edges(
            "check_hallucination",
            self._should_regenerate,
            {
                "regenerate": "retrieve_documents",
                "end": END,
            }
        )
        
        return workflow.compile()
    
    # ============================================================
    # NODE FUNCTIONS
    # ============================================================
    
    def _analyze_query(self, state: GraphState) -> GraphState:
        """Analyze user query to plan retrieval strategy.
        
        This agent determines:
        - Query intent (factual, opinion, comparison, etc.)
        - Key entities and concepts
        - Optimal retrieval parameters
        """
        question = state["question"]
        
        prompt = f"""Analyze this user question and extract key information:

Question: {question}

Provide:
1. Query type (factual/opinion/comparison/how-to/etc.)
2. Key entities or concepts to search for
3. Suggested number of documents to retrieve (1-5)

Format as: TYPE | ENTITIES | COUNT"""

        analysis = self._llm_service.generate(prompt)
        
        # Parse analysis (simplified - in production use structured output)
        print(f"📊 Query Analysis: {analysis}")
        
        return state
    
    def _retrieve_documents(self, state: GraphState) -> GraphState:
        """Retrieve relevant documents from vector store."""
        question = state["question"]
        
        # Generate embedding
        query_embedding = self._embedding_service.embed_texts([question])[0]
        
        # Retrieve documents
        top_k = 5 if state.get("iteration", 0) == 0 else 3
        retrieved = self._vector_store.query_similar(
            embedding=query_embedding,
            top_k=top_k
        )
        
        # Format documents
        documents = []
        if retrieved.get("documents") and retrieved["documents"][0]:
            for i, doc in enumerate(retrieved["documents"][0]):
                documents.append({
                    "content": doc,
                    "metadata": retrieved["metadatas"][0][i] if retrieved.get("metadatas") else {},
                    "distance": retrieved["distances"][0][i] if retrieved.get("distances") else 0.0,
                })
        
        print(f"🔍 Retrieved {len(documents)} documents")
        
        state["documents"] = documents
        return state
    
    def _grade_documents(self, state: GraphState) -> GraphState:
        """Grade document relevance using LLM.
        
        Each document is scored for relevance to the query.
        Low-scoring documents are filtered out.
        """
        question = state["question"]
        documents = state["documents"]
        
        relevance_scores = []
        filtered_docs = []
        
        for doc in documents:
            prompt = f"""Grade the relevance of this document to the question.

Question: {question}

Document: {doc['content'][:500]}...

Is this document relevant? Answer with ONLY 'yes' or 'no'."""

            grade = self._llm_service.generate(prompt).strip().lower()
            
            if "yes" in grade:
                relevance_scores.append(1.0)
                filtered_docs.append(doc)
            else:
                relevance_scores.append(0.0)
        
        print(f"⭐ Graded: {len(filtered_docs)}/{len(documents)} documents relevant")
        
        state["documents"] = filtered_docs
        state["relevance_scores"] = relevance_scores
        return state
    
    def _generate_answer(self, state: GraphState) -> GraphState:
        """Generate answer based on relevant documents."""
        question = state["question"]
        documents = state["documents"]
        
        if not documents:
            state["generation"] = "I couldn't find relevant information to answer your question."
            return state
        
        # Build context from documents
        context = "\n\n".join([
            f"[Document {i+1}] {doc['content']}"
            for i, doc in enumerate(documents)
        ])
        
        prompt = f"""Answer the question based ONLY on the provided context.
If the context doesn't contain the answer, say so.

Context:
{context}

Question: {question}

Answer:"""

        generation = self._llm_service.generate(prompt)
        
        print(f"💬 Generated answer: {generation[:100]}...")
        
        state["generation"] = generation
        return state
    
    def _check_hallucination(self, state: GraphState) -> GraphState:
        """Check if the answer is grounded in the retrieved documents.
        
        This prevents hallucination by verifying the answer uses
        only information from the context.
        """
        question = state["question"]
        documents = state["documents"]
        generation = state["generation"]
        
        # Build context
        context = "\n\n".join([doc["content"] for doc in documents])
        
        prompt = f"""Check if the answer is fully supported by the context.

Context:
{context}

Question: {question}

Answer: {generation}

Is the answer grounded in the context? Answer ONLY 'yes' or 'no'."""

        check = self._llm_service.generate(prompt).strip().lower()
        
        is_grounded = "yes" in check
        
        if not is_grounded:
            print("⚠️ Hallucination detected! Regenerating...")
            state["should_regenerate"] = True
            state["iteration"] = state.get("iteration", 0) + 1
        else:
            print("✅ Answer is grounded in context")
            state["should_regenerate"] = False
        
        return state
    
    def _should_regenerate(self, state: GraphState) -> Literal["regenerate", "end"]:
        """Decide whether to regenerate answer or finish."""
        if state.get("should_regenerate") and state.get("iteration", 0) < self._max_iterations:
            return "regenerate"
        return "end"
    
    # ============================================================
    # PUBLIC API
    # ============================================================
    
    def invoke(self, question: str) -> dict:
        """Run the workflow on a question.
        
        Args:
            question: User's question
            
        Returns:
            Final state with generated answer and metadata
        """
        initial_state = GraphState(
            question=question,
            generation="",
            documents=[],
            relevance_scores=[],
            should_regenerate=False,
            iteration=0,
        )
        
        print(f"\n{'='*60}")
        print(f"🚀 Starting Adaptive RAG Workflow")
        print(f"Question: {question}")
        print(f"{'='*60}\n")
        
        final_state = self._workflow.invoke(initial_state)
        
        print(f"\n{'='*60}")
        print(f"✅ Workflow Complete")
        print(f"Iterations: {final_state.get('iteration', 0)}")
        print(f"Documents used: {len(final_state.get('documents', []))}")
        print(f"{'='*60}\n")
        
        return final_state
