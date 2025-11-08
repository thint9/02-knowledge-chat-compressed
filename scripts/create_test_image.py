"""Create a simple test image with text for OCR testing."""

from PIL import Image, ImageDraw, ImageFont

def create_math_test_image():
    """Create a test image with Vietnamese math problem."""
    # Create white background
    img = Image.new('RGB', (600, 400), color='white')
    draw = ImageDraw.Draw(img)
    
    # Try to use a larger default font
    try:
        # Try to load a TrueType font
        font_large = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 40)
        font_med = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 30)
    except:
        # Fallback to default
        font_large = ImageFont.load_default()
        font_med = ImageFont.load_default()
    
    # Draw Vietnamese math problem
    y = 50
    texts = [
        ("Bài Toán Lớp 1", 50, font_large),
        ("", 90, font_med),
        ("Câu 1: 5 + 3 = ?", 120, font_med),
        ("", 160, font_med),
        ("Câu 2: 10 - 4 = ?", 190, font_med),
        ("", 230, font_med),
        ("Câu 3: 7 + 2 = ?", 260, font_med),
    ]
    
    for text, y_pos, font in texts:
        draw.text((50, y_pos), text, fill='black', font=font)
    
    # Save
    output_path = "data/files/math_test_image.png"
    img.save(output_path)
    print(f"✅ Created test image: {output_path}")
    print("   Contains: Vietnamese math problems for grade 1")
    
    return output_path

if __name__ == "__main__":
    create_math_test_image()
