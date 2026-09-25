# ============================================================
# ENVIRONMENT VARIABLES REFERENCE
# ============================================================

import os                              # Imports the os module


# ============================================================
# 1. READING AN ENVIRONMENT VARIABLE
# ============================================================

username = os.getenv("USERNAME")       # Reads the USERNAME environment variable

print(username)                        # Prints the value


# ============================================================
# 2. SETTING AN ENVIRONMENT VARIABLE
# ============================================================

os.environ["APP_ENV"] = "production"   # Sets APP_ENV to production

environment = os.getenv("APP_ENV")     # Reads APP_ENV back

print(environment)                     # Prints production


# ============================================================
# 3. DEFAULT VALUE
# ============================================================

environment = os.getenv(
    "APP_ENV",                         # Name/key of the variable
    "development"                      # Default if APP_ENV doesn't exist
)

print(environment)                     # Prints the environment value


# ============================================================
# 4. CHECKING IF A VARIABLE EXISTS
# ============================================================

database_url = os.getenv("DATABASE_URL")   # Tries to read DATABASE_URL

if database_url:                            # Checks whether a value was found
    print(f"Database: {database_url}")      # Uses the value
else:                                       # Runs if no value was found
    print("Database URL not configured")    # Handles missing configuration


# ============================================================
# 5. THE KEY → VALUE IDEA
# ============================================================

# Environment variable:
#
# APP_ENV = production
#
# APP_ENV    = key/name
# production = value
#
# os.getenv("APP_ENV")
# means:
# "Give me the value stored under APP_ENV."


# ============================================================
# 6. READ VS SET
# ============================================================

# READ:
environment = os.getenv("APP_ENV")          # Gets the value

# SET:
os.environ["APP_ENV"] = "production"        # Creates/changes the value


# ============================================================
# 7. ENVIRONMENT VARIABLES PROVIDED OUTSIDE PYTHON
# ============================================================

# PowerShell example:
#
# $env:APP_ENV="production"
#
# Python can then read it with:
#
# os.getenv("APP_ENV")


# ============================================================
# QUICK MEMORY
# ============================================================

# os.getenv("NAME")
# = READ an environment variable
#
# os.getenv("NAME", "default")
# = READ it, or use a default if it doesn't exist
#
# os.environ["NAME"] = "value"
# = SET an environment variable
#
# Environment variables are commonly used for:
# - configuration
# - API keys
# - database URLs
# - application environments
# - cloud configuration
#
# Don't hard-code real secrets/passwords directly into your code.