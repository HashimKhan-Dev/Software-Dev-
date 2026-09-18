# ============================================================
# 1. CREATE / WRITE TO A FILE
# ============================================================

# open() opens a file.
#
# "demo.txt" = the name of the file we want to open
# "w"        = write mode
#
# "with" automatically closes the file when we are finished.
with open("demo.txt", "w") as file:

    # write() adds text to the file.
    # \n means "new line".
    file.write("my name is goat\n")
    file.write("Web01\n")
    file.write("web02\n")
    file.write("web03\n")


# ============================================================
# 2. READ THE WHOLE FILE
# ============================================================

# Opening the file without "w" or "a" means we are reading it.
# "r" is the default mode, so:
#
# with open("demo.txt") as file:
#
# is the same as:
#
# with open("demo.txt", "r") as file:

with open("demo.txt") as file:

    # read() gets ALL of the contents of the file
    # and stores it inside the variable "content".
    content = file.read()

# Print the contents after reading the file.
print(content)


# ============================================================
# 3. APPEND TO THE FILE
# ============================================================

# "a" = append mode.
#
# Append means:
# "Go to the END of the existing file and add more stuff."
#
# IMPORTANT:
# "w" would overwrite the existing contents.
# "a" keeps the existing contents and adds to them.

with open("demo.txt", "a") as file:

    file.write("how are you?\n")
    file.write("im good thank you\n")


# ============================================================
# 4. READ THE FILE AGAIN
# ============================================================

# We open the file again so we can see the new contents.

with open("demo.txt") as file:

    # read() reads the entire file.
    content = file.read()

print(content)


# ============================================================
# 5. READ THE FILE ONE LINE AT A TIME
# ============================================================

# Instead of using read() to get everything at once,
# we can loop through the file.
#
# Each time the loop runs, "line" contains one line
# from the file.

with open("demo.txt") as file:

    for line in file:

        # strip() removes whitespace from the beginning/end.
        #
        # Most importantly here, it removes the \n
        # (newline character) from the end of the line.
        print(line.strip())


# ============================================================
# 6. SEE WHICH LINE WE ARE CURRENTLY READING
# ============================================================

# We can add text before the line to make the output clearer.

with open("demo.txt") as file:

    for line in file:

        # Print "CURRENT LINE:" followed by the line
        # we are currently processing.
        print("CURRENT LINE:", line.strip())


# ============================================================
# 7. FIND A SPECIFIC SERVER
# ============================================================

# This is where file handling starts becoming useful
# for DevOps automation.
#
# We can read a file containing servers and check
# whether a particular server exists.

with open("demo.txt") as file:

    # Loop through the file one line at a time.
    for line in file:

        # Remove the newline from the line.
        line = line.strip()

        # Print the current line.
        print(line)

        # Check whether the current line is exactly "Web01".
        if line == "Web01":

            # If it is found, tell us.
            print("Server found: Web01")
```

### What you've learned here


""""""
| Code                    | Meaning                                |
| ----------------------- | -------------------------------------- |
| `open("demo.txt", "w")` | Open/create a file for **writing**     |
| `open("demo.txt", "a")` | Open a file for **appending**          |
| `open("demo.txt")`      | Open a file for **reading**            |
| `with`                  | Automatically handles closing the file |
| `file.write()`          | Put text **into** a file               |
| `file.read()`           | Read the **entire** file               |
| `for line in file`      | Read the file **one line at a time**   |
| `line.strip()`          | Remove whitespace/newline characters   |
| `if line == "Web01"`    | Check for a specific line              |

### The big picture
