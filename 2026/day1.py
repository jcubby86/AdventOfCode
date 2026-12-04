import logging
import sys
from functools import reduce

from util import setup

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def parse_input(data: list) -> list:
    return [int(x) for x in data]


def part_1(data: list):
    counts = {}
    for d in data:
      if d in counts:
        counts[d] += 1
      else:
        counts[d] = 1

    s = sorted([(d, counts[d]) for d in counts], key=lambda x: -x[1])

    return reduce(lambda result, tup: result * tup[0], s[0:3], 1)


def part_2(data: list):
    counts = {}
    for d in data:
      if d in counts:
        counts[d] += 1
      else:
        counts[d] = 1

    s = sorted([(d, counts[d]) for d in counts], key=lambda x: x[1])

    return reduce(lambda result, tup: result * tup[0], s[0:3], 1)


if __name__ == "__main__":
    data = setup(sys.argv, logger)
    data = parse_input(data)
    logger.info(f"part 1: {part_1(data)}")
    logger.info(f"part 2: {part_2(data)}")