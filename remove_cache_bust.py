import os

html_dir = 'html'

def process_file(filepath):
    if not os.path.exists(filepath): return
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # remove ?v=3 from .png, .jpg, .svg
    new_content = content.replace('.svg?v=3"', '.svg"').replace('.png?v=3"', '.png"').replace('.jpg?v=3"', '.jpg"')
    new_content = new_content.replace('.svg?v=2"', '.svg"').replace('.png?v=2"', '.png"').replace('.jpg?v=2"', '.jpg"')
    
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Removed cache bust in {filepath}")

for root, _, files in os.walk(html_dir):
    for str_file in files:
        if str_file.endswith('.html'):
            process_file(os.path.join(root, str_file))
process_file('index.html')
print("Image cache busting removed!")
