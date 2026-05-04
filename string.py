# =========================
# PYTHON NOTES - STRING
# =========================

# 1. Creating a string
text = "Hello World"
print("1. String:", text)

# 2. Accessing characters
print("\n2. First character:", text[0])
print("Last character:", text[-1])

# 3. String length
print("\n3. Length:", len(text))

# 4. Changing case
print("\n4. Upper:", text.upper())
print("Lower:", text.lower())

# 5. Checking content
print("\n5. Is 'World' in text?", "World" in text)

# 6. Replacing text
print("\n6. Replace:", text.replace("World", "Python"))

# 7. Concatenation
a = "Hello"
b = "Python"
print("\n7. Combine:", a + " " + b)

# 8. Loop through string
print("\n8. Loop characters:")
for char in text:
    print(char)

# 9. Counting vowels
vowels = "aiueo"
total = 0
for char in text.lower():
    if char in vowels:
        total += 1

print("\n9. Number of vowels:", total)

# 10. String formatting
name = "User"
age = 16
print("\n10. Format:")
print(f"My name is {name}, I am {age} years old")