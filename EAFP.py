# ============================================================
# PYTHON ERROR HANDLING / EAFP REFERENCE
# ============================================================

# try = "attempt this code"
# except = "if this specific error happens, handle it"
# else = "if NO error happened, do this"
# finally = "run this NO MATTER WHAT"
#
# EAFP = Easier to Ask Forgiveness than Permission
# Instead of checking first whether something will work,
# we try it and handle the error if it fails.


# ============================================================
# 1. VALUEERROR — INVALID USER INPUT
# ============================================================

try:
    # input() always gives us a STRING.
    # int() tries to convert that string into an integer.
    number = int(input("Enter a number: "))

except ValueError:
    # This runs if the user enters something like "hello".
    # Python cannot convert "hello" into an integer.
    print("Invalid number.")

else:
    # else belongs to the try/except.
    # It ONLY runs if the try block succeeded.
    print(f"You entered: {number}")


# ============================================================
# 2. FILENOTFOUNDERROR — MISSING FILE
# ============================================================

try:
    # Try to open the configuration file.
    # If it doesn't exist, Python raises FileNotFoundError.
    with open("config.txt") as file:

        # Read the contents of the file.
        data = file.read()

except FileNotFoundError:
    # Runs only if config.txt cannot be found.
    print("Config file not found")

else:
    # Runs only if the file was successfully opened and read.
    print("Config loaded successfully:")
    print(data)


# ============================================================
# 3. FILE + CONVERSION + IF / ELSE + MULTIPLE EXCEPTIONS
# ============================================================

try:
    # Try to open the CPU file.
    with open("cpu.txt") as file:

        # File contents come in as a STRING.
        data = file.read()

        # Convert the string into an INTEGER.
        # Example: "85" -> 85
        #
        # If the file contains "hello", this raises ValueError.
        data = int(data)

    # This runs after the conversion succeeded.
    if data > 80:
        print("CPU usage too high")

    else:
        # Runs when CPU usage is 80 or below.
        print("CPU usage normal")


except FileNotFoundError:
    # Handles the situation where cpu.txt doesn't exist.
    print("CPU file not found")


except ValueError:
    # Handles the situation where cpu.txt contains
    # something that cannot be converted into an integer.
    print("Invalid CPU data")


# ============================================================
# 4. ELIF
# ============================================================

cpu = 65

if cpu > 80:
    print("CPU usage too high")

elif cpu > 60:
    # elif means "otherwise, if this condition is true".
    print("CPU usage getting high")

else:
    # Runs if none of the previous conditions were true.
    print("CPU usage normal")


# ============================================================
# 5. FINALLY
# ============================================================

try:
    # Try something that could fail.
    number = int("100")

except ValueError:
    print("Invalid number")

finally:
    # FINALLY ALWAYS RUNS.
    #
    # It runs whether the try succeeds OR fails.
    # It's commonly used for cleanup.
    print("Finished processing")


# ============================================================
# 6. FULL STRUCTURE
# ============================================================

try:
    # Code that might cause an exception.
    pass

except ValueError:
    # Handles ValueError.
    pass

except FileNotFoundError:
    # Handles FileNotFoundError.
    pass

else:
    # Runs only if NO exception happened.
    pass

finally:
    # ALWAYS runs.
    pass