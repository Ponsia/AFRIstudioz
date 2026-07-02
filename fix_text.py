import os
import re

html_dir = 'html'

def process_html_file(filepath):
    if not os.path.exists(filepath): return
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Fix the separated Afrostudi word
    new_content = content.replace('Afrostudi', 'Afristudi')
    new_content = new_content.replace('afrostudi', 'afristudi')
    new_content = new_content.replace('AFROSTUDI', 'AFRISTUDI')
    
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated HTML text in {filepath}")

for root, _, files in os.walk(html_dir):
    for str_file in files:
        if str_file.endswith('.html'):
            process_html_file(os.path.join(root, str_file))

process_html_file('index.html')
print("Text update complete!")
