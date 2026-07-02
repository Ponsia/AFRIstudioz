import os
import shutil

src_base = r"d:\CODE WEB JAVA GRAPHICS DESKTOP\desktop\Afrostudioz 2\assets\images"
dst_base = r"d:\CODE WEB JAVA GRAPHICS DESKTOP\desktop\1 - great number one AFROSTUDIOZ -\assets\images"

count = 0
for root, _, files in os.walk(src_base):
    for file in files:
        if file.lower().endswith(('.jpg', '.jpeg')):
            src_path = os.path.join(root, file)
            rel_path = os.path.relpath(src_path, src_base)
            dst_path = os.path.join(dst_base, rel_path)
            
            os.makedirs(os.path.dirname(dst_path), exist_ok=True)
            
            shutil.copy2(src_path, dst_path)
            count += 1
            print(f"Restored {file}")

print(f"Successfully restored {count} JPG files!")
