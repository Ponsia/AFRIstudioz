import os
import re
import colorsys

def hex_to_rgb(hex_str):
    hex_str = hex_str.lstrip('#')
    if len(hex_str) == 3:
        hex_str = ''.join([c*2 for c in hex_str])
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))

def rgb_to_hex(r, g, b):
    return '#{:02x}{:02x}{:02x}'.format(r, g, b)

def shift_green_to_orange(match):
    original_hex = match.group(0)
    try:
        r, g, b = hex_to_rgb(original_hex)
        h, l, s = colorsys.rgb_to_hls(r/255.0, g/255.0, b/255.0)
        
        # Hue angle: Green is roughly between 60/360 (0.16) and 160/360 (0.44)
        # We will shift it to orange, which is roughly 25/360 to 35/360 (approx 0.08)
        if 0.15 <= h <= 0.45:
            # Shift hue to orange (e.g., 0.08)
            new_h = 0.08
            new_r, new_g, new_b = colorsys.hls_to_rgb(new_h, l, s)
            return rgb_to_hex(int(new_r*255), int(new_g*255), int(new_b*255))
    except Exception:
        pass
    return original_hex

def process_file(filepath):
    if not os.path.exists(filepath): return
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # regex for hex colors
    new_content = re.sub(r'#[a-fA-F0-9]{6}\b|#[a-fA-F0-9]{3}\b', shift_green_to_orange, content)
    
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated colors in {filepath}")

# Process CSS files
css_dir = 'assets/css'
if os.path.exists(css_dir):
    for root, _, files in os.walk(css_dir):
        for file in files:
            if file.endswith('.css'):
                process_file(os.path.join(root, file))

# Process SVG files
svg_dir = 'assets/images/svgs'
if os.path.exists(svg_dir):
    for root, _, files in os.walk(svg_dir):
        for file in files:
            if file.endswith('.svg'):
                process_file(os.path.join(root, file))

# Process HTML files
html_dir = 'html'
if os.path.exists(html_dir):
    for root, _, files in os.walk(html_dir):
        for file in files:
            if file.endswith('.html'):
                process_file(os.path.join(root, file))

process_file('index.html')

print("Hue shifting complete!")
