# ============================================================
# JSON REFERENCE
# ============================================================

import json                              # Imports Python's built-in JSON module


# ============================================================
# 1. READING JSON
# ============================================================

with open("server.json") as file:        # Opens the JSON file
    server = json.load(file)             # Converts JSON → Python dictionary

print(server["name"])                    # Gets the value stored under "name"
print(server["status"])                  # Gets the value stored under "status"


# ============================================================
# 2. READING + USING JSON DATA
# ============================================================

status = server["status"]                # Stores the status value

if status == "online":                   # Checks whether the server is online
    print("Server is healthy")           # Runs if status is online
else:                                    # Runs if status is not online
    print("Server is down")              # Runs if server is not online


# ============================================================
# 3. NESTED JSON
# ============================================================

# Example:
#
# {
#     "server1": {
#         "name": "web01",
#         "status": "online"
#     }
# }


name = server["server1"]["name"]         # Gets server1 → name
status = server["server1"]["status"]     # Gets server1 → status

print(name)                              # Prints the server name
print(status)                            # Prints the server status


# ============================================================
# 4. MODIFYING JSON
# ============================================================

server["status"] = "offline"             # Changes the status value

with open("server.json", "w") as file:   # Opens the JSON file in write mode
    json.dump(server, file, indent=4)    # Converts Python → JSON and saves it


# ============================================================
# 5. ADDING DATA TO JSON
# ============================================================

server["environment"] = "production"     # Adds a new key and value

with open("server.json", "w") as file:   # Opens the file for writing
    json.dump(server, file, indent=4)    # Saves the updated data


# ============================================================
# 6. JSON WITH MULTIPLE SERVERS
# ============================================================

# Example:
#
# [
#     {
#         "name": "web01",
#         "status": "online"
#     },
#     {
#         "name": "web02",
#         "status": "offline"
#     }
# ]


with open("servers.json") as file:       # Opens the JSON file
    servers = json.load(file)            # Converts JSON → Python list

for server in servers:                  # Loops through each server
    print(server["name"])               # Gets the current server's name
    print(server["status"])             # Gets the current server's status


# ============================================================
# THE TWO MOST IMPORTANT JSON FUNCTIONS
# ============================================================

# json.load()
# JSON file → Python

# json.dump()
# Python → JSON file


# ============================================================
# QUICK MEMORY
# ============================================================

# LOAD  = bring JSON into Python
# DUMP  = save Python data as JSON
#
# server["name"] = access a value
# server["name"] = "new value" = change a value
# server["new_key"] = "value" = add data