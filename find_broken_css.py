import os
import re
from urllib.parse import urlparse

css_dir = "assets/css"
broken_images = []

for root, _, files in os.walk(css_dir):
    for f in files:
        if f.endswith('.css'):
            filepath = os.path.join(root, f)
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as file:
                content = file.read()
                
                # Find all url(...)
                urls = re.findall(r'url\([\'"]?([^\'"\)]+)[\'"]?\)', content)
                for url in urls:
                    # Remove query parameters
                    parsed_url = urlparse(url)
                    path = parsed_url.path
                    
                    if not path.startswith('data:') and not path.startswith('http'):
                        # Calculate absolute path based on CSS location
                        abs_path = os.path.normpath(os.path.join(root, path))
                        if not os.path.exists(abs_path):
                            broken_images.append({'css': filepath, 'url': url, 'abs_path': abs_path, 'filename': os.path.basename(path)})

print(f"Found {len(broken_images)} broken links in CSS.")
for img in broken_images:
    print(f"CSS: {img['css']} | Broken link: {img['url']} | Looking for: {img['filename']}")
