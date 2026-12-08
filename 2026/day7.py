import logging
import sys
from collections import deque

from util import setup

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def parse_input(data: list) -> list:
    parsed = [parse_instruction(i) for i in data]
    return {p[0]: p[1:] for p in parsed}

def parse_instruction(i: str) -> str:
    if i.find('is at') > 0:
        key, numbers = i.split(' is at ')
        return [key, 'at', tuple(map(int, numbers.split(',')))]
    elif i.find('is between') > 0:
        key, others = i.split(' is between ')
        return [key, 'between', others.split(' and ')]
    else:
        key, rest = i.split(' is ')
        numbers, other = rest.split(' from ')
        return [key, other, tuple(map(lambda x: int(x.replace('+','')), numbers.split(',')))]


def between(p1, p2):
    x1, y1 = p1
    x2, y2 = p2

    return ((x1+x2)//2, (y1+y2)//2)
    

def part_1(data: list):
    graph = {}
    queue = deque()
    queue.append('SHOVEL')

    while len(queue) > 0:
        key = queue.popleft()
        if key in graph:
            continue
        instruction = data[key]
        logger.debug(key, instruction)

        if instruction[0] == 'at':
            graph[key] = instruction[1]
        elif instruction[0] == 'between':
            p1, p2 = instruction[1]
            if p1 in graph and p2 in graph:
                graph[key] = between(graph[p1], graph[p2])
            elif p1 in graph:
                queue.append(p2)
                queue.append(key)
            elif p2 in graph:
                queue.append(p1)
                queue.append
            else:           
                queue.append(p1)
                queue.append(p2)
                queue.append(key)
        else:
            p1 = instruction[0]
            if p1 in graph:
                x,y = graph[p1]
                dx, dy = instruction[1]
                graph[key] = (x+dx, y+dy)
            else:
                queue.append(p1)
                queue.append(key)
          
    logger.debug(graph)
    return graph


def part_2(graph):
    r = graph['RHTC']
    q = graph['QNCRK']

    x1,y1 = r
    x2,y2 = q
    dx = x2-x1
    dy = y2-y1

    return (x1 + dx, y1 + dy)


if __name__ == "__main__":
    data = setup(sys.argv, logger)
    data = parse_input(data)
    graph = part_1(data)
    logger.info(f"part 1: {graph['SHOVEL']}")
    # logger.info(f"part 2: {graph['WFFG']}")