import heapq
import logging
import math
import sys
from collections import defaultdict

from util import setup

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def parse_input(data: list) -> list:
    l = [x.split('-') for x in data]
    return {int(x[0]): list(map(int, x[1].split(','))) for x in l}


def dijkstra(graph, src) -> dict:
    visited = set()
    heap: list = []
    distances: dict[tuple, int | float] = defaultdict(lambda: math.inf)

    distances[src] = 0
    heapq.heappush(heap, (0, src))
    while len(heap) > 0:
        _dist, current = heapq.heappop(heap)
        if current in visited:
            continue
        visited.add(current)
        for neighbor in graph[current]:
            tentative_distance = distances[current] + 1
            distances[neighbor] = min(distances[neighbor], tentative_distance)
            heapq.heappush(heap, (distances[neighbor], neighbor))

    return distances


def part_1(data: list):
    graph = {k: set(data[k]) for k in data}
    keys = list(graph.keys())
    
    for p in keys:
      for c in graph[p]:
        if c in graph:
          graph[c].add(p)
        else:
          graph[c] = {p}

    corners = [k for k in graph if len(graph[k]) == 2]
    corner_distances = [dijkstra(graph, c) for c in corners]

    for k in corner_distances[0]:
      dist_from_corner = [corner_distances[i][k] for i in range(4)]
      if all(x == dist_from_corner[0] for x in dist_from_corner[1:]):
         return k

    return 0


def part_2(data: list):
    graph = {k: set(data[k]) for k in data}
    keys = list(graph.keys())
    
    for p in keys:
      for c in graph[p]:
        if c in graph:
          graph[c].add(p)
        else:
          graph[c] = {p}

    # dist = dijkstra(graph, 7)
    # coords = {1:(11,20), 2:(10,22), 3:(12,20)}

    dist = dijkstra(graph, 2026)
    coords = {1:(47,30), 2:(29,59), 3:(56,35)}
    solutions = set()
    logger.info([dist[i] for i in coords])

    for x1 in range(100):
       for y1 in range(100):
          match = True
          logger.debug(f"x1: {x1}, y1: {y1}")
          for i in [1,2,3]:
              x2, y2 = coords[i]
              logger.debug(f"x2: {x2}, y2: {y2}, dist: {dist[i]}")
              if abs(x2-x1) + abs(y2-y1) != dist[i]:
                  match = False
                  break
          if match:
              solutions.add((x1, y1))
    
    return solutions


if __name__ == "__main__":
    data = setup(sys.argv, logger)
    data = parse_input(data)
    logger.info(f"part 1: {part_1(data)}")
    logger.info(f"part 2: {part_2(data)}")