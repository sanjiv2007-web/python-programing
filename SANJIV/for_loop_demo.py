fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(fruit)

    for number in range(1,5):
        print(number)

    text = "Hello"
    for letter in text:
        print(letter)

    fruits = ["apple", "banana", "orange"]
    for fruit in fruits:
        if fruit == "apple":
            break
        print(fruit)

        fruits = ["apple", "banana", "orange"]
        for fruit in fruits:
            if fruit == "apple":
                continue
            print(fruit)
