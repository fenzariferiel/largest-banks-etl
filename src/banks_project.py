"""ETL pipeline for the largest banks data."""

from datetime import datetime


def log_progress(message):
    """Log a timestamped message to code_log.txt and print it."""
    timestamp_format = "%Y-%m-%d %H:%M:%S"
    now = datetime.now()
    timestamp = now.strftime(timestamp_format)

    with open("code_log.txt", "a", encoding="utf-8") as f:
        f.write(timestamp + " : " + message + "\n")

    print(timestamp + " : " + message)


log_progress("Starting the banks project script...")
