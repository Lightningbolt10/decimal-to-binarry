
num = int(input("Enter a number: "))
binary = ""


while num > 0:
    digit = str(num % 2)   
    
    
    for x in [digit]:
        binary = x + binary
    
    num = num // 2   

print("Binary is:", binary)
