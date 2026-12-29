article = input("Article : ")
price = float(input("Prix : "))
quantity = int(input("Quantité : "))
coupon = float(input("Remise en % : "))
width = 10
total = price * quantity
reduction = total *(coupon/100)
print(f"{quantity} x {article}")
print(f"Total{:< 5}: { (coupon)}")
print(f"")
print(f"À payer")