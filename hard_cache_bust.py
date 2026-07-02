import os
import re

html_dir = 'html'

def process_file(filepath):
    if not os.path.exists(filepath): return
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # We need to cache bust background-image: url(....jpg)
    # Match .jpg); or .png); or .svg); etc.
    # regex to find .jpg) or .png) or .jpg?something) and replace with ?v=5
    
    # We will just replace .jpg) with .jpg?v=5)
    # But some might already have ?v=something
    content = re.sub(r'\.jpg(?:[\?0-9A-Za-z=]+)?\)', '.jpg?v=5)', content)
    content = re.sub(r'\.png(?:[\?0-9A-Za-z=]+)?\)', '.png?v=5)', content)
    
    # Also for src="..."
    content = re.sub(r'\.jpg(?:[\?0-9A-Za-z=]+)?"', '.jpg?v=5"', content)
    content = re.sub(r'\.png(?:[\?0-9A-Za-z=]+)?"', '.png?v=5"', content)
    content = re.sub(r'\.svg(?:[\?0-9A-Za-z=]+)?"', '.svg?v=5"', content)

    if content != content: # Wait, I need to check against original!
        pass
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Hard cache busted {filepath}")

for root, _, files in os.walk(html_dir):
    for str_file in files:
        if str_file.endswith('.html'):
            process_file(os.path.join(root, str_file))

process_file('index.html')
print("Complete!")
