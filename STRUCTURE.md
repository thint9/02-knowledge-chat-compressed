# 📁 Project Structure Guide

## 📊 Directory Overview

```
02-knowledge-chat-compressed/
│
├── src/knowledge_chat/          # Main application code
│   ├── application/              # Use cases & workflows
│   ├── config/                   # Settings & prompts
│   ├── dependencies/             # Dependency injection
│   ├── domain/                   # Business logic & interfaces
│   ├── infrastructure/           # External service implementations
│   └── presentation/             # UI layer (Gradio)
│
├── examples/                     # 📚 Usage examples
│   ├── 01_basic_chat.py          # Simple Q&A example
│   ├── 02_image_ocr.py           # Image OCR example
│   └── 03_langgraph_workflow.py  # LangGraph workflow demo
│
├── scripts/                      # 🔧 Utility scripts
│   ├── create_simple_image.py    # Generate test images
│   ├── create_sample_docs.py     # Generate sample documents
│   ├── create_grade1_math.py     # Generate math PDF
│   ├── create_test_image.py      # Create OCR test image
│   ├── test_ocr.py               # Test OCR functionality
│   └── visualize_langgraph.py    # Visualize workflow graph
│
├── tests/                        # ✅ Test suite
│   ├── conftest.py               # Pytest fixtures
│   └── test_chat_use_case.py     # Unit tests
│
├── data/                         # 💾 Data storage
│   ├── chroma_db/                # Vector database
│   └── files/                    # Uploaded documents
│
├── docs/                         # 📖 Documentation
│   ├── LANGGRAPH_README.md       # LangGraph workflow guide
│   ├── OCR_SETUP.md              # OCR setup instructions
│   └── RESTRUCTURE_PLAN.md       # Restructuring plan
│
├── main.py                       # 🚀 Main entry point
├── dev_server.py                 # 🔄 Auto-reload dev server
└── pyproject.toml                # 📦 Dependencies
```

## 🎯 Quick Start

### 1. Run the main application
```bash
uv run python main.py
# or with auto-reload
uv run python dev_server.py
```

### 2. Try examples
```bash
# Basic chat
uv run python examples/01_basic_chat.py

# Image OCR
uv run python examples/02_image_ocr.py

# LangGraph workflow
uv run python examples/03_langgraph_workflow.py
```

### 3. Use utility scripts
```bash
# Generate test images
uv run python scripts/create_simple_image.py

# Test OCR
uv run python scripts/test_ocr.py

# Visualize LangGraph
uv run python scripts/visualize_langgraph.py
```

## 📂 Key Directories Explained

### `src/knowledge_chat/`
Core application following Clean Architecture:

- **domain/** - Business logic, entities, interfaces (framework-independent)
- **application/** - Use cases, workflows (orchestration layer)
- **infrastructure/** - External services (LLM, vector DB, OCR, loaders)
- **presentation/** - UI layer (Gradio interface)
- **config/** - Settings, prompts, configuration
- **dependencies/** - Dependency injection setup

### `examples/`
Ready-to-run examples demonstrating features:

- `01_basic_chat.py` - Simple Q&A
- `02_image_ocr.py` - Image upload + OCR
- `03_langgraph_workflow.py` - Advanced agentic workflow

### `scripts/`
Utility scripts for development:

- Image generation scripts
- OCR testing
- Data generation
- Workflow visualization

### `tests/`
Test suite (pytest-based):

- `conftest.py` - Shared fixtures
- `test_*.py` - Unit tests
- (More tests to be added)

## 🏛️ Architecture Layers

```
┌─────────────────────────────────────┐
│      Presentation Layer             │
│   (Gradio UI, FastAPI - future)     │
└────────────┬────────────────────────┘
             │
┌────────────▼────────────────────────┐
│      Application Layer              │
│   (Use Cases, Workflows)            │
└────────────┬────────────────────────┘
             │
┌────────────▼────────────────────────┐
│      Domain Layer                   │
│   (Entities, Interfaces)            │
└────────────┬────────────────────────┘
             │
┌────────────▼────────────────────────┐
│      Infrastructure Layer           │
│   (LLM, Vector DB, OCR, Loaders)    │
└─────────────────────────────────────┘
```

## 🔧 Common Tasks

### Adding a new document loader
1. Create interface in `domain/interfaces/`
2. Implement in `infrastructure/document_loader/`
3. Register in `dependencies/`

### Adding a new LLM provider
1. Implement `LLMServiceInterface` in `infrastructure/llm_service/`
2. Add factory function in `dependencies/get_llm_service.py`
3. Configure in `config/settings.py`

### Adding a new UI
1. Create directory in `presentation/` (e.g., `streamlit/`)
2. Implement UI using existing use cases
3. Add entry point in root directory

## 📚 Documentation

- **LANGGRAPH_README.md** - LangGraph workflow documentation
- **OCR_SETUP.md** - OCR setup and troubleshooting
- **RESTRUCTURE_PLAN.md** - Future restructuring roadmap
- **README.md** (main) - Project overview

## 🚀 Next Steps

1. Review `RESTRUCTURE_PLAN.md` for future improvements
2. Check `examples/` to learn usage patterns
3. Read architecture docs for design principles
4. Contribute by adding tests in `tests/`

## 📖 Related Files

- `pyproject.toml` - Dependencies and project metadata
- `.env` - Environment variables (API keys)
- `Dockerfile` - Docker configuration
- `.gitignore` - Git ignore patterns

---

**Last Updated:** 2025-01-08  
**Maintainer:** Knowledge Chat Team
