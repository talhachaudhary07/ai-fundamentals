import logging

logging.basicConfig(
    filename="app.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.debug("This is debug")
logging.info("Program started")
logging.warning("This is warning")
logging.error("Something went wrong")
logging.critical("Very serious problem")

try:
    result = 10/0
except ZeroDivisionError:
    logging.exception("zero div error")
    raise


def divide(a: int, b: int) -> float:
    logging.debug(f"Dividing {a} by {b}")

    try:
        result = a / b
    except ZeroDivisionError:
        logging.exception("Cannot divide by zero")
        raise
    else:
        logging.info(f"Division successful: {result}")
        return result


divide(10, 2)
divide(10, 0)
