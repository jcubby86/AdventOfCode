import logging
import sys

from util import setup

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def parse_input(data: list) -> list:
    return data


def part_1(data: list):
    height = len(data)
    width = len(data[0])
    squares = 0

    for r in range(height):
        for c in range(width):
            for size in range(1, min(height - r, width - c)):
                if data[r][c] == '#' and data[r + size][c] == '#' and data[r][c+size] == '#' and data[r+size][c+size] == '#':
                    squares += 1

    return squares


def part_2(data: list):
    height = len(data)
    width = len(data[0])
    squares = set()

    for r1 in range(height):
      for c1 in range(width):
        for r2 in range(height):
          for c2 in range(c1 + 1, width):
            rise = r2 - r1
            run = c2 - c1

            r3 = r1 + run
            c3 = c1 - rise

            r4 = r3 + rise
            c4 = c3 + run

            if r3 >= height or r4 >= height or c3 < 0 or c4 >= width:
               continue

            if data[r1][c1] == '#' and data[r2][c2] == '#' and data[r3][c3] == '#' and data[r4][c4] == '#':
                points = sorted([(r1,c1), (r2,c2), (r3,c3), (r4,c4)], key = lambda tup: (tup[0]*1000) + tup[1])
                squares.add(tuple(points))
                    

    return len(squares)


if __name__ == "__main__":
    data = setup(sys.argv, logger)
    data = parse_input(data)
    logger.info(f"part 1: {part_1(data)}")
    logger.info(f"part 2: {part_2(data)}")