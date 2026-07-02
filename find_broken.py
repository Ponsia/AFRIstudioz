import os
import re
from urllib.parse import urlparse

html_dir = "html"
broken_images = []

# image file extensions
img_exts = {'.png', '.jpg', '.jpeg', '.gif', '.svg', '.webp', '.mp4'}

for root, _, files in os.walk(html_dir):
    for f in files:
        if f.endswith('.html'):
            filepath = os.path.join(root, f)
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as file:
                content = file.read()
                
                # Find all src="..." and href="..."
                urls = re.findall(r'(?:src|href)=["\']([^"\']+)["\']', content)
                for url in urls:
                    # Remove query parameters like ?v=5
                    parsed_url = urlparse(url)
                    path = parsed_url.path
                    
                    ext = os.path.splitext(path)[1].lower()
                    if ext in img_exts:
                        # Skip external URLs
                        if url.startswith('http://') or url.startswith('https://') or url.startswith('//'):
                            continue
                            
                        # Calculate absolute path based on HTML location
                        # e.g., if pat is ../assets/images/foo.png
                        abs_path = os.path.normpath(os.path.join(root, path))
                        if not os.path.exists(abs_path):
                            broken_images.append({'html': filepath, 'img': url, 'abs_path': abs_path, 'filename': os.path.basename(path)})

print(f"Found {len(broken_images)} broken links.")
for img in broken_images:
    print(f"HTML: {img['html']} | Broken link: {img['img']} | Looking for: {img['filename']}")
