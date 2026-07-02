import os

html_dir = 'html'

def process_file(filepath):
    if not os.path.exists(filepath): return
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    new_content = content.replace('.svg"', '.svg?v=3"').replace('.png"', '.png?v=3"').replace('.jpg"', '.jpg?v=3"')
    
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Busted cache in {filepath}")

for root, _, files in os.walk(html_dir):
    for str_file in files:
        if str_file.endswith('.html'):
            process_file(os.path.join(root, str_file))
process_file('index.html')
print("Image cache busting complete!")
