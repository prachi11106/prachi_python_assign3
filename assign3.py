# Q1. Difference between Method Overriding and Method Overloading

# Method Overriding is between the parent and the child class. In this the child class redefines the method of parent class but the method and the parameter names are same where as in Method Overloading python doesn't support it like jawa and c++ does but similar activites can be performed using the default parameters or arguments and also in this the method names are same but there are different no. of parameters

# Method Overriding Example
class Food:
    def taste(self):
        print("This food has a generic taste.")

class Pizza(Food):
    def taste(self):   # Overriding parent method
        print("Pizza tastes cheesy and delicious!")

# Method Overloading Example 
class FoodOrder:
    def order(self, item1=None, item2=None, item3=None):
        items = [item for item in [item1, item2, item3] if item]
        print("Order placed for:", ", ".join(items))

pizza = Pizza()
pizza.taste()  

order = FoodOrder()
order.order("Burger")               
order.order("Burger", "Fries")        
order.order("Burger", "Fries", "Coke")


# Q2. Describe the role and types of constructors in Python with a suitable example.


# Ans:- Constructors are special methods which is used for initializing the object when we create it. The most commonly used constructor is __init__ , it sets up initial values for the variable. It helps in  in defining how objects start. It also improvesreliability and clarity.

# There are two types of constructors default and Parameterixed

# Default Constructor
class Food:
    def __init__(self):
        self.name = "Unknown Food"
        self.price = 0

# Parameterized Constructor
class Dish:
    def __init__(self, name, price):
        self.name = name
        self.price = price

f1 = Food()
print(f"Food: {f1.name}, Price: {f1.price}")

d1 = Dish("Pasta", 250)
print(f"Dish: {d1.name}, Price: ₹{d1.price}")