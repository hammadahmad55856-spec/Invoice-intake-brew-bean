import os

os.makedirs("../invoices", exist_ok=True)

suppliers = [
    "Fresh Dairy Suppliers",
    "City Coffee Traders",
    "Royal Bakery Supplies",
    "Green Valley Foods",
    "Premium Packaging Co."
]

products = [
    ("Coffee Beans", 10, 1200),
    ("Fresh Milk", 20, 250),
    ("Sugar", 15, 180),
    ("Paper Cups", 100, 20),
    ("Chocolate Syrup", 5, 850),
    ("Bakery Flour", 25, 150),
    ("Tea Leaves", 10, 600),
    ("Vanilla Syrup", 8, 700),
    ("Cream", 12, 350),
    ("Chocolate Powder", 6, 900)
]

for i in range(1, 16):

    supplier = suppliers[(i - 1) % 5]
    product, quantity, price = products[(i - 1) % 10]

    subtotal = quantity * price
    tax = subtotal * 0.05
    total = subtotal + tax

    invoice = f"""
========================================
          BREW & BEAN CAFE
             SUPPLIER INVOICE
========================================

Invoice Number: BB-{1000 + i}
Invoice Date: 12-12-2026

SUPPLIER DETAILS
----------------------------------------
Supplier Name: {supplier}
Address: Islamabad, Pakistan
Contact: 0300-1234567

INVOICE DETAILS
----------------------------------------
Product: {product}
Quantity: {quantity}
Unit Price: PKR {price}
Subtotal: PKR {subtotal}

Tax (5%): PKR {tax:.2f}

----------------------------------------
TOTAL AMOUNT: PKR {total:.2f}
----------------------------------------

Payment Status: Pending
Payment Method: Bank Transfer

Invoice Type: SAMPLE / FAKE DATA

Thank you for your business!
========================================
"""

    file = open(
        f"invoices/invoice_{i:02d}.txt",
        "w"
    )

    file.write(invoice)
    file.close()

print("15 Detailed Invoices Created Successfully!")
