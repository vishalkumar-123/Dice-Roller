import random
print("WELCOME")
print("You want to roll a dice")
wish=input("Enter (yes/no): ")
if wish.lower()=="yes":
    print(random.randint(1,6))
elif wish.lower()=="no":
    print("Thanks for playing")
else:
    print("Invalid input")