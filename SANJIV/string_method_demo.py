#lower
original = "Hello World"
lowered = original.lower()
print("Lowercase: ", lowered)

# upper method
uppered = original.upper()
print("Uppercase: ", uppered)

#strip() method
messy = " Python "
cleaned = messy.strip()
print("After strip: ", cleaned)

#replace() method
text = "Java is powerful"
updated = text.find("Python")
print("After replace: ", updated)

#split() method
sentence = "python is easy to learn"
words = sentence.split()
print("split result:", words)

# find() method
text = "learning python is fun"
position = text.find("python")
print("Found at index:", position)

# title() method
heading = "Welcome to Python programming"
formatted = heading.title()
print("Title case: ", formatted)

# capitalize() method
msg = "hello WORLD"
cleaned = msg.capitalize()
print("capitalize: ", cleaned)

# startswith() method
greeting = "Hello everyone"
print(greeting.startswith("Hello"))
print(greeting.startswith("Hi"))

#endswith() method
print(greeting.endswith("everyone"))
print(greeting.endswith("Hello"))

# count() method
sentence = "Python is easy. Python is powerful. Python is popular."
count = sentence.count("Python")
print("total count: ", count)

#isalpha() method
name = "Python"
print(name.isalpha())

mixed = "python3"
print(mixed.isalpha())

#isdigit() method
num = "2025"
print(num.isdigit())

bad_input = "year2025"
print(bad_input.isdigit())

# isalnum() method
code = "abc123"
print(code.isalnum())

value = "abc 123"
print(value.isalnum())

#join() method
words = ["Python", "is", "awesome"]
result =" ".join(words)
print(result)
