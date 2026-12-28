def discount(price):
    if price < 1250:
        return price
    return price - (price * 0.1)

print(discount(2590))

# How this Program Works:
# The function `discount` takes a single argument `price`. It checks if the price is
# less than 1250. If it is, the function returns the original price without any discount. If the price is 1250 or more, it calculates a 10% discount on the price and returns the discounted price. In this case, when we call `discount(2590)`, since 2590 is greater than 1250, it applies a 10% discount and returns the discounted price of 2331.