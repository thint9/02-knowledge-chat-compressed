"""Create simple 1+1 test image."""

from PIL import Image, ImageDraw, ImageFont
import random
import string

# Create white background
img = Image.new('RGB', (400, 200), color='white')
draw = ImageDraw.Draw(img)

# Try to use larger font
try:
    font_large = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 50)
    font_small = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 30)
except:
    font_large = ImageFont.load_default()
    font_small = ImageFont.load_default()

# Draw Vietnamese instruction on first line
draw.text((30, 30), "Giải giúp bài tập sau:", fill='black', font=font_small)

# Draw "1 + 1 = ?" on second line
draw.text((50, 100), "1 + 1 = ?", fill='black', font=font_large)

# Save with random filename
random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
filename = f"data/files/math_{random_suffix}.png"
img.save(filename)
print(f"✅ Created: {filename}")
print("   Content: Giải giúp bài tập sau:")
print("            1 + 1 = ?")

