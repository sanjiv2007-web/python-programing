# basic function
def greet():
    print("edi uluvan")

greet()
greet()
greet()

#greeting with name
def greet_user(name):
    print("I LOVE,",name)

greet_user("TVK")
greet_user("Thalapathy")
greet_user("Vijay")

#square function
def square(num):
    return num * num

result = square(6)
print("square:",result)
print(square(10))
print(square(100))

# maximum of toe numbers
def get_max(a,b):
    if a > b:
        return a
    else:
        return b

max_value = get_max(40,50)
print("maximum:",max_value)

# calling function inside a loop
def greet_user(name):
    print("Hello,"+name+"!")

names = ["tvk","thalapathy","vijay"]
for name in names:
    greet_user(name)

# function with default values
def greet_default(name="vijay"):
    print("Hello,",name)

greet_default()
greet_default("suresh")
