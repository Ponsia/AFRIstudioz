import os

html_dir = "html"
count = 0

for root, _, files in os.walk(html_dir):
    for f in files:
        if f.endswith('.html'):
            filepath = os.path.join(root, f)
            with open(filepath, 'r', encoding='utf-8') as fh:
                content = fh.read()
            
            # Remove data-bs-dismiss="modal" from the Confirm Payment button
            # We know it looks like:
            # <button type="submit" class="btn btn-primary w-100 fw-bold py-2 mt-2 mb-2" data-bs-dismiss="modal">Confirm Payment</button>
            # Let's replace it
            new_content = content.replace('<button type="submit" class="btn btn-primary w-100 fw-bold py-2 mt-2 mb-2" data-bs-dismiss="modal">', 
                                          '<button type="submit" class="btn btn-primary w-100 fw-bold py-2 mt-2 mb-2">')
            
            # Update the JS to close the modal programmatically
            js_replacement = """    const whatsappLink = `https://wa.me/255718123246?text=${encodeURIComponent(message)}`;
    window.open(whatsappLink, '_blank');
    
    // Close the modal
    const modalElement = document.getElementById('paymentModal');
    if (modalElement) {
        const modalInstance = bootstrap.Modal.getInstance(modalElement);
        if (modalInstance) {
            modalInstance.hide();
        }
    }
}"""
            new_content = new_content.replace("""    const whatsappLink = `https://wa.me/255718123246?text=${encodeURIComponent(message)}`;\n    window.open(whatsappLink, '_blank');\n}""", js_replacement)
            
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as fh:
                    fh.write(new_content)
                count += 1
                print(f"Fixed {filepath}")

print(f"Updated {count} files.")
