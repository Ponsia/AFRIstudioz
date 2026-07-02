import os

html_dir = 'html'

original_btn = """<a href="" class="btn w-100 justify-content-center">
                                            <span class="btn-text">Subscribe now</span>
                                            <iconify-icon icon="lucide:arrow-up-right" class="btn-icon bg-white text-dark round-52 rounded-circle hstack justify-content-center fs-7 shadow-sm"></iconify-icon>
                                        </a>"""

new_btn = """<div class="dropdown w-100">
                                            <button class="btn w-100 justify-content-center w-100" type="button" data-bs-toggle="dropdown" aria-expanded="false">
                                                <span class="btn-text">Subscribe now</span>
                                                <iconify-icon icon="lucide:arrow-down" class="btn-icon bg-white text-dark round-52 rounded-circle hstack justify-content-center fs-7 shadow-sm"></iconify-icon>
                                            </button>
                                            <ul class="dropdown-menu w-100 p-3 shadow text-center border-0 border-top border-4 border-primary">
                                                <li><h6 class="dropdown-header fs-7 text-dark fw-bold">Choose Payment Method</h6></li>
                                                <li><hr class="dropdown-divider"></li>
                                                <li><a class="dropdown-item fw-bold fs-6 py-2" href="javascript:void(0)">M-PESA</a></li>
                                                <li><a class="dropdown-item fw-bold fs-6 py-2" href="javascript:void(0)">Mixed By Yas</a></li>
                                                <li><a class="dropdown-item fw-bold fs-6 py-2" href="javascript:void(0)">HALO-PESA</a></li>
                                                <li><a class="dropdown-item fw-bold fs-6 py-2" href="javascript:void(0)">Airtel Money</a></li>
                                            </ul>
                                        </div>"""

def process_file(filepath):
    if not os.path.exists(filepath): return
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Normalize newlines just in case
    content_normalized = content.replace('\r\n', '\n')
    original_btn_normalized = original_btn.replace('\r\n', '\n')
    
    if original_btn_normalized in content_normalized:
        new_content = content_normalized.replace(original_btn_normalized, new_btn)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {filepath}")

if os.path.exists(html_dir):
    for root, _, files in os.walk(html_dir):
        for file in files:
            if file.endswith('.html'):
                process_file(os.path.join(root, file))

process_file('index.html')

print("Payment methods integrated!")
