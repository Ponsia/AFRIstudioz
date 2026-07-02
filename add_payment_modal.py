import os
import re

html_dir = 'html'

# The modal HTML and the Javascript
modal_and_js = """
<!-- Payment Modal -->
<div class="modal fade" id="paymentModal" tabindex="-1" aria-labelledby="paymentModalLabel" aria-hidden="true">
  <div class="modal-dialog modal-dialog-centered">
    <div class="modal-content">
      <div class="modal-header border-0 pb-0">
        <h5 class="modal-title fw-bold" id="paymentModalLabel">Pay with <span id="paymentMethodName" class="text-primary"></span></h5>
        <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
      </div>
      <div class="modal-body">
        <div class="card bg-light-gray border-0 mb-4">
          <div class="card-body">
            <h6 class="fw-bold mb-1">Plan: <span id="paymentPlanName" class="fw-normal"></span></h6>
            <h6 class="fw-bold mb-0">Total: <span id="paymentPrice" class="fw-normal text-success"></span></h6>
          </div>
        </div>
        <form id="paymentForm">
          <div class="mb-3">
            <label for="phoneNumber" class="form-label fw-bold">Phone Number</label>
            <div class="input-group">
              <span class="input-group-text bg-white fw-bold">+255</span>
              <input type="tel" class="form-control" id="phoneNumber" placeholder="718 123 246" required pattern="^[0-9]{9}$" title="Enter exactly 9 digits after the country code. Example: 718123246">
            </div>
            <div class="form-text">Enter your 9-digit mobile number avoiding the leading zero.</div>
          </div>
          <button type="button" class="btn btn-primary w-100 fw-bold py-2 mt-2" onclick="alert('Transaction initiated successfully!')" data-bs-dismiss="modal">Confirm Payment</button>
        </form>
      </div>
    </div>
  </div>
</div>

<script>
function openPaymentModal(element, provider) {
    const card = element.closest('.card');
    let planName = 'Subscription';
    let price = '';
    if(card) {
        const h5 = card.querySelector('h5');
        if(h5) planName = h5.innerText;
        const h3List = card.querySelectorAll('h3');
        // The last h3 is the actual price in the pricing cards
        if(h3List.length > 0) price = h3List[h3List.length - 1].innerText;
    }
    document.getElementById('paymentMethodName').innerText = provider;
    document.getElementById('paymentPlanName').innerText = planName;
    document.getElementById('paymentPrice').innerText = price;
}
</script>
"""

def process_file(filepath):
    if not os.path.exists(filepath): return
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update the drop down items to trigger the modal and pass `this` and the provider name
    content = content.replace('<li><a class="dropdown-item fw-bold fs-6 py-2" href="javascript:void(0)">M-PESA</a></li>',
                              '<li><a class="dropdown-item fw-bold fs-6 py-2" href="javascript:void(0)" data-bs-toggle="modal" data-bs-target="#paymentModal" onclick="openPaymentModal(this, \'M-PESA\')">M-PESA</a></li>')
    content = content.replace('<li><a class="dropdown-item fw-bold fs-6 py-2" href="javascript:void(0)">Mixed By Yas</a></li>',
                              '<li><a class="dropdown-item fw-bold fs-6 py-2" href="javascript:void(0)" data-bs-toggle="modal" data-bs-target="#paymentModal" onclick="openPaymentModal(this, \'Mixed By Yas\')">Mixed By Yas</a></li>')
    content = content.replace('<li><a class="dropdown-item fw-bold fs-6 py-2" href="javascript:void(0)">HALO-PESA</a></li>',
                              '<li><a class="dropdown-item fw-bold fs-6 py-2" href="javascript:void(0)" data-bs-toggle="modal" data-bs-target="#paymentModal" onclick="openPaymentModal(this, \'HALO-PESA\')">HALO-PESA</a></li>')
    content = content.replace('<li><a class="dropdown-item fw-bold fs-6 py-2" href="javascript:void(0)">Airtel Money</a></li>',
                              '<li><a class="dropdown-item fw-bold fs-6 py-2" href="javascript:void(0)" data-bs-toggle="modal" data-bs-target="#paymentModal" onclick="openPaymentModal(this, \'Airtel Money\')">Airtel Money</a></li>')

    # 2. Inject the modal + JS right before </body>
    if 'id="paymentModal"' not in content and '</body>' in content:
        content = content.replace('</body>', f"{modal_and_js}\n</body>")
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated {filepath}")

for root, _, files in os.walk(html_dir):
    for str_file in files:
        if str_file.endswith('.html'):
            process_file(os.path.join(root, str_file))

# also process index.html at root
process_file('index.html')

print("Payment modal script complete!")
