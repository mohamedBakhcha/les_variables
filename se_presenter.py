name = input("Prénom : ")
try:
    age = int(input("Âge : "))#only handling the  type crash not logical values
    print(f"Bonjour {name}, tu as {age} ans.")
except:
    print("age input was not valid")
    