def calculate_discount(price, discount_percent):
    if discount_percent >= 20:  # to check if discount is 20% or more
        discount_amount = price * (discount_percent / 100)  # calculate discount
        final_price = price - discount_amount
        return final_price
    else:
        return price  # no discount applied

# Asking user for original price and discount percentage
original_price = float(input("Enter the original price of the item: "))
discount = float(input("Enter the discount percentage: "))

# Use the function
final_price = calculate_discount(original_price, discount)

# Print result
print("The final price is:", final_price)
