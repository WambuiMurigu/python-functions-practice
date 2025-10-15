def calculate_discount(price,discount_percent):
    if discount_percent>=20:
        discount_amount=(discount_percent/100 )*price
        final_amount=price-discount_amount
        return final_amount
    else:
        return price
price=float(input('Enter the original value of price:'))
discount_percent=float(input('Enter the discount percentage:'))

final_amount=calculate_discount(price,discount_percent)
if discount_percent>=20:
    print(f"The final price after{discount_percent}%is {final_amount:.2f})
    else:
    print(f"No discount applied. The price remains: {final_amount:.2f}")


