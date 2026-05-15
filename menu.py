menu = {
    "biryani": {"price": 150, "category": "main"},
    "chicken biryani": {"price": 180, "category": "main"},
    "veg biryani": {"price": 120, "category": "main"},
    "dosa": {"price": 60, "category": "breakfast"},
    "masala dosa": {"price": 80, "category": "breakfast"},
    "idli": {"price": 40, "category": "breakfast"},
    "pesarattu": {"price": 70, "category": "breakfast"},
    "lassi": {"price": 50, "category": "drink"},
    "chai": {"price": 20, "category": "drink"},
    "water": {"price": 10, "category": "drink"},
    "gulab jamun": {"price": 40, "category": "dessert"},
    "ice cream": {"price": 60, "category": "dessert"},
}

def show_menu():
    print("\n===== WELCOME TO AI RESTAURANT =====")
    print(f"{'Item':<20} {'Price':>10}")
    print("-" * 32)
    for item, details in menu.items():
        print(f"{item.title():<20} Rs.{details['price']:>5}")
    print("=" * 32)

def get_price(item_name):
    item_name = item_name.lower()
    if item_name in menu:
        return menu[item_name]["price"]
    return None

if __name__ == "__main__":
    show_menu()