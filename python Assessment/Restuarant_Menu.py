def add_item(item):
    if(item not in menu):
        menu.append(item)
        return menu
def remove_item(item):
    if(item in menu):
        menu.remove(item)
        return menu
def check_item(item):
    if(item in menu):
        return f'Availability: {item} is available'
menu=(input("Enter items=").split())
a=input("ADD ITEM=")
r=input("REMOVE ITEM=")
c=input("CHECK ITEM=")
'''menu = ["Pizza", "Burger", "Pasta", "Salad"]

add_item ("Tacos")

remove_item ("Salad")'''

add_item(a)
remove_item(r)
print("Updated menu:",menu)
print(check_item(c))
