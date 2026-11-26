def calculator_total(cart,discount_limit10):
    total=0
    for price,miqdar in cart.values():
        total+=price*miqdar

    if total >= discount_limit10:
        total=total*0.9
    return total

cart = {"alma":(1.5,6),
        "corek":(0.8,2),
        "sud":(2.2,1)}
print(calculator_total(cart, 10))

for price,miqdar in cart.items():
    print(price,miqdar)


