import logging
import sys

from util import setup

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def compute(l):
    for possible_length in range(1, len(l) + 1):
        works = True
        tests = {}
        for i, c in enumerate(l):
            if c == '?': continue
            t = i % possible_length
            if tests.get(t, c) != c:
                works = False
                break
            tests[t] = c

        if works:
          logger.debug(f"{l}: {possible_length}")
          return possible_length


def part_1(data: list):
    min_instructions = 0
    for l in data:
        min_instructions += compute(l)
    return min_instructions
            

def part_2(data: list):
    l = ''.join(data)
    return compute(l)


if __name__ == "__main__":
    data = setup(sys.argv, logger)
    logger.info(f"part 1: {part_1(data)}")
    logger.info(f"part 2: {part_2(data)}")