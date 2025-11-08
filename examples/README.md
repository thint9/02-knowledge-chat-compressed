# 📚 Examples

This directory contains ready-to-run examples demonstrating various features of the Knowledge Chat system.

## 🎯 Available Examples

### 1. Basic Chat (`01_basic_chat.py`)
**What it demonstrates:**
- Import documents into knowledge base
- Ask questions and get answers
- Conversation with context
- Reference tracking

**Run:**
```bash
uv run python examples/01_basic_chat.py
```

**Output:**
```
📁 Step 1: Import document
✅ Imported grade1_math.pdf

💬 Step 2: Ask a question
User: Phép cộng 1+1 bằng bao nhiêu?
AI: Phép cộng 1+1 bằng 2...

References:
[1] grade1_math.pdf
```

---

### 2. Image OCR (`02_image_ocr.py`)
**What it demonstrates:**
- Upload images with text
- OCR text extraction
- Combine image content with knowledge base
- Multi-language support (Vietnamese + English)

**Prerequisites:**
```bash
# Generate test images first
uv run python scripts/create_simple_image.py

# Optional: Install Tesseract for better OCR
brew install tesseract
```

**Run:**
```bash
uv run python examples/02_image_ocr.py
```

**Output:**
```
📸 Example 1: Math problem image
User: Giải bài toán trong ảnh
Image: data/files/simple_1plus1.png

📷 Kết quả OCR:
Text từ ảnh: Giải giúp bài tập sau:
1 + 1 = ?

---

AI Response: Đây là phép cộng cơ bản...
```

---

### 3. LangGraph Workflow (`03_langgraph_workflow.py`)
**What it demonstrates:**
- Multi-step agentic RAG workflow
- Query analysis
- Adaptive document retrieval
- LLM-based document grading
- Hallucination checking
- Self-correction loop (max 3 iterations)

**Run:**
```bash
uv run python examples/03_langgraph_workflow.py
```

**Output:**
```
🚀 Starting Adaptive RAG Workflow
Question: Phép cộng 1+1 bằng bao nhiêu?

📊 Query Analysis: ...
🔍 Retrieved 5 documents
⭐ Graded: 2/5 documents relevant
💬 Generated answer: ...
✅ Answer is grounded in context

✅ Workflow Complete
Iterations: 0
Documents used: 2
```

## 🎨 Example Structure

Each example follows this pattern:

```python
# 1. Import dependencies
from src.knowledge_chat.application.chat_use_case import ChatUseCase
...

# 2. Initialize services
chat_use_case = ChatUseCase(...)

# 3. Demonstrate feature
result = chat_use_case.invoke(messages)

# 4. Display results
print(result.content)
```

## 🔧 Customization

### Modify examples for your use case:

```python
# Example: Change the question
messages = [
    Message(type=MessageType.USER, content="Your custom question here")
]

# Example: Use different document
import_use_case.invoke(["path/to/your/document.pdf"])

# Example: Adjust LangGraph iterations
workflow = AdaptiveRAGWorkflow(
    ...,
    max_iterations=5  # Increase regeneration attempts
)
```

## 📊 Comparison Table

| Example | Complexity | OCR | LangGraph | Best For |
|---------|-----------|-----|-----------|----------|
| 01_basic_chat.py | ⭐ | ❌ | ❌ | Learning basics |
| 02_image_ocr.py | ⭐⭐ | ✅ | ❌ | Image processing |
| 03_langgraph_workflow.py | ⭐⭐⭐ | ❌ | ✅ | Advanced RAG |

## 🚀 Quick Start All Examples

```bash
# Run all examples in sequence
for example in examples/*.py; do
    echo "Running $example..."
    uv run python "$example"
    echo "---"
done
```

## 💡 Tips

1. **First time?** Start with `01_basic_chat.py`
2. **Want OCR?** Run `scripts/create_simple_image.py` first
3. **Production use?** Study `03_langgraph_workflow.py` for advanced patterns
4. **Custom data?** Modify file paths in examples

## 📖 Related Documentation

- **LANGGRAPH_README.md** - Detailed LangGraph workflow documentation
- **OCR_SETUP.md** - OCR setup and troubleshooting
- **STRUCTURE.md** - Project structure guide

## 🤝 Contributing

Want to add a new example?

1. Create `0X_your_example.py`
2. Follow the existing pattern
3. Add documentation above
4. Test it works: `uv run python examples/0X_your_example.py`
5. Submit a PR!

---

**Questions?** Check the main README or open an issue.
