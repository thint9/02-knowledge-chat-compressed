# 🔧 Scripts

Utility scripts for development, testing, and data generation.

## 📁 Available Scripts

### 1. `create_simple_image.py`
**Purpose:** Generate simple test images with math problems

**Usage:**
```bash
uv run python scripts/create_simple_image.py
```

**Output:**
```
✅ Created: data/files/math_a3x9k2.png
   Content: Giải giúp bài tập sau:
            1 + 1 = ?
```

**Features:**
- Random filename generation
- Vietnamese + English text
- Customizable content
- Optimized for OCR

---

### 2. `create_sample_docs.py`
**Purpose:** Generate sample educational documents for testing

**Usage:**
```bash
uv run python scripts/create_sample_docs.py
```

**Output:**
```
✅ Created 3 documents:
   - modern_teaching_methods.docx (37KB)
   - assessment_strategies.docx (37KB)
   - student_engagement.pdf (4KB)
```

**Content:**
- Modern teaching methods
- Assessment strategies
- Student engagement techniques

---

### 3. `create_grade1_math.py`
**Purpose:** Generate grade 1 math PDF in Vietnamese

**Usage:**
```bash
uv run python scripts/create_grade1_math.py
```

**Output:**
```
✅ Created: data/files/grade1_math.pdf
   Topics: Phép cộng, phép trừ, số đếm
```

**Content:**
- Basic addition (1+1, 2+2, etc.)
- Basic subtraction (3-1, 5-2, etc.)
- Counting numbers
- All in Vietnamese

---

### 4. `create_test_image.py`
**Purpose:** Create complex test image with Vietnamese math problems

**Usage:**
```bash
uv run python scripts/create_test_image.py
```

**Output:**
```
✅ Created: data/files/math_test_image.png
   Content: Multiple math problems in Vietnamese
```

---

### 5. `test_ocr.py`
**Purpose:** Test OCR functionality and Tesseract installation

**Usage:**
```bash
uv run python scripts/test_ocr.py
```

**Output:**
```
🔍 Testing OCR Setup

✅ pytesseract: Installed
✅ PIL (Pillow): Installed
❌ Tesseract engine: NOT FOUND

💡 Install Tesseract:
   macOS: brew install tesseract
   Linux: sudo apt-get install tesseract-ocr
   Windows: Download from GitHub
```

**What it checks:**
- pytesseract library
- PIL/Pillow library
- Tesseract OCR engine
- OCR functionality with test image

---

### 6. `visualize_langgraph.py`
**Purpose:** Generate Mermaid diagram of LangGraph workflow

**Usage:**
```bash
uv run python scripts/visualize_langgraph.py
```

**Output:**
```
✅ Mermaid Diagram:
graph TD
    START([User Question]) --> A[Analyze Query]
    ...

💾 Saved to: langgraph_workflow.mmd
📊 View at: https://mermaid.live/
```

**Features:**
- Auto-generate workflow diagram
- Export to Mermaid format
- Visual representation of agent flow

---

## 🎯 Common Workflows

### Setup Test Environment
```bash
# 1. Generate sample documents
uv run python scripts/create_sample_docs.py
uv run python scripts/create_grade1_math.py

# 2. Generate test images
uv run python scripts/create_simple_image.py
uv run python scripts/create_test_image.py

# 3. Test OCR
uv run python scripts/test_ocr.py
```

### Visualize System
```bash
# Generate workflow diagram
uv run python scripts/visualize_langgraph.py

# Open in browser
open langgraph_workflow.mmd
# Then paste content at https://mermaid.live/
```

### Clean and Regenerate Data
```bash
# Remove old files
rm -rf data/files/*.pdf data/files/*.docx data/files/*.png

# Regenerate
uv run python scripts/create_sample_docs.py
uv run python scripts/create_grade1_math.py
uv run python scripts/create_simple_image.py
```

## 📊 Script Comparison

| Script | Output | Size | Language | Use Case |
|--------|--------|------|----------|----------|
| create_simple_image.py | PNG | ~5KB | VI+EN | Quick OCR test |
| create_sample_docs.py | DOCX+PDF | ~80KB | EN | General RAG test |
| create_grade1_math.py | PDF | ~6KB | VI | Math education |
| create_test_image.py | PNG | ~10KB | VI | Complex OCR test |
| test_ocr.py | Console | - | - | OCR diagnostics |
| visualize_langgraph.py | MMD | ~1KB | - | Workflow viz |

## 🔧 Customization

### Modify Image Content

Edit `create_simple_image.py`:
```python
# Change text
draw.text((30, 30), "Your custom text here", ...)

# Change font size
font = ImageFont.truetype("...", size=80)  # Larger font

# Change image size
img = Image.new('RGB', (600, 300), color='white')  # Bigger canvas
```

### Add New Document Types

Create new script:
```python
"""create_my_doc.py - Generate custom documents."""

from docx import Document

doc = Document()
doc.add_heading("My Custom Content", 0)
doc.add_paragraph("Your content here...")
doc.save("data/files/my_custom_doc.docx")
```

### Batch Generate Images

```bash
# Generate 10 test images
for i in {1..10}; do
    uv run python scripts/create_simple_image.py
done
```

## 📖 Dependencies

Scripts use these libraries:
- **PIL/Pillow** - Image generation
- **python-docx** - DOCX creation
- **reportlab** - PDF creation
- **pytesseract** - OCR testing
- **random/string** - Random naming

All installed via `pyproject.toml`.

## 🐛 Troubleshooting

### Script fails with "Module not found"
```bash
# Reinstall dependencies
uv sync
```

### Images not generated
```bash
# Check data directory exists
mkdir -p data/files

# Check Pillow installed
uv run python -c "from PIL import Image; print('OK')"
```

### OCR test fails
```bash
# Install Tesseract
brew install tesseract

# Verify installation
which tesseract
tesseract --version
```

## 💡 Best Practices

1. **Run scripts from project root**: `uv run python scripts/xxx.py`
2. **Check output in data/files**: `ls -lh data/files/`
3. **Clean old files periodically**: Avoid accumulation
4. **Test OCR before demos**: Ensure Tesseract works

## 📚 Related Documentation

- **OCR_SETUP.md** - OCR installation guide
- **LANGGRAPH_README.md** - Workflow documentation
- **examples/README.md** - Usage examples

---

**Need a new script?** Create it following the existing pattern and add documentation here!
