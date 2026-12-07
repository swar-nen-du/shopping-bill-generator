"""Shopping Bill Generator (CS 393 - Project 7)."""

import sys
from typing import TypedDict


class Product(TypedDict):
    id: int
    name: str
    price: float


class CartItem(TypedDict):
    id: int
    name: str
    price: float
    quantity: int


STORE_NAME = "CAMPUS MART SUPERSTORE"
STORE_TAGLINE = "Fresh Groceries & Daily Essentials"
DISCOUNT_THRESHOLD = 1000.00
DISCOUNT_RATE = 0.10
GST_RATE = 0.05

PRODUCTS: list[Product] = [
    {"id": 101, "name": "Basmati Rice (5 kg)", "price": 450.00},
    {"id": 102, "name": "Sunflower Oil (1 L)", "price": 165.00},
    {"id": 103, "name": "Whole Wheat Flour (5 kg)", "price": 240.00},
    {"id": 104, "name": "Toor Dal (1 kg)", "price": 155.00},
    {"id": 105, "name": "Assam Tea Leaves (500 g)", "price": 220.00},
    {"id": 106, "name": "Filter Coffee Powder (250 g)", "price": 180.00},
    {"id": 107, "name": "Brown Sugar (1 kg)", "price": 95.00},
    {"id": 108, "name": "Almonds (250 g)", "price": 280.00},
    {"id": 109, "name": "Olive Oil (500 ml)", "price": 520.00},
    {"id": 110, "name": "Organic Honey (500 g)", "price": 310.00},
    {"id": 111, "name": "Dark Chocolate Bar (150 g)", "price": 140.00},
    {"id": 112, "name": "Rolled Oats (1 kg)", "price": 195.00},
]


def format_currency(amount: float) -> str:
    """Format a numeric amount in Indian Rupees."""
    return f"₹{amount:,.2f}"


def display_products(products: list[Product]) -> None:
    """Display the product catalogue in an aligned ASCII table."""
    print("\n+------+----------------------------------+--------------+")
    print("|  ID  | Product Name                     |  Price (₹)   |")
    print("+------+----------------------------------+--------------+")
    for product in products:
        price_str = format_currency(product["price"])
        print(f"| {product['id']:<4} | {product['name']:<32} | {price_str:>12} |")
    print("+------+----------------------------------+--------------+")


def get_valid_int(prompt: str, min_value: int | None = None, max_value: int | None = None) -> int:
    """Prompt the user until a valid integer within optional bounds is entered."""
    while True:
        raw_input = input(prompt).strip()
        try:
            value = int(raw_input)
        except ValueError:
            print("Invalid input. Please enter a valid whole number.")
            continue

        if min_value is not None and value < min_value:
            print(f"Invalid input. Please enter a number greater than or equal to {min_value}.")
            continue
        if max_value is not None and value > max_value:
            print(f"Invalid input. Please enter a number less than or equal to {max_value}.")
            continue

        return value


def find_product_by_id(products: list[Product], product_id: int) -> Product | None:
    """Return the product matching product_id, or None if not found."""
    for product in products:
        if product["id"] == product_id:
            return product
    return None


def add_item_to_cart(products: list[Product], cart: dict[int, CartItem]) -> None:
    """Select a product by ID and add or update its quantity in the cart."""
    display_products(products)

    while True:
        product_id = get_valid_int("Enter Product ID to add: ")
        product = find_product_by_id(products, product_id)
        if product is not None:
            break
        print(f"Product ID {product_id} does not exist in the catalogue. Please try again.")

    while True:
        quantity = get_valid_int("Enter quantity: ")
        if quantity > 0:
            break
        print("Invalid quantity. Please enter a positive quantity greater than zero.")

    if product_id in cart:
        cart[product_id]["quantity"] += quantity
        print(f"Updated '{product['name']}' quantity to {cart[product_id]['quantity']}.")
    else:
        cart[product_id] = {
            "id": product["id"],
            "name": product["name"],
            "price": product["price"],
            "quantity": quantity,
        }
        print(f"Added {quantity} x '{product['name']}' to the cart.")


def view_cart(cart: dict[int, CartItem]) -> None:
    """Display the items currently in the shopping cart."""
    if not cart:
        print("\nYour cart is currently empty.")
        return

    print("\n+------+----------------------------------+-----+--------------+--------------+")
    print("|  ID  | Product Name                     | Qty |  Unit Price  |  Item Total  |")
    print("+------+----------------------------------+-----+--------------+--------------+")
    subtotal = 0.0
    for item in cart.values():
        item_total = item["price"] * item["quantity"]
        subtotal += item_total
        unit_price_str = format_currency(item["price"])
        item_total_str = format_currency(item_total)
        print(
            f"| {item['id']:<4} | {item['name']:<32} | {item['quantity']:>3} "
            f"| {unit_price_str:>12} | {item_total_str:>12} |"
        )
    print("+------+----------------------------------+-----+--------------+--------------+")
    print(f"{'Current Subtotal:':>63} {format_currency(subtotal):>13}")


def calculate_totals(cart: dict[int, CartItem]) -> dict[str, float | bool]:
    """Compute subtotal, threshold discount, GST, and final payable amount."""
    subtotal = sum(item["price"] * item["quantity"] for item in cart.values())
    discount_applied = subtotal >= DISCOUNT_THRESHOLD
    discount_amount = round(subtotal * DISCOUNT_RATE, 2) if discount_applied else 0.0
    taxable_amount = subtotal - discount_amount
    gst_amount = round(taxable_amount * GST_RATE, 2)
    final_total = round(taxable_amount + gst_amount, 2)

    return {
        "subtotal": subtotal,
        "discount_applied": discount_applied,
        "discount_rate": DISCOUNT_RATE * 100 if discount_applied else 0.0,
        "discount_amount": discount_amount,
        "taxable_amount": taxable_amount,
        "gst_rate": GST_RATE * 100,
        "gst_amount": gst_amount,
        "final_total": final_total,
    }


def print_bill(cart: dict[int, CartItem]) -> bool:
    """Generate and print the itemized shopping bill. Returns True if generated."""
    if not cart:
        print("\nCannot generate bill: your cart is empty. Please add items first.")
        return False

    totals = calculate_totals(cart)
    width = 76

    print("\n" + "=" * width)
    print(f"{STORE_NAME:^{width}}")
    print(f"{STORE_TAGLINE:^{width}}")
    print("=" * width)
    print(f"{'Item':<34} {'Qty':>5} {'Unit Price':>16} {'Total':>18}")
    print("-" * width)

    for item in cart.values():
        item_total = item["price"] * item["quantity"]
        print(
            f"{item['name']:<34} {item['quantity']:>5} "
            f"{format_currency(item['price']):>16} "
            f"{format_currency(item_total):>18}"
        )

    print("-" * width)
    print(f"{'Subtotal':<56} {format_currency(float(totals['subtotal'])):>19}")

    if totals["discount_applied"]:
        discount_label = f"Discount ({totals['discount_rate']:.0f}% - Applied on ₹1,000+)"
        discount_str = f"-{format_currency(float(totals['discount_amount']))}"
    else:
        discount_label = "Discount (0% - Not applied; below ₹1,000)"
        discount_str = format_currency(0.0)
    print(f"{discount_label:<56} {discount_str:>19}")

    gst_label = f"GST ({totals['gst_rate']:.0f}% on discounted amount)"
    gst_str = format_currency(float(totals["gst_amount"]))
    print(f"{gst_label:<56} {gst_str:>19}")

    print("=" * width)
    final_str = format_currency(float(totals["final_total"]))
    print(f"{'FINAL PAYABLE AMOUNT':<56} {final_str:>19}")
    print("=" * width)
    print(f"{'Thank you for shopping with us!':^{width}}")
    print("=" * width)
    return True


def display_menu() -> None:
    """Print the main menu options."""
    print("\n--- SHOPPING BILL GENERATOR MENU ---")
    print("1. View Available Products")
    print("2. Add Item to Cart")
    print("3. View Current Cart")
    print("4. Generate Bill & Checkout")
    print("5. Exit")


def main() -> None:
    """Run the interactive shopping bill generator menu loop."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    cart: dict[int, CartItem] = {}

    print("Welcome to Campus Mart Shopping Bill Generator!")
    while True:
        display_menu()
        choice = get_valid_int("Enter your choice (1-5): ", min_value=1, max_value=5)

        if choice == 1:
            display_products(PRODUCTS)
        elif choice == 2:
            add_item_to_cart(PRODUCTS, cart)
        elif choice == 3:
            view_cart(cart)
        elif choice == 4:
            if print_bill(cart):
                cart.clear()
        elif choice == 5:
            print("\nExiting Shopping Bill Generator. Goodbye!")
            break


if __name__ == "__main__":
    main()
