# calculator
# operator=input("Enter an operator (+ - * /): ")
# numA=int(input("Enter number A: "))
# numB=int(input("Enter number B: "))

# if(operator)== "+":
#     result=numA+numB
#     print(result)

# elif(operator)== "-":
#     result=numA-numB
#     print(result)

# elif(operator)== "*":
#     result=numA*numB
#     print(result)

# elif(operator)== "/":
#     result=numA/numB
#     print(result)

# weight conversion
weight=float(input("Enter your weight: "))
unit=input("Kilogram or Pounds (K or L): ")

if unit=="K":
    weight = weight*2.204
    print(f"round{weight,2}")
elif unit =="L":
    weight = weight/2.204
    print(f"round{weight,2}")

