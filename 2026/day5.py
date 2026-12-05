import logging
import sys
from collections import deque 

from util import setup

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def parse_input(data: list) -> list:
    return data[0].split(' ')

def press(current: str, button: str) -> str:
    if button == '[bksp]':
        return '0' if len(current) == 1 else current[:-1]
    elif button == '[oct]':
      return oct(int(current))[2:]
    elif button.find('->') > 0:
        return current.replace(button[1], button[4], -1)
    elif button.find('/') > 0:
        return str(int(current) // int(button[2]))
    elif button.find('*') > 0:
        return str(int(current) * int(button[2]))
    else:
        return button[1] if current == '0' else current + button[1]

def part_1(data: list):
    memo = {}

    def compute(current, remaining_presses):
        if remaining_presses == 0:
            if current not in memo:
                memo[current] = 0
            return
        if current in memo and remaining_presses <= memo[current]:
            return
        memo[current] = remaining_presses

        for b in data:
            n = press(current, b)
            compute(n, remaining_presses - 1)

    compute('0', 3)

    # print(memo)
    return sum([int(k) for k in memo])


def part_2(data: list):
    memo = set()
    queue = deque()
    queue.append('0')

    while len(queue) > 0:
        current = queue.popleft()
        memo.add(current)

        for b in data:
            n = press(current, b)
            if len(n) <= 4 and n not in memo:
                queue.append(n)

    return sum([int(k) for k in memo])


if __name__ == "__main__":
    data = setup(sys.argv, logger)
    data = parse_input(data)
    logger.info(f"part 1: {part_1(data)}")
    logger.info(f"part 2: {part_2(data)}")