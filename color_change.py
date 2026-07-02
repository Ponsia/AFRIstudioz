import os

directories = ['assets/css', 'assets/js', 'assets/images/svgs', 'html']
root_dir = '.'

replacements = {
    '#C1FF72': '#fd7e14',
    '#c1ff72': '#fd7e14',
    '193, 255, 114': '253, 126, 20',
    '#4d662e': '#733900',
    '#f3ffe3': '#fff4e6',
    '#e6ffc7': '#ffebcc',
    '#daffaa': '#ffcc99',
    '#e1ffbb': '#ffd3a3',
    '#273317': '#331a00',
    '#749944': '#994d00'
}

def process_file(filepath):
    # Only process text files like CSS, JS, HTML, or SVG
    if filepath.endswith(('.css', '.js', '.html', '.svg')):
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
        except Exception as e:
            pass

for d in directories:
    if os.path.exists(d):
        for root, _, files in os.walk(d):
            for file in files:
                process_file(os.path.join(root, file))

# process index.html at root
process_file('index.html')

print("Color replacement complete!")
