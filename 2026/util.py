import logging
import os
import re
import sys

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def read_lines(fileName: str) -> list:
    with open(fileName, "r") as f:
        return [x.strip() for x in f]
    return []

def read_comma_separated(fileName: str) -> list:
    with open(fileName, "r") as f:
        return [x.strip() for x in f.read().split(",")]
    return []

def parse_args(args: list):
    verbose = False
    test = False
    for arg in args[1:]:
        if arg in ["-v", "--verbose"]:
            verbose = True
        elif arg in ["-t", "--test"]:
            test = True
    return verbose, test

def track_time(func):
    import time
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        logger.info(f"Function {func.__name__} took {end - start:.6f} seconds")
        return result
    return wrapper

def parse_day(file):
    match = re.search(r"day(\d+).py", file)
    return match.group(1)

def get_filename(day, test=False):
    if test:
      return f"inputs/test{day}.txt"
    else:
      return f"inputs/input{day}.txt"
    
def setup(args, logger=None):
  day = parse_day(args[0])
  verbose, test = parse_args(args)
  filename = get_filename(day, test)
  if not os.path.exists(filename):
    print(f"'{filename}' does not exist")
    sys.exit(1)
  data = read_lines(filename)

  if logger is not None and verbose:
    logger.setLevel(logging.DEBUG)

  return data