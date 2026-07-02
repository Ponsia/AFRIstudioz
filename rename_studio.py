import os

directories = ['html', '.', 'assets']

replacements = {
    'afrostudioz': 'afristudioz',
    'Afrostudioz': 'Afristudioz',
    'AFROSTUDIOZ': 'AFRISTUDIOZ'
}

def process_file(filepath):
    if not os.path.isfile(filepath): return
    if filepath.endswith(('.html', '.js', '.css')):
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                
            original_content = content
            for old, new in replacements.items():
                content = content.replace(old, new)
                
            if content != original_content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Updated {filepath}")
        except Exception:
            pass

for d in directories:
    if os.path.exists(d):
        for root, _, files in os.walk(d):
            for file in files:
                process_file(os.path.join(root, file))

print("Text replacement completed!")
