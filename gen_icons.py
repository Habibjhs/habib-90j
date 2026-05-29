from PIL import Image, ImageDraw, ImageFont
import os

def make_icon(size, path):
    img = Image.new('RGB', (size, size), color='#1D9E75')
    draw = ImageDraw.Draw(img)
    # Draw a simple "H" letter centered
    font_size = int(size * 0.55)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
    except:
        font = ImageFont.load_default()
    
    text = "H"
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    x = (size - w) / 2 - bbox[0]
    y = (size - h) / 2 - bbox[1]
    draw.text((x, y), text, fill='white', font=font)
    img.save(path)
    print(f"Created {path}")

os.makedirs('/home/claude/habib-pwa', exist_ok=True)
make_icon(192, '/home/claude/habib-pwa/icon-192.png')
make_icon(512, '/home/claude/habib-pwa/icon-512.png')
print("Icons generated.")
