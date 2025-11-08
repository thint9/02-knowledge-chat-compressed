"""Test script to debug OCR functionality."""

import sys
from pathlib import Path

def test_ocr_basic():
    """Test if pytesseract and Pillow are working."""
    print("=" * 60)
    print("Testing OCR Setup")
    print("=" * 60)
    
    # Test 1: Check if libraries can be imported
    print("\n1. Checking library imports...")
    try:
        from PIL import Image
        print("   ✅ PIL (Pillow) imported successfully")
    except ImportError as e:
        print(f"   ❌ Failed to import PIL: {e}")
        return
    
    try:
        import pytesseract
        print("   ✅ pytesseract imported successfully")
    except ImportError as e:
        print(f"   ❌ Failed to import pytesseract: {e}")
        return
    
    # Test 2: Check Tesseract installation
    print("\n2. Checking Tesseract OCR installation...")
    try:
        version = pytesseract.get_tesseract_version()
        print(f"   ✅ Tesseract version: {version}")
    except Exception as e:
        print(f"   ❌ Tesseract not found or not properly installed")
        print(f"      Error: {e}")
        print("\n   📝 Installation instructions:")
        print("      macOS:   brew install tesseract")
        print("      Ubuntu:  sudo apt-get install tesseract-ocr")
        print("      Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki")
        return
    
    # Test 3: Test with sample images if provided
    print("\n3. Looking for test images...")
    
    # Check for any image files in data/files
    data_dir = Path("data/files")
    image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff']
    
    if data_dir.exists():
        image_files = []
        for ext in image_extensions:
            image_files.extend(data_dir.glob(f"*{ext}"))
            image_files.extend(data_dir.glob(f"*{ext.upper()}"))
        
        if image_files:
            print(f"   Found {len(image_files)} image(s)")
            
            for img_path in image_files[:3]:  # Test first 3 images
                print(f"\n   Testing: {img_path.name}")
                try:
                    img = Image.open(img_path)
                    print(f"      Image size: {img.size}")
                    print(f"      Image mode: {img.mode}")
                    
                    text = pytesseract.image_to_string(img)
                    
                    if text.strip():
                        print(f"      ✅ OCR extracted text ({len(text)} chars):")
                        print("      " + "-" * 50)
                        # Print first 200 chars
                        preview = text.strip()[:200]
                        print(f"      {preview}")
                        if len(text.strip()) > 200:
                            print(f"      ... (and {len(text.strip()) - 200} more characters)")
                        print("      " + "-" * 50)
                    else:
                        print("      ⚠️  No text extracted (image may not contain text)")
                        
                except Exception as e:
                    print(f"      ❌ Error processing image: {e}")
        else:
            print("   ℹ️  No image files found in data/files/")
            print("      You can add .jpg, .png, or other image files to test")
    else:
        print("   ℹ️  data/files/ directory not found")
    
    # Test 4: Create a simple test image with text
    print("\n4. Creating test image with text...")
    try:
        from PIL import ImageDraw, ImageFont
        
        # Create a simple white image with black text
        img = Image.new('RGB', (400, 100), color='white')
        draw = ImageDraw.Draw(img)
        
        # Use default font
        text = "Hello OCR! 123 + 456 = 579"
        draw.text((10, 30), text, fill='black')
        
        # Save test image
        test_image_path = Path("data/files/ocr_test.png")
        test_image_path.parent.mkdir(parents=True, exist_ok=True)
        img.save(test_image_path)
        print(f"   ✅ Created test image: {test_image_path}")
        
        # Test OCR on it
        ocr_text = pytesseract.image_to_string(img)
        print(f"   Original text: '{text}'")
        print(f"   OCR result:    '{ocr_text.strip()}'")
        
        if text in ocr_text or ocr_text.strip().replace(' ', '') == text.replace(' ', ''):
            print("   ✅ OCR working correctly!")
        else:
            print("   ⚠️  OCR result differs from original")
            
    except Exception as e:
        print(f"   ❌ Error creating test image: {e}")
    
    print("\n" + "=" * 60)
    print("OCR Test Complete!")
    print("=" * 60)

if __name__ == "__main__":
    test_ocr_basic()
