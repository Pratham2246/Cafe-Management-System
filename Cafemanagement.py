menu = {
    'Tea':10,'Coffee':20,'Pasta':60,'Burger':70,'Pizza':80,'Sandwich':80,'Dosa':100,
}  

print("Welcome to Pratham Restaurent")
print("Tea: Rs10\nCoffee:  Rs20\nPasta: Rs60\nBurger: Rs70\nPizza: Rs80\nSandwich: Rs80\nDosa: Rs100")

order=0
item1=input("Enter the name of item you want to order:")
if item1 in menu:
    order = order + menu[item1]
    print("Your item ",item1, " has been added ")

else: 
    print("Entered item ",item1, "is not present in our Restaurent")

order1=input("Do you want to add another item? (Yes/No)")
if order1=="Yes":
    item2=input("Enter the name of another item you want to order")
    if item2 in menu:
        order=order + menu[item2]
        print("Your item ",item1,"and",item2, "has been added")
    else:
        print("Ordered item ",item2," is not present in our Restaurent")

print("The Total Amount of items to pay is " ,order)

