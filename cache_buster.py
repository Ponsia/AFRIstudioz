import os

html_dir = 'html'

def process_file(filepath):
    if not os.path.exists(filepath): return
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Apply cache bust to styles.css
    new_content = content.replace('href="../assets/css/styles.css"', 'href="../assets/css/styles.css?v=2"')
    
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated cache buster in {filepath}")

for root, _, files in os.walk(html_dir):
    for str_file in files:
        if str_file.endswith('.html'):
            process_file(os.path.join(root, str_file))
process_file('index.html')

print("Cache busting complete!")
