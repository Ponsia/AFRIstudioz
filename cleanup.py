import os
import shutil

html_dir = 'html'
assets_img_dir = 'assets/images'
root_dir = '.'

# move files from html/ to assets/images/
for f in os.listdir(html_dir):
    if f.startswith('ei_') and f.endswith('.png'):
        shutil.move(os.path.join(html_dir, f), os.path.join(assets_img_dir, f))
    elif f == 'fave icon.png':
        shutil.move(os.path.join(html_dir, f), os.path.join(assets_img_dir, f))
    elif f.startswith('IMG-') and f.endswith('.jpg'):
        shutil.move(os.path.join(html_dir, f), os.path.join(assets_img_dir, f))

# move files from root to assets/images/
for f in os.listdir(root_dir):
    if f.startswith('IMG-') and f.endswith('.jpg'):
        shutil.move(os.path.join(root_dir, f), os.path.join(assets_img_dir, f))

# update html files
for f in os.listdir(html_dir):
    if f.endswith('.html'):
        path = os.path.join(html_dir, f)
        with open(path, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Replacements
        content = content.replace('src="ei_', 'src="../assets/images/ei_')
        content = content.replace('href="fave icon.png"', 'href="../assets/images/fave icon.png"')
        content = content.replace('src="../assets/images/profile//IMG-20250726-WA0210_1.jpg"', 'src="../assets/images/IMG-20250726-WA0210_1.jpg"')
        
        with open(path, 'w', encoding='utf-8') as file:
            file.write(content)

# update root index.html
with open('index.html', 'r', encoding='utf-8') as file:
    content = file.read()

content = content.replace('href="fave icon.png"', 'href="./assets/images/fave icon.png"')
with open('index.html', 'w', encoding='utf-8') as file:
    file.write(content)

print("Cleanup done!")
