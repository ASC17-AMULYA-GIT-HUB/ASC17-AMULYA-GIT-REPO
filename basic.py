store_name = "ShopEase"
welcome_message = f"Welcome to {store_name} - Your Online Marketplace!"
print(welcome_message)

item_count = 150
item_price = 29.9
is_available = True
item_description = "A versatile gadget for everyday use."
item_tags = ["gadget", "elctronics", "utility"]
item_details = {"brand": "TechCorp", "warranty": "2 years"}
item_id = None

print(f"Item Count: {item_count}")
print(f"Item Price: {item_price}")
print(f"Is Availabale: {is_available}")
print(f"Item Description: {item_description}")
print(f"Item Tags: {item_tags}")
print(f"Item Details: {item_details}")
print(f"Item ID: {item_id}")


total_cost = item_count * item_price
total_cost_str = str(total_cost)
print(f"Total Cost for {item_count} items: $total_cost_str")

item_count_str = "200"
item_count_int = int(item_count_str)
print(f"Updated Item Count: {item_count_int}")
print(f"Item Count as Float: {float(item_count_int)}")