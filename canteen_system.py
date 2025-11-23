# Smart Canteen Food Ordering System

import random
import time

menu = {
    "Cold Coffee": 60,
    "Masala Dosa": 120,
    "Fried Rice": 120,
    "Veg Thali":200,
    "Chicken Roll": 150,
    "Ice Cream": 70,
    "Burger": 60,
    "Chilli Paneer": 100,
}

DISCOUNT_THRESHOLD = 500
DISCOUNT_RATE = 0.10

def display_menu():
    print("\n-------- MENU --------")
    for item, price in menu.items():
        print(f"{item:15} : ₹{price}")
    print("----------------------\n")

def is_item_available(item_name: str) -> bool:
    return item_name in menu

def calculate_bill(order_list):
    """Returns (total, discount, final_amount)."""
    total = 0
    for item, qty in order_list:
        total += menu[item] * qty
    discount = total * DISCOUNT_RATE if total > DISCOUNT_THRESHOLD else 0
    final_amount = total - discount
    return total, discount, final_amount

def get_quantity_for(item):
    while True:
        try:
            qty = int(input(f"Enter quantity for {item}: "))
            if qty <= 0:
                print("Quantity must be greater than 0.")
                continue
            return qty
        except ValueError:
            print("Invalid input! Please enter a number.")

def normalize_items(raw: str):
    # Support multiple items: "pizza, burger, juice"
    # Convert each to Title Case to match menu keys
    return [s.strip().title() for s in raw.split(",") if s.strip()]

def main():
    print("=== Welcome to Smart Canteen Food Ordering System ===\n")

    student_id = input("Enter your Student ID: ").strip()
    if not student_id:
        print("Student ID cannot be empty. Exiting...")
        return

    display_menu()

    order_list = []
    while True:
        raw = input("Enter item(s) to order: ").strip()
        if not raw:
            continue

        candidates = normalize_items(raw)

        invalid = [c for c in candidates if not is_item_available(c)]
        valid = [c for c in candidates if is_item_available(c)]

        if invalid:
            print("Item(s) not available:", ", ".join(invalid))
            if not valid:
                more = input("Add more items? (yes/no): ").strip().lower()
                if more in ["no", "n"]:
                    break
                else:
                    continue

        for item in valid:
            qty = get_quantity_for(item)
            order_list.append((item, qty))
            print(f"Added: {item} x {qty} = ₹{menu[item]*qty}")

        more = input("Add more items? (yes/no): ").strip().lower()
        if more in ["no", "n"]:
            break

    if not order_list:
        print("No items ordered. Exiting...")
        return

    # Calculate bill
    total, discount, final_amount = calculate_bill(order_list)

    # Generate order number
    order_no = f"ORD{random.randint(1000, 9999)}"

    # Estimated pickup time (15 minutes from now)
    pickup_time = time.strftime("%I:%M %p", time.localtime(time.time() + 15 * 60))

    # Display final bill
    print("\n" + "=" * 40)
    print("         FINAL BILL RECEIPT")
    print("=" * 40)
    print(f"Student ID    : {student_id}")
    print(f"Order No.     : {order_no}")
    print("\nItems Ordered:")
    print("-" * 30)
    for item, qty in order_list:
        item_total = menu[item] * qty
        print(f"{item:15} x {qty:2} = ₹{item_total:4}")
    print("-" * 30)
    print(f"Total Amount  : ₹{total:.2f}")
    print(f"Discount Applied (10%): ₹{discount:.2f}")  # always show
    print(f"Final Amount  : ₹{final_amount:.2f}")
    print(f"Estimated Pickup Time: {pickup_time}")
    print("=" * 40)
    print("Thank you for visiting Smart Canteen, Enjoy your meal! 😊") 

if __name__ == "__main__":
    main()