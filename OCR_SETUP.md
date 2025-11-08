# 📷 Hướng dẫn sử dụng tính năng hình ảnh (Image OCR)

## ✨ Tính năng

Ứng dụng hỗ trợ upload hình ảnh và tự động nhận dạng chữ (OCR) để tìm kiếm trong knowledge base.

**Ví dụ:** Upload ảnh bài toán "1+1=?" → AI đọc text từ ảnh → tìm kiếm trong tài liệu toán học đã import.

## 🔧 Cài đặt Tesseract OCR (bắt buộc)

### macOS

```bash
# Với Homebrew (Apple Silicon)
/opt/homebrew/bin/brew install tesseract

# Với Homebrew (Intel Mac)
/usr/local/bin/brew install tesseract

# Cài Homebrew nếu chưa có
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### Windows

1. Tải từ: https://github.com/UB-Mannheim/tesseract/wiki
2. Cài đặt và thêm vào PATH

### Linux (Ubuntu/Debian)

```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
```

## ✅ Kiểm tra cài đặt

```bash
# Check Tesseract đã cài chưa
which tesseract

# Kiểm tra version
tesseract --version

# Test OCR với ảnh mẫu
python test_ocr.py
```

## 📖 Cách sử dụng

1. **Import tài liệu liên quan** vào knowledge base trước (ví dụ: tài liệu toán học)
2. **Upload hình ảnh** chứa text (toán, chữ viết, in ấn)
3. **Gửi câu hỏi** hoặc để trống - AI sẽ tự động:
   - Đọc text từ ảnh (OCR)
   - Tìm kiếm trong knowledge base
   - Trả lời dựa trên tài liệu đã import

## ⚠️ Lưu ý

- **Tesseract chưa cài:** App vẫn hoạt động nhưng OCR không chạy. AI sẽ cố gắng tìm kiếm dựa trên từ khoá chung.
- **Ảnh rõ nét:** Text trong ảnh càng rõ, OCR càng chính xác
- **Ngôn ngữ:** Mặc định tiếng Anh. Để hỗ trợ tiếng Việt:
  ```bash
  # macOS
  brew install tesseract-lang
  
  # Linux
  sudo apt-get install tesseract-ocr-vie
  ```

## 🚀 Nâng cao: GPT-4 Vision (thay OCR)

Nếu không muốn cài Tesseract, có thể dùng OpenAI GPT-4 Vision API:

```python
# Trong chat_use_case.py, thay _extract_image_content():
import base64
import openai

def _extract_image_content_vision(self, image_path: str) -> str:
    with open(image_path, "rb") as f:
        image_data = base64.b64encode(f.read()).decode()
    
    response = openai.ChatCompletion.create(
        model="gpt-4-vision-preview",
        messages=[{
            "role": "user",
            "content": [
                {"type": "text", "text": "Đọc và mô tả nội dung trong ảnh này:"},
                {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{image_data}"}}
            ]
        }]
    )
    return response.choices[0].message.content
```

**Ưu điểm:** Không cần cài Tesseract, hiểu ngữ cảnh tốt hơn  
**Nhược điểm:** Tốn API credits, cần internet

## 📊 Test files

Ứng dụng đã tạo sẵn các file test:

- `data/files/simple_1plus1.png` - Ảnh "1 + 1 = ?" đơn giản
- `data/files/math_test_image.png` - Ảnh bài toán tiếng Việt
- `create_test_image.py` - Script tạo ảnh test mới
- `test_ocr.py` - Script kiểm tra OCR hoạt động

## 🐛 Troubleshooting

### Lỗi: "tesseract is not installed or it's not in your PATH"

→ Tesseract chưa cài hoặc không trong PATH. Cài theo hướng dẫn trên.

### OCR trả về text sai hoặc trống

- Kiểm tra ảnh có rõ nét không
- Thử tăng kích thước font trong ảnh
- Cài language pack phù hợp

### AI không tìm thấy thông tin dù OCR chạy

- Đảm bảo đã import tài liệu liên quan
- Thử hỏi câu hỏi cụ thể hơn
- Kiểm tra vector store có data: `ls -lh data/chroma_db/`

---

**Tạo bởi:** Knowledge Chat System  
**Last update:** 2025-01
