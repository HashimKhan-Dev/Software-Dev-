# ============================================================
# PYTHON FUNCTIONS — FUNC3 REFERENCE
# ============================================================
#
# Functions let us group code into reusable blocks.
# We define a function once and call it whenever we need it.
#
# Main topics covered:
# - Basic functions
# - Parameters and arguments
# - Multiple parameters
# - return vs print
# - Conditional returns
# - Default parameters
# - Positional and keyword arguments
# - *args
# - **kwargs
# - .get()
# - Scope
# - global
# - Functions calling other functions
# - Multiple return values
# - Docstrings
# - Good function design
#
# ============================================================


# ============================================================
# 1. BASIC FUNCTION
# ============================================================

def say_hello():
    # The code inside the function does not run until
    # we actually call the function.
    print("Hello, welcome to Python!")


# Calling the function runs the code inside it.
say_hello()


# ============================================================
# 2. PARAMETERS AND ARGUMENTS
# ============================================================

def greet_user(name):
    # 'name' is a parameter.
    # It acts like a variable that receives a value.
    print(f"Hello {name}, welcome!")


# "Lyrix", "Bob" and "Tom" are arguments.
# They are the actual values passed into the function.
greet_user("Lyrix")
greet_user("Bob")
greet_user("Tom")


# ============================================================
# 3. MULTIPLE PARAMETERS
# ============================================================

def server_status(server_name, status):
    # The function receives two pieces of information.
    print(f"{server_name} is {status}")


server_status("web01", "online")


# ============================================================
# 4. return VS print
# ============================================================

def calculate_total(a, b):
    # return sends the result back to the code that
    # called the function.
    return a + b


# We can store the returned value in a variable.
result = calculate_total(10, 6)

# print() displays the result on the screen.
print(result)


# IMPORTANT:
#
# print() = displays something
# return  = sends a value back
#
# A function that does not return anything gives back None.


# ============================================================
# 5. CONDITIONAL return
# ============================================================

def check_age(age):
    # The function can return different values depending
    # on a condition.
    if age >= 18:
        return "Access granted"
    else:
        return "Access denied"


check = check_age(20)
print(check)


# ============================================================
# 6. DEVOPS-STYLE FUNCTION
# ============================================================

def check_server(status):
    # The function checks the server status and returns
    # an appropriate result.
    if status == "online":
        return "Server is healthy"
    else:
        return "Server is down"


condition = check_server("online")
print(condition)


# ============================================================
# 7. DEFAULT PARAMETERS
# ============================================================

def connect_server(server="localhost"):
    # "localhost" is the default value.
    # It is used if the caller doesn't provide a server.
    print(f"Connecting to {server}")


connect_server()
connect_server("web01")


# ============================================================
# 8. REQUIRED + DEFAULT PARAMETERS
# ============================================================

def server_status(server_name, status="online"):
    # server_name is required.
    # status has a default value of "online".
    print(f"{server_name} is {status}")


server_status("web01", "offline")
server_status("web01")


# ============================================================
# 9. POSITIONAL VS KEYWORD ARGUMENTS
# ============================================================

def deploy_app(server, app, version):
    print(f"Deploying {app} {version} to {server}")


# Keyword arguments allow us to specify which parameter
# each value belongs to.
deploy_app(
    version="2.1",
    app="api",
    server="web01"
)


# ============================================================
# 10. *args
# ============================================================

def show_servers(*servers):
    # *args allows the function to accept any number
    # of positional arguments.
    #
    # Inside the function, args is stored as a tuple.
    print(f"Showing servers: {servers}")


show_servers("web01", "web02", "web03")


# We can loop through the values inside *args.

def show_servers(*servers):
    # Each server is one item from the tuple.
    for server in servers:
        print(f"Checking {server}")


show_servers("web01", "web02", "web03")


# ============================================================
# 11. **kwargs
# ============================================================

def server_info(**details):
    # **kwargs allows the function to accept any number
    # of keyword arguments.
    #
    # Inside the function, kwargs is stored as a dictionary.
    print(details)


server_info(
    name="web01",
    status="online",
    environment="production"
)


# ============================================================
# 12. ACCESSING **kwargs VALUES
# ============================================================

def server_info(**details):
    # Dictionary keys can be used to access individual values.
    print(f"Server: {details['name']}")
    print(f"Status: {details['status']}")
    print(f"Environment: {details['environment']}")


server_info(
    name="db01",
    status="offline",
    environment="production"
)


# ============================================================
# 13. **kwargs + DECISION MAKING
# ============================================================

def deploy_server(**detail):
    print(f"Server: {detail['name']}")
    print(f"Environment: {detail['environment']}")
    print(f"Version: {detail['version']}")

    # We can use a value from the dictionary in a condition.
    if detail["status"] == "online":
        print("Deployment can proceed")
    else:
        print("Deployment blocked")


deploy_server(
    name="web02",
    status="online",
    environment="staging",
    version="2.4"
)


# ============================================================
# 14. .get()
# ============================================================

def check_server(**details):
    # .get() safely retrieves a dictionary value.
    #
    # If the key doesn't exist, the default value is used
    # instead of causing a KeyError.
    print(f"Server: {details.get('name', 'unknown')}")
    print(f"Status: {details.get('status', 'offline')}")
    print(f"Environment: {details.get('environment', 'none')}")


check_server(
    name="web01",
    status="online",
    environment="production"
)


# IMPORTANT:
#
# details["name"]
# -> causes a KeyError if "name" doesn't exist.
#
# details.get("name", "unknown")
# -> returns "unknown" if "name" doesn't exist.


# ============================================================
# 15. VARIABLE SCOPE
# ============================================================

name = "Bob"


def greet():
    # This is a LOCAL variable.
    # It only exists inside this function.
    name = "Lyrix"
    print(name)


greet()

# This uses the GLOBAL variable because the local variable
# only exists inside greet().
print(name)


# ============================================================
# 16. SAME VARIABLE NAME, DIFFERENT SCOPE
# ============================================================

server = "web01"


def check_server():
    # This server variable is LOCAL to the function.
    server = "db01"
    print(f"Inside: {server}")


check_server()

# This is still the GLOBAL server variable.
print(f"Outside: {server}")


# ============================================================
# 17. USING A GLOBAL VARIABLE
# ============================================================

server = "web01"


def change_server():
    # Without 'global', this would create a new local variable.
    #
    # 'global' tells Python that we want to modify the
    # variable that exists outside the function.
    global server
    server = "db01"


change_server()

print(server)


# IMPORTANT:
#
# Avoid using global variables unnecessarily.
#
# Usually it is cleaner to pass data into a function
# using parameters and return the result.


# ============================================================
# 18. FUNCTIONS CALLING OTHER FUNCTIONS
# ============================================================

def get_status():
    return "online"


def check_server():
    # This function calls another function.
    status = get_status()

    if status == "online":
        return "Server is healthy"
    else:
        return "Server is down"


result = check_server()

# Only this result is printed.
# return itself does NOT display anything.
print(result)


# ============================================================
# 19. FUNCTIONS CALLING OTHER FUNCTIONS + PARAMETERS
# ============================================================

def get_server_status(server):
    if server == "web01":
        return "online"
    else:
        return "offline"


def check_server(server):
    # Get the status from another function.
    status = get_server_status(server)

    if status == "online":
        return f"{server} is healthy"
    else:
        return f"{server} is down"


result = check_server("web01")
print(result)


# ============================================================
# 20. MULTIPLE RETURN VALUES
# ============================================================

def get_server_info():
    # Python can return multiple values.
    return "db01", "offline"


# The returned values can be unpacked into separate variables.
server, status = get_server_info()

print(server)
print(status)


# Output:
#
# db01
# offline


# ============================================================
# 21. DOCSTRINGS
# ============================================================

def check_server(server):
    """
    Check whether a server is online.
    """

    if server == "web01":
        return "online"

    return "offline"


# A docstring documents what the function does.
#
# Comments:
# -> Explain code to developers.
#
# Docstrings:
# -> Document functions, classes and modules.


# ============================================================
# 22. GOOD FUNCTION DESIGN
# ============================================================

# A good function should normally have one clear job.
#
# GOOD:
#
# get_server_status()
#     -> gets a server's status
#
# check_server()
#     -> checks whether the server is healthy
#
# deploy_server()
#     -> handles deployment
#
#
# Avoid giant functions that try to do everything.
#
# Also prefer passing information into functions rather than
# relying on unnecessary global variables.


# ============================================================
# FUNCTION RULES TO REMEMBER
# ============================================================

# 1. def creates a function.
#
# 2. Calling the function runs it.
#
# 3. Parameters receive information.
#
# 4. Arguments are the actual values passed in.
#
# 5. print() displays something.
#
# 6. return sends a value back.
#
# 7. Default parameters provide a value if none is supplied.
#
# 8. *args accepts multiple positional arguments.
#    -> stored as a tuple.
#
# 9. **kwargs accepts multiple keyword arguments.
#    -> stored as a dictionary.
#
# 10. .get() safely retrieves dictionary values.
#
# 11. Local variables exist inside their function.
#
# 12. Global variables exist outside functions.
#
# 13. global allows a function to modify a global variable,
#     but it should generally be avoided when parameters/returns
#     can be used instead.
#
# 14. Functions can call other functions.
#
# 15. A function can return multiple values.
#
# 16. Docstrings document functions.
#
# 17. Keep functions focused on one clear job.
#
# ============================================================
```

That's the **full Functions reference in one code file**. Save it as something like **`func3.py`**.
