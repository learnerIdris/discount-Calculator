price = input("Enter the price of the item: ")

discount_percent = input("Enter the discount-percent of the item: ")

def calculate_discount(price, discount_percent):
  discount_percent = float(discount_percent)
  price = float(price)  
  if discount_percent >= 20:
    discount = price * (discount_percent / 100) 
    discount_price = price - discount
    return discount_price
  else:
    return price

print(f" The price is  {calculate_discount(float(price), float(discount_percent))}")
