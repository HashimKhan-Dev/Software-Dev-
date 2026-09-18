```python
# ============================================================
# PYTHON MODULES, STANDARD LIBRARY & OS — REFERENCE
# ============================================================
#
# MODULES:
# A module is a Python file containing code we can reuse.
#
# Instead of writing everything ourselves, we can import
# existing functionality and use it in our program.
#
# STANDARD LIBRARY:
# Python comes with many built-in modules called the
# Python Standard Library.
#
# Examples:
#     math
#     os
#     random
#     datetime
#     json
#
# We do NOT need to install these with pip.
#
# ============================================================


# ============================================================
# 1. IMPORTING A MODULE
# ============================================================

import math

# 'math' is part of Python's Standard Library.
#
# We use the module name followed by a dot to access
# something inside that module.

print(math.sqrt(25))

# sqrt() calculates the square root.
#
# Output:
# 5.0


# ============================================================
# 2. IMPORTING ONE SPECIFIC THING FROM A MODULE
# ============================================================

from math import sqrt

# Instead of importing the whole module name into our code,
# we can import only the function we need.

print(sqrt(25))

# Now we can use sqrt() directly without:
#
# math.sqrt()
#
# This can be useful when we only need a small part
# of a module.


# ============================================================
# 3. USING AN ALIAS
# ============================================================

import math as m

# 'as m' gives the module a shorter name.
#
# This means:
#
# math -> m

print(m.sqrt(25))

# Aliases can make frequently used modules shorter to type.


# ============================================================
# 4. IMPORTANT IDEA ABOUT MODULES
# ============================================================

# Think of a module like a toolbox.
#
# math = toolbox containing mathematical functions
# os   = toolbox for interacting with the operating system
#
# import math
# -> brings the toolbox into our program.
#
# math.sqrt()
# -> uses a tool from that toolbox.


# ============================================================
# OS MODULE
# ============================================================

import os

# os = Operating System
#
# The os module allows Python to interact with the
# operating system and filesystem.
#
# This is particularly useful for automation and DevOps.


# ============================================================
# 5. os.getcwd()
# ============================================================

location = os.getcwd()

print(location)

# getcwd() means:
#
# Get Current Working Directory
#
# It tells us which folder Python is currently working in.
#
# This is important because relative paths such as:
#
#     "config.txt"
#
# are looked for relative to the current working directory.


# ============================================================
# 6. os.listdir()
# ============================================================

items = os.listdir()

print(items)

# listdir() gives us a list containing the items
# inside the current working directory.
#
# It can contain:
# - files
# - folders
#
# Example:
#
# ["demo.txt", "logs", "config.txt", "backup"]


# ============================================================
# 7. LOOPING THROUGH os.listdir()
# ============================================================

items = os.listdir()

for item in items:
    # 'items' is the complete list.
    # 'item' represents ONE item from that list.
    print(item)


# IMPORTANT:
#
# DON'T accidentally print the whole list inside the loop:
#
# for item in items:
#     print(items)
#
# That would print the entire list once for every item.
#
# Instead:
#
# for item in items:
#     print(item)
#
# prints each item individually.


# ============================================================
# 8. os.path.exists()
# ============================================================

file_exists = os.path.exists("config.txt")

print(file_exists)

# exists() checks whether a file OR directory exists.
#
# It returns a Boolean:
#
# True  -> it exists
# False -> it does not exist


# ============================================================
# 9. USING exists() WITH if
# ============================================================

file_exists = os.path.exists("config.txt")

if file_exists == True:
    print("Config file found")
else:
    print("Config file missing")


# A cleaner Python version is:
#
# if file_exists:
#     print("Config file found")
# else:
#     print("Config file missing")
#
# Python already understands True/False values,
# so we don't need to write == True.


# ============================================================
# 10. os.mkdir()
# ============================================================

os.mkdir("logs")

# mkdir() means:
#
# Make Directory
#
# This creates a new folder called "logs"
# inside the current working directory.
#
# IMPORTANT:
# os.mkdir() performs an action.
# It does not give us a useful value back.
#
# Therefore we normally don't need:
#
# backup = os.mkdir("logs")
#
# because backup would simply contain None.


# ============================================================
# 11. CHECKING WHERE THE NEW DIRECTORY WAS CREATED
# ============================================================

os.mkdir("logs2")

current_directory = os.getcwd()

print(current_directory)
print("Backup folder created")

# logs2 is created inside the current working directory.
#
# getcwd() lets us verify exactly where Python is working.


# ============================================================
# 12. os.path.isdir()
# ============================================================

directory_exists = os.path.isdir("logs2")

print(directory_exists)

# isdir() checks whether a path is a DIRECTORY.
#
# True  -> the path exists and is a directory
# False -> it is not a directory


# ============================================================
# 13. os.path.isfile()
# ============================================================

file_exists = os.path.isfile("demo.txt")

print(file_exists)

# isfile() checks whether a path is a FILE.
#
# True  -> the path is a file
# False -> it is not a file


# ============================================================
# 14. isdir() + isfile() TOGETHER
# ============================================================

directory_exists = os.path.isdir("logs2")
file_exists = os.path.isfile("demo.txt")

print(directory_exists)
print(file_exists)

# If logs2 is a directory and demo.txt is a file,
# both results will be:
#
# True
# True


# ============================================================
# 15. IMPORTANT: FUNCTIONS NEED ()
# ============================================================

# Correct:
#
# os.path.isdir("logs2")
# os.path.isfile("demo.txt")
#
# The parentheses () CALL the function and give it
# the information it needs.
#
#
# Incorrect:
#
# os.path.isdir
# os.path.isfile
#
# Without (), you're referring to the function itself,
# not running it.


# ============================================================
# 16. os.path FUNCTIONS
# ============================================================

# os.path is useful for working with paths.
#
# Examples we've learned:
#
# os.path.exists(path)
#     -> Does this path exist?
#
# os.path.isfile(path)
#     -> Is this path a file?
#
# os.path.isdir(path)
#     -> Is this path a directory?
#
# These functions return True or False.


# ============================================================
# 17. DEVOPS EXAMPLE
# ============================================================

import os

config_exists = os.path.isfile("config.txt")

if config_exists:
    print("Config file found. Continue automation.")
else:
    print("Config file missing. Stop automation.")

# This is the kind of logic that becomes useful in
# real automation scripts.
#
# For example:
#
# 1. Check whether a configuration file exists.
# 2. If it exists, continue.
# 3. If it doesn't exist, handle the problem.


# ============================================================
# 18. WHAT WE HAVE LEARNED
# ============================================================

# MODULES
# ------------------------------------------------------------
#
# import math
#     -> import a module
#
# from math import sqrt
#     -> import one specific function
#
# import math as m
#     -> give a module an alias
#
#
# STANDARD LIBRARY
# ------------------------------------------------------------
#
# Python's Standard Library contains modules that come
# with Python.
#
# We used:
#
# math
# os
#
# We don't need to install these with pip.


# OS MODULE
# ------------------------------------------------------------
#
# os.getcwd()
#     -> get current working directory
#
# os.listdir()
#     -> list files and folders
#
# os.path.exists()
#     -> check whether a path exists
#
# os.path.isfile()
#     -> check whether a path is a file
#
# os.path.isdir()
#     -> check whether a path is a directory
#
# os.mkdir()
#     -> create a directory


# ============================================================
# DEVOPS RELEVANCE
# ============================================================

# The os module is useful for automation because scripts
# often need to interact with the machine they are running on.
#
# Examples:
#
# - Checking whether files exist
# - Creating folders
# - Listing files
# - Checking directories
# - Working with paths
# - Preparing log directories
# - Automating repetitive filesystem tasks
#
# We don't need to memorise every os function.
#
# Learn the commonly useful ones, then look up other
# functions when a project requires them.


# ============================================================
# NEXT TOPIC
# ============================================================

# FILE HANDLING
#
# Next we will learn how to actually work with the contents
# of files:
#
#     open()
#     read
#     write
#     append
#     with
#
# This is especially important for automation because
# scripts frequently work with:
#
#     .txt
#     .log
#     .csv
#     .json
#     configuration files
#
# ============================================================
