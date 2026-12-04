import logging
import sys

from util import setup

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def parse_input(data: list) -> list:
    return data


def part_1(data: list):
    return 0


def part_2(data: list):
    return 0


if __name__ == "__main__":
    data = setup(sys.argv, logger)
    data = parse_input(data)
    logger.info(f"part 1: {part_1(data)}")
    logger.info(f"part 2: {part_2(data)}")