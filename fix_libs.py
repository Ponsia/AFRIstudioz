import os

html_dir = 'html'

replacements = {
    '../assets/libs/jquery/dist/jquery.min.js': 'https://code.jquery.com/jquery-3.7.1.min.js',
    '../assets/libs/bootstrap/dist/js/bootstrap.bundle.min.js': 'https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js',
    '../assets/libs/owl.carousel/dist/owl.carousel.min.js': 'https://cdnjs.cloudflare.com/ajax/libs/OwlCarousel2/2.3.4/owl.carousel.min.js',
    '../assets/libs/aos-master/dist/aos.js': 'https://unpkg.com/aos@next/dist/aos.js',
    '../assets/libs/owl.carousel/dist/assets/owl.carousel.min.css': 'https://cdnjs.cloudflare.com/ajax/libs/OwlCarousel2/2.3.4/assets/owl.carousel.min.css',
    '../assets/libs/aos-master/dist/aos.css': 'https://unpkg.com/aos@next/dist/aos.css'
}

for f in os.listdir(html_dir):
    if f.endswith('.html'):
        path = os.path.join(html_dir, f)
        with open(path, 'r', encoding='utf-8') as file:
            content = file.read()
        
        for old_str, new_str in replacements.items():
            content = content.replace(old_str, new_str)
            
        with open(path, 'w', encoding='utf-8') as file:
            file.write(content)

print("CDN links updated!")
