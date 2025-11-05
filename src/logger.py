# src/logger.py
import os
from datetime import datetime


class ETLLogger:
    def __init__(self, log_file="logs/etl_log.txt"):
        self.log_file = log_file
        self._ensure_log_directory()

    def _ensure_log_directory(self):
        """Create logs directory if it doesn't exist"""
        log_dir = os.path.dirname(self.log_file)
        if log_dir and not os.path.exists(log_dir):
            os.makedirs(log_dir)

    def log(self, message, level="INFO"):
        """Log message with timestamp and level"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_message = f"[{timestamp}] {level}: {message}"

        # Print to console
        print(log_message)

        # Write to log file
        try:
            with open(self.log_file, "a", encoding="utf-8") as log_file:
                log_file.write(log_message + "\n")
        except Exception as e:
            print(f"Failed to write to log file: {e}")


# Create a global logger instance
logger = ETLLogger()
