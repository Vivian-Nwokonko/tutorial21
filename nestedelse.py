#nested else is like having an if inside an else

if ...:
    pass
elif ...: #elif is aving an if inside an else
    pass
else:
    pass

letter = input("Enter letter: ")
vowels = ["a", "e", "i", "o", "u"]
consonants = ["b", "c", "d", "g", "h", "k"]

if letter in vowels:
    print(f"{letter} is a vowel")
elif letter in consonants:
    print(f"{letter} is a consonat")
else:
    print("No idea where it belongs")
    #the second else means if neither of the two conitions eist ten the third condition should effect
