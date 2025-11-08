my_list = ["apple", "banana", "cherry"]
print(my_list)

number = [10, 20, 30]
print(number)

# mixed data types
mixed = ["Hello",99,3.14,True]
print(mixed)

# empty list
empty_list = ()
print(len(empty_list))

# accessing elements from list - indexing
fruits = ["apple", "banana", "cherry"]

# access frist item
first_item = fruits[0]
print("first item:",first_item)

third_item = fruits[1]
print("third item:",third_item)

second_item = fruits[2]
print("second item:",second_item)

# access last item using negative index
last_item_alt = fruits[-1]
print("last items using negative index:", last_item_alt)

# updating list items
fruits = ["apple", "banana", "cherry"]

fruits[1] = "blueberry"
print(fruits)

fruits[-1] = "kiwi"
print(fruits)

fruits[0] = "grape"
print(fruits)

# adding items to a list

# create empty list
fruits = []

# append method
fruits.append("apple")
fruits.append("banana")
fruits.append("cherry")
print(fruits)
reversed_fruits = fruits[::-1]
print(reversed_fruits)

#insert method
fruits.insert(1,"orange")
print(fruits)

# extend method
fruits.extend(["mango","kiwi"])
print(fruits)

