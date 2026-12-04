import logging
import sys

from util import setup

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


waypoints = list("roygbv")

def part_1(data: str):
    for l in data:
      current = 'r'
      distance = 0

      for n in l:
        if n == current:
          step = 6
        else:
          step = (waypoints.index(n) - waypoints.index(current)) % 6

        logger.debug(step)
        distance += step
        current = n

      logger.info(f"Part 1: {l[0:min(len(l), 20)]} -> {distance}")


def part_2(data: str):
    reversed = [waypoints[i] for i in range(0, -6, -1)]
    for l in data:
      l = ''.join(sorted(list(l), key=lambda x: reversed.index(x)))
      current = 'r'
      distance = 0

      for n in l:
        if n == current:
          step = 6
        else:
          step = (waypoints.index(n) - waypoints.index(current)) % 6

        logger.debug(step)
        distance += step
        current = n

      logger.info(f"Part 2: {l[0:min(len(l), 20)]} -> {distance}")


if __name__ == "__main__":
    data = setup(sys.argv, logger)
    part_1(data)
    part_2(data)