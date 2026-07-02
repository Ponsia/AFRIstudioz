from PIL import Image
import colorsys
import os

def shift_green_png(img_path):
    try:
        img = Image.open(img_path).convert("RGBA")
        data = img.load()
        width, height = img.size
        changed = False
        for y in range(height):
            for x in range(width):
                r, g, b, a = data[x, y]
                if a > 0:
                    h, l, s = colorsys.rgb_to_hls(r/255.0, g/255.0, b/255.0)
                    if 0.15 <= h <= 0.45 and s > 0.15:
                        # Shift hue to orange (e.g., 0.08)
                        new_r, new_g, new_b = colorsys.hls_to_rgb(0.08, l, s)
                        data[x, y] = (int(new_r*255), int(new_g*255), int(new_b*255), a)
                        changed = True
        if changed:
            img.save(img_path)
            print(f"Updated {img_path}")
    except Exception as e:
        pass

img_dir = 'assets/images'
if os.path.exists(img_dir):
    for root, _, files in os.walk(img_dir):
        for file in files:
            if file.endswith('.png') or file.endswith('.jpg') or file.endswith('.jpeg'):
                shift_green_png(os.path.join(root, file))

print("Image processing complete!")
