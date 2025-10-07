s = "Hello, World"
print("Original String:", s)
print("Uppercase:", s.upper())
print("Replace 'World' with 'Python':", s.replace("World", "Python"))
print("Split by comma:", s.split(","))
 
a = 10
b = 3
print("\nNumbers: a =",a,",b =",b)
print("Addition:", a + b)
print("Division:", a / b)
print("Integer Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)
print("Power:", a ** b)

list = [1,2,3,4,5]
print("\nOriginal List:", list)
print("Append 6:", list.append(6) or list)
print("Remove 2:", list.remove(2) or list)
print("Pop last element:", list.pop() or list)
print("Sort List:", list.sort() or list)

unsorted =[3, 1, 4, 2]
print("Unsorted List:", unsorted)
unsorted.sort()
print("Sorted List:", unsorted)

unsorted.reverse()
print("Reversed List:", unsorted)

print("Index of 4 in list:", list.index(4))
print("Is 2 in list?", 2 in list)
print("Is 10 in list?", 10 in list)

list_copy = list.copy()
list_copy.append(99)
print("Original list after copy and modifying copy:", list)
print("Modified copy:", list_copy)

product = {
    "name": "Wireless Mouse",
    "price": 25.4,
    "stock": 12,
}
print("************************************")
print(product["name"])
print(product["price"])
print(product["stock"])

catalog = {
    101: {"name": "Wireless Mouse", "price": 25.4, "stock": 12},
    102: {"name": "Keyboard", "price": 45.0, "stock": 7},
    103: {"name": "Monitor", "price": 150.75, "stock": 5},
}
print("************************************")
print(catalog[101]["name"])
print(catalog[101]["price"])

product_id = 101
quantity_bought = 2
catalog[product_id]["stock"] -= quantity_bought
print("Updated stock for product 101:", catalog[101]["stock"])

catalog[104] = {"name": "USB-C Cable", "price": 10.0, "stock": 20}
