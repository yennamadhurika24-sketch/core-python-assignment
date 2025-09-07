def e_commerce_cart(cart):
    if not cart:
        return "cart is empty"
    total=sum(cart.values())
    if len(cart)>5:
        total=total*0.9
    return f'Total Price={int(total)}'

cart_items={}
n=int(input("enter no.of items="))
for i in range(n):
    name=input("Enter name:")
    cost=int(input("Enter cost:"))
    cart_items[name]=cost
'''cart_items = {
    'Laptop': 50000,
    'Headphones': 2000,
    'Mouse': 500,
    'Keyboard': 1500
}'''
print(e_commerce_cart(cart_items))
    