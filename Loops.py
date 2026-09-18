# =========================
# FOR LOOPS
# =========================

# range(1, 21) starts at 1 and stops BEFORE 21.
# So this prints numbers 1 to 20.
for number in range(1, 21):
    print(number)


# A for loop can go through each item in a list.
servers = ["web01", "web02", "web03", "db01", "db02"]

for server in servers:
    print("Checking: " + server)


# range(start, stop, step)
# Starts at 2, stops before 31, and increases by 2.
# This prints even numbers from 2 to 30.
for number in range(2, 31, 2):
    print(number)


# =========================
# BREAK
# =========================

# break completely stops the loop.
for number in range(1, 11):

    if number == 6:
        break

    print(number)

# Output:
# 1
# 2
# 3
# 4
# 5


# =========================
# CONTINUE
# =========================

# continue skips the current iteration
# and moves to the next one.
for number in range(1, 11):

    if number == 5:
        continue

    print(number)

# Output:
# 1
# 2
# 3
# 4
# 6
# 7
# 8
# 9
# 10


# continue can be useful for skipping something
# that we don't want to process.
servers = ["web01", "web02", "offline", "web03", "web04"]

for server in servers:

    if server == "offline":
        print("Skipping offline server")
        continue

    print("Checking: " + server)


# =========================
# WHILE LOOPS
# =========================

# A while loop keeps running while its condition is True.
number = 1

while number <= 10:
    print(number)

    # Increase the number so the loop eventually becomes False.
    number = number + 1


# Count down from 10 to 1.
number = 10

while number >= 1:
    print(number)

    # Decrease the number each time the loop runs.
    number = number - 1


# Count up from 2 to 10 in steps of 2.
number = 2

while number <= 10:
    print(number)

    # Increase by 2 each time.
    number = number + 2


# =========================
# WHILE LOOP + USER INPUT
# =========================

# Get a number from the user.
# int() converts the input from a string into an integer.
number = int(input("Enter a number: "))

# Start counting from 1.
counter = 1

# Keep looping while the counter has not passed the user's number.
while counter <= number:
    print(counter)

    # Increase the counter so the loop eventually stops.
    counter = counter + 1


# Ask the user where the countdown should start.
starting_number = int(input("Enter a starting number: "))

# Keep counting down while the number is 1 or higher.
while starting_number >= 1:
    print(starting_number)

    # Decrease by 1 each time.
    starting_number -= 1


# =========================
# WHILE LOOP + PASSWORD
# =========================

# Ask the user for the password.
password = input("Enter password: ")

# Keep asking while the password is NOT correct.
while password != "python123":

    # Ask for a new password inside the loop.
    # This is important because the password needs to change
    # so the condition can eventually become False.
    password = input("Incorrect password, enter password again: ")

# Once the correct password is entered,
# the while condition becomes False and the loop ends.
print("Access granted")