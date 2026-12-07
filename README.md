# Shopping Bill Generator

A console-based, menu-driven Python application built for **CS 393 (Python Lab) — Project 7**. It simulates a retail point-of-sale checkout system using only the Python standard library, complete with an interactive product catalogue, cart management, input validation, threshold discounts, GST calculation, and formatted itemized receipt generation.

## Features

- **Predefined Product Catalogue:** 12 sample grocery and daily essential products with Product ID, Name, and Unit Price in ₹.
- **Aligned ASCII Tables:** Clean, tabular display for both the product catalogue and the current shopping cart.
- **Interactive Menu Loop:** Menu-driven workflow to view products, add/update cart items, inspect the cart, generate a bill, or exit.
- **Smart Cart Updates:** Selecting an already-added product updates its quantity in place instead of creating duplicate rows.
- **Strict Input Validation:** Gracefully handles non-numeric entries, invalid menu choices, nonexistent product IDs, zero or negative quantities, and empty-cart checkout attempts.
- **Automated Billing & Receipt:** Calculates item-wise totals, subtotal, conditional discount, GST, and final payable amount, then prints a formatted receipt.

## Discount & Tax Rules

- **Threshold Discount:**
  - **10% discount** is automatically applied when the cart subtotal is **₹1,000.00 or more**.
  - **0% discount (₹0.00)** is applied when the subtotal is below ₹1,000.00.
- **Goods & Services Tax (GST):**
  - **5% GST** is calculated on the discounted amount (`subtotal - discount`).
- **Final Payable Amount:**
  - `final_total = (subtotal - discount) + tax`

## How to Run

Ensure Python 3.10 or higher is installed, then run:

```bash
python shopping_bill.py
```

## Sample Terminal Output

Below is a real run from Test 2 (order of ₹1,000 or more, demonstrating product display, cart quantity update, 10% discount, and 5% GST):

```text
Welcome to Campus Mart Shopping Bill Generator!

--- SHOPPING BILL GENERATOR MENU ---
1. View Available Products
2. Add Item to Cart
3. View Current Cart
4. Generate Bill & Checkout
5. Exit
Enter your choice (1-5): 1

+------+----------------------------------+--------------+
|  ID  | Product Name                     |  Price (₹)   |
+------+----------------------------------+--------------+
| 101  | Basmati Rice (5 kg)              |      ₹450.00 |
| 102  | Sunflower Oil (1 L)              |      ₹165.00 |
| 103  | Whole Wheat Flour (5 kg)         |      ₹240.00 |
| 104  | Toor Dal (1 kg)                  |      ₹155.00 |
| 105  | Assam Tea Leaves (500 g)         |      ₹220.00 |
| 106  | Filter Coffee Powder (250 g)     |      ₹180.00 |
| 107  | Brown Sugar (1 kg)               |       ₹95.00 |
| 108  | Almonds (250 g)                  |      ₹280.00 |
| 109  | Olive Oil (500 ml)               |      ₹520.00 |
| 110  | Organic Honey (500 g)            |      ₹310.00 |
| 111  | Dark Chocolate Bar (150 g)       |      ₹140.00 |
| 112  | Rolled Oats (1 kg)               |      ₹195.00 |
+------+----------------------------------+--------------+

--- SHOPPING BILL GENERATOR MENU ---
1. View Available Products
2. Add Item to Cart
3. View Current Cart
4. Generate Bill & Checkout
5. Exit
Enter your choice (1-5): 2
...
Enter Product ID to add: 109
Enter quantity: 2
Added 2 x 'Olive Oil (500 ml)' to the cart.

Enter Product ID to add: 101
Enter quantity: 1
Added 1 x 'Basmati Rice (5 kg)' to the cart.

Enter Product ID to add: 101
Enter quantity: 1
Updated 'Basmati Rice (5 kg)' quantity to 2.

--- SHOPPING BILL GENERATOR MENU ---
1. View Available Products
2. Add Item to Cart
3. View Current Cart
4. Generate Bill & Checkout
5. Exit
Enter your choice (1-5): 3

+------+----------------------------------+-----+--------------+--------------+
|  ID  | Product Name                     | Qty |  Unit Price  |  Item Total  |
+------+----------------------------------+-----+--------------+--------------+
| 109  | Olive Oil (500 ml)               |   2 |      ₹520.00 |    ₹1,040.00 |
| 101  | Basmati Rice (5 kg)              |   2 |      ₹450.00 |      ₹900.00 |
+------+----------------------------------+-----+--------------+--------------+
                                              Current Subtotal:     ₹1,940.00

--- SHOPPING BILL GENERATOR MENU ---
1. View Available Products
2. Add Item to Cart
3. View Current Cart
4. Generate Bill & Checkout
5. Exit
Enter your choice (1-5): 4

============================================================================
                           CAMPUS MART SUPERSTORE                           
                     Fresh Groceries & Daily Essentials                     
============================================================================
Item                                 Qty       Unit Price              Total
----------------------------------------------------------------------------
Olive Oil (500 ml)                     2          ₹520.00          ₹1,040.00
Basmati Rice (5 kg)                    2          ₹450.00            ₹900.00
----------------------------------------------------------------------------
Subtotal                                                           ₹1,940.00
Discount (10% - Applied on ₹1,000+)                                 -₹194.00
GST (5% on discounted amount)                                         ₹87.30
============================================================================
FINAL PAYABLE AMOUNT                                               ₹1,833.30
============================================================================
                      Thank you for shopping with us!                       
============================================================================

--- SHOPPING BILL GENERATOR MENU ---
1. View Available Products
2. Add Item to Cart
3. View Current Cart
4. Generate Bill & Checkout
5. Exit
Enter your choice (1-5): 5

Exiting Shopping Bill Generator. Goodbye!
```

## Project Structure

```text
Python_Project/
├── .gitignore
├── README.md
└── shopping_bill.py
```
