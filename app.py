# Variables store data (like text strings) so we can reuse them later
first_name = "Zaha"  
last_name = "Kala"  
kali = "figs"  

# An f-string lets us inject variables directly into text using curly brackets {}
message = f"Hello {first_name} {last_name} How are you doing?"  

donkey = "laughing"

# len() counts the total number of characters in a string (including spaces)
print(len(message))  

# Slicing strings uses a COLON [start:stop]. It stops right BEFORE the final index.
# This grabs indexes 0, 1, and 2 ("Hel")
print(message[0:3])  

# Grabs a single character at index 4 (the 5th character, because counting starts at 0)
print(message[4])  

# .upper() and .lower() change the text casing. They need closing parentheses ()
print(message.upper())  
print(message.lower())  

# .count() counts how many times a specific word or letter appears in the string
print(message.count('Hello'))  

# .find() returns the index where the word starts. Returns -1 if the word is not found
print(message.find('Hello'))  

# .replace(old, new) swaps out text. You must re-assign it to save the change
donkey = donkey.replace("laughing", "Me")  
print(donkey)  

print("Testing for github to understand how it works") 

num = 1
num *= 10
print (num)