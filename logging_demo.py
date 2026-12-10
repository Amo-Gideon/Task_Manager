import logging

logging.basicConfig(
    level=logging.DEBUG,
    format = "%(asctime)s - %(levelname)s - %(message)s"
)

logging.debug("Application is starting")
logging.info("Task was created")
logging.warning("Task was not found")
logging.error("Take execution failed")
logging.critical("Application cannot continue")