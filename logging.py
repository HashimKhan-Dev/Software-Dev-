# ============================================================
# PYTHON LOGGING REFERENCE
# ============================================================

# logging is used to record what an application is doing.
# Think of it as an automatic log book that can be checked later.

import logging


# ============================================================
# 1. BASIC LOGGING TO THE TERMINAL
# ============================================================

# basicConfig() sets up how logging should behave.
# INFO means INFO, WARNING, ERROR and CRITICAL messages are shown.
logging.basicConfig(level=logging.INFO)

# INFO = normal application activity
logging.info("Script started")

# WARNING = something needs attention
logging.warning("CPU usage too high")

# ERROR = something went wrong
logging.error("Server connection failed")

# CRITICAL = serious failure
logging.critical("Application cannot continue")


# ============================================================
# 2. LOGGING TO A FILE
# ============================================================

# filename tells Python where to save the log messages.
# Python will create app.log if it does not already exist.
#
# NOTE:
# basicConfig() normally only needs to be configured once
# in a real script. The examples below are separate examples
# showing different ways to configure logging.

# logging.basicConfig(
#     filename="app.log",
#     level=logging.INFO
# )

# logging.info("Application started")
# logging.info("Checking configuration")
# logging.warning("Configuration missing")
# logging.error("Application failed")


# ============================================================
# 3. LOGGING WITH TIMESTAMPS
# ============================================================

# asctime adds the date and time to each log entry.
# levelname shows INFO, WARNING, ERROR, etc.
# message is the actual message we wrote.

# logging.basicConfig(
#     filename="app.log",
#     level=logging.INFO,
#     format="%(asctime)s - %(levelname)s - %(message)s"
# )

# Example output:
# 2026-09-23 16:40:12 - INFO - Application started
# 2026-09-23 16:40:13 - WARNING - CPU usage high
# 2026-09-23 16:40:14 - ERROR - Configuration missing


# ============================================================
# 4. LOGGING + ERROR HANDLING
# ============================================================

# Logging becomes especially useful when combined with
# try/except because we can record errors for investigation.

def check_config():
    try:
        # Try to open the configuration file.
        with open("config.txt") as file:

            # Read the configuration.
            data = file.read()

            # Record that the operation worked.
            logging.info("Configuration file loaded")

            return data

    except FileNotFoundError:
        # Record the error instead of only printing it.
        logging.error("Configuration file not found")

        return None


# ============================================================
# 5. LOGGING LEVELS
# ============================================================

# DEBUG
# Detailed information mainly used while troubleshooting.

# INFO
# Normal events showing that the application is working.

# WARNING
# Something unexpected or potentially problematic happened.

# ERROR
# Something failed, but the application may still continue.

# CRITICAL
# A serious failure that may prevent the application continuing.


# ============================================================
# 6. PRACTICAL DEVOPS EXAMPLE
# ============================================================

# A common pattern is:
#
# Application
#      ↓
# Something happens
#      ↓
# logging records it
#      ↓
# log file / logging system
#      ↓
# Engineer investigates if necessary

# Example:

def check_server(cpu_usage):
    logging.info("Checking server")

    if cpu_usage > 80:
        logging.warning("CPU usage too high")

    else:
        logging.info("CPU usage normal")


# ============================================================
# 7. QUICK MEMORY
# ============================================================

# logging.info("message")
#     → normal event

# logging.warning("message")
#     → something needs attention

# logging.error("message")
#     → something failed

# logging.critical("message")
#     → serious failure

# logging.basicConfig(
#     filename="app.log",
#     level=logging.INFO
# )
#     → save logs to app.log

# logging.basicConfig(
#     filename="app.log",
#     level=logging.INFO,
#     format="%(asctime)s - %(levelname)s - %(message)s"
# )
#     → save useful timestamps + log levels + messages

# Logging is useful because it records what happened so
# developers/DevOps engineers can investigate problems later.