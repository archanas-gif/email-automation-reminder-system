import logging
import os



def setup_logging():
    """
    Configure application logging.
    """

    os.makedirs("logs", exist_ok=True)

    logging.basicConfig(
        filename="logs/email_logs.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    print("Logging configured successfully.")