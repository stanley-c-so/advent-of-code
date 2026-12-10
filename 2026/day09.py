"""

--- Day 9: Peaceful Parlor ---

The Elves don't actually need a shipment of anything from this ice cream parlor. They just wanted to stop for ice cream.

You all head inside and start to order when the staff there politely inform you that their soft serve machine is currently broken. Seeing the look of dismay on the Elves' faces, you sigh and ask for a screwdriver.

The inside of the machine is a tangled mess of wires. You locate the mainboard and discover that something has damaged most of the traces! The side with all the components seems fine, so you make a quick sketch of the damaged side (your puzzle input).

The mainboard uses an unusual design; everything is aligned to a grid. Each position on the grid contains one of the following tiles:

# is an obstruction; no traces can pass through this tile.
. is a damaged trace. A trace clearly was supposed to be here, but you can't tell what shape it needs to be.
| is a vertical trace. It connects to the tiles above and below it.
- is a horizontal trace. It connects to its left and right.
The last four types of tiles are all corner-shaped traces:
F connects to the tile below it and the tile to the right.
7 connects to the tile below it and the tile to the left.
L connects to the tile above it and the tile to the right.
J connects to the tile above it and the tile to the left.

Every tile on this side of the mainboard is supposed to be either an obstruction or a trace; you just need to figure out what the damaged traces are supposed to be. Fortunately, if you can figure out the traces, the ice cream parlor has a PCB printer you can use to make a replacement mainboard.

You aren't sure why, but on this side of the mainboard, traces always seem to connect in exactly two directions. (There are no T-shaped junctions, for example.) With that knowledge, you should be able to work out what some of the damaged traces must be!

For example:

...#..
......
F...F.
L..7..
......
...#..

This mainboard has many damaged traces, but there are a few damaged traces that could only possibly be a single shape. For instance, the top left corner must be an F shape, since there is no trace above it or to its left:

F..#..
......
F...F.
L..7..
......
...#..

Similarly, the damaged trace just left of the topmost obstruction must be a 7 shape, since it can't connect to anything above it, nor can it connect to an obstruction:

F.7#..
......
F...F.
L..7..
......
...#..

Now, there is enough information to deduce the shape of the trace between those two: it must be a - shape, since there are already two adjacent traces connecting to it:

F-7#..
......
F...F.
L..7..
......
...#..

Continuing in this way, deduce the shape of as many of the damaged traces as you can. In this example, you would end up with this:

F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ

The Elves are worried about how long the new mainboard will take to print. Each trace requires a different number of microseconds to print:

| takes 2 microseconds to print.
- takes 3 microseconds to print.
F takes 5 microseconds to print.
7 takes 7 microseconds to print.
L takes 11 microseconds to print.
J takes 13 microseconds to print.

However, these are only the base print times; to find the actual print time of a tile, you need to multiply the base print time by the tile's position factor. The position factor starts at 1; it goes up by 1 for each tile between this tile and the top edge of the board, and it goes up by 1000 for each tile between this tile and the left edge of the board.

So, the print time of a tile in the top-left corner would be multiplied by a position factor of 1 (1 + 0 + 0), whereas the print time of a tile in the bottom-right corner of a board which is 26 tiles tall and 3 tiles wide would be multiplied by a position factor of 2026 (1 + 25 + 2000). (If that bottom-right tile were a J shape, it would take a total of 26338 microseconds (13 * 2026) to print that one trace.)

You can estimate how long the new mainboard will take to print by adding up the print time of all of the traces you know about so far. (Don't add any time for obstructions or for damaged traces that you can't deduce the shape of.) In the above example, counting the undamaged traces and the traces that you can deduce must be a specific shape, the total print time would be 290521 microseconds.

This tiny mainboard would take 50104 microseconds to print:

F-7
|#|
L-J

This larger mainboard has a lot of damaged traces:

..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........

After deducing the shapes of as many traces as possible, this resulting mainboard would take 1853455 microseconds to print:

F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J

Deduce the shapes of as many damaged traces as you can on the soft serve machine's mainboard. How many microseconds would it take to print a partially-repaired mainboard with as many traces as you can deduce?


--- Part Two ---

It still isn't clear where the remaining damaged traces need to go, so you analyze the components on the other side of the mainboard. After some careful scrutiny (and accidentally poking yourself at least once with a particularly sharp bit of wire), you determine that the machine will only function if every trace on the board forms a single connected circuit.

You'll need to deduce the shape of every damaged trace on the board so that all of the traces form a single giant closed loop. Consider again where the first example from above left off:

F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ

You can repair the rest of the damaged traces to make a single closed loop like this:

F-7#F7
L7|FJ|
FJLJFJ
L7F7L7
FJ|L7|
L-J#LJ

Printing the above mainboard would take 662985 microseconds.

The larger example mainboard from above can be repaired like this:

F7F-7F7F-7
|||FJ||L7|
||||FJL-J|
|LJLJF---J
L--7#L---7
F--JF-7F7|
|F7#L7||||
|||F7|LJLJ
|||||L---7
LJLJL----J

This larger mainboard would take 2663193 microseconds to print.

Figure out how to fully repair every damaged trace in the soft serve machine's mainboard. How many microseconds would it take to print?

"""

# LIBRARIES
import time
import pathlib
import os
from math import *
from functools import *
from sys import *
from collections import *
from queue import *

# MODULES
from _test import test

# OPTIONAL VARIABLES
DISPLAY_EXTRA_INFO = True
# DISPLAY_EXTRA_INFO = False

def trace_valid_path_through_grid(part, input_str, DEBUG = False, *args):

  # CONSTANTS

  DELTAS = (+1, 0), (-1, 0), (0, +1), (0, -1)
  
  TRACES = ("|", "-", "F", "7", "L", "J")

  CONNECT_FROM = {
    "|": { (-1, 0), (+1, 0) },
    "-": { (0, -1), (0, +1) },
    "F": { (+1, 0), (0, +1) },
    "7": { (+1, 0), (0, -1) },
    "L": { (-1, 0), (0, +1) },
    "J": { (-1, 0), (0, -1) },
  }

  CONNECT_TO = {
    (-1, 0): { "|", "F", "7" },
    (+1, 0): { "|", "L", "J" },
    (0, -1): { "-", "F", "L" },
    (0, +1): { "-", "7", "J" },
  }
  

  # PARSE INPUT DATA

  GRID = [ [ c for c in row ] for row in input_str.split('\n') ]

  H, W = len(GRID), len(GRID[0])


  # DATA STRUCTURES

  DO_NOT_JOIN = {}                                                                    # for part 2 heuristic: keys are coordinates, vals are
                                                                                      # neighboring coordinates that we deduce the key coords
                                                                                      # cannot connect to. used in eliminating candidates for unknown
                                                                                      # traces at those coords.


  # UTILITY AND HELPER FUNCTIONS

  def draw_grid():
    MAP = {
      "F": "┌",
      "7": "┐",
      "L": "└",
      "J": "┘",
      "-": "─",
      "|": "|",
      "#": "#",
      ".": ".",
    }
    for row in GRID:
      mapped_row = [ MAP[c] for c in row ]
      print("".join(mapped_row))
    print("")


  def count_dots():                                                                   # count dots in current state of GRID
      dots = 0
      for r in range(H):
        for c in range(W):
          if GRID[r][c] == ".":
            dots += 1
      return dots


  def find_candidates(r, c):                                                          # given a coord and the given state of GRID, return list of candidates

    assert GRID[r][c] == ".", f"GRID[{r}][{c}] IS {GRID[r][c]} INSTEAD OF A DOT!"
    
    candidates = set(TRACES)                                                          # start with all traces as candidates

    for (dr, dc) in DELTAS:

      nr, nc = r + dr, c + dc
      in_bounds = 0 <= nr < H and 0 <= nc < W
      dir_candidates = None                                                           # what are the candidates, given each direction in which you check
      
      if in_bounds and GRID[nr][nc] == ".":                                           # if neighbor is dot, and there is a DO_NOT_JOIN relationship...
        dir_candidates = set(TRACES)
        if (r, c) in DO_NOT_JOIN and (nr, nc) in DO_NOT_JOIN[(r, c)]:
          for trace in CONNECT_TO[(-dr, -dc)]:                                        # ...then we can eliminate from the full set
            dir_candidates.discard(trace)

      else:                                                                           # if neighbor is not dot, then we can add candidates to an empty set
        dir_candidates = set()
        for candidate in TRACES:
          if in_bounds and GRID[nr][nc] in CONNECT_TO[(dr, dc)]:                      # if neighbor requires that we connect to it...
            if (dr, dc) in CONNECT_FROM[candidate]:                                   # ...then we must connect to it
              dir_candidates.add(candidate)
          else:                                                                       # if neighbor forbids us from connecting to it...
            if (dr, dc) not in CONNECT_FROM[candidate]:                               # ...then we must avoid connecting to it
              dir_candidates.add(candidate)

      candidates &= dir_candidates                                                    # eliminate non-candidates from the cumulative set

    return list(candidates)


  def solve_from_current_state():                                                     # check the frontier of known traces and try to make progress

    stack = []                                                                        # init as list of all known traces
    num_dots_initial = count_dots()

    for r in range(H):
      for c in range(W):
        if GRID[r][c] == ".":                                                         # if dot has 1 candidate, we can deduce it immediately...
          candidates = find_candidates(r, c)
          if len(candidates) == 1:
            GRID[r][c] = candidates[0]                                                # ...set its trace...
            stack.append((r, c))                                                      # ...and add it to the list of known traces
        elif GRID[r][c] != "#":                                                       # of course, if a trace is already known, we also add to the list
          stack.append((r, c))

    while stack:                                                                      # list of newly discovered traces on previous run
      next_batch = set()
      while stack:
        (r, c) = stack.pop()
        for (dr, dc) in DELTAS:                                                       # check trace's neighbors...
          nr, nc = r + dr, c + dc
          if 0 <= nr < H and 0 <= nc < W and GRID[nr][nc] == ".":                     # ...and if the neighbor is a dot...
            candidates = find_candidates(nr, nc)
            if len(candidates) == 1:                                                  # ...but has only 1 candidate, we can deduce it again...
              GRID[nr][nc] = candidates[0]                                            # ...set its trace...
              next_batch.add((nr, nc))                                                # ...and add it to the next batch
      stack = list(next_batch)

    num_dots_final = count_dots()
    return num_dots_final < num_dots_initial                                          # return whether we made any progress on this call


  # ANALYZE

  TIME_AT_START = time.time()

  solve_from_current_state()                                                          # PART 1: DO A SOLVE FROM INITIAL STATE

  if DEBUG and DISPLAY_EXTRA_INFO:
    print("MAP AFTER INITIAL SOLVE FROM PART 1:")
    draw_grid()

  if part == 2:                                                                       # PART 2: THE ENTIRE THING MUST BE ONE CIRCUIT
                                                                                      # (THUS, WE CAN ACTUALLY DEDUCE THE ENTIRE THING)

    def apply_heuristic():

      # in the final arrangement, all traces will be connected together as one circuit, and thus they can be said to belong to one
      # circuit "group". but until we know that arrangement, we have instead many disjointed fragments.
      #
      # first, we look at the current state of GRID, and assign any unbroken circuit segments their own group id. going forward,
      # whenever you have a dot, you can check its neighbors to determine whether it *must* belong to a certain group. (it's possible
      # you don't know yet.) but if you do find that one connected neighbor belongs to a known group, then this trace must also belong
      # to that same group (since they're connected).
      #
      # so then whenever you have two adjacent dots (A and B), IF you can establish with the above that A belongs to some group_id,
      # AND B ALSO belongs to that same group_id, AND as long as you are currently aware of more than 1 group, then you know that in
      # the final arrangement, A and B CANNOT BE CONNECTED, because that would close off a circuit and prevent the whole diagram
      # from being only one group.

      # Step 1: assign group_ids to all traces. we must do this fresh every time, as we gain more knowledge, the groups may begin to merge.
      GROUP_BY_COORDS = {}
      group_id = 0
      for r in range(H):
        for c in range(W):
          if GRID[r][c] in { "#", "." } or (r, c) in GROUP_BY_COORDS: continue
          stack = [(r, c)]
          while stack:
            rr, cc = stack.pop()
            if GRID[rr][cc] in { "#", "." } or (rr, cc) in GROUP_BY_COORDS: continue
            GROUP_BY_COORDS[(rr, cc)] = group_id
            for (dr, dc) in CONNECT_FROM[GRID[rr][cc]]:
              stack.append((rr + dr, cc + dc))          
          group_id += 1

      # Step 2: find all the dots currently in the grid, and check if we can deduce group membership for any of them.
      dots = []
      for r in range(H):
        for c in range(W):
          if GRID[r][c] == ".":
            dots.append((r, c))                                                       # save a list of all dots
            for (dr, dc) in DELTAS:
              nr, nc = r + dr, c + dc
              if 0 <= nr < H and 0 <= nc < W and GRID[nr][nc] in CONNECT_TO[(dr, dc)]:    # if neighbor is a trace, it MUST belong to a group.
                GROUP_BY_COORDS[(r, c)] = GROUP_BY_COORDS[(nr, nc)]                       # since dot is connected, it must also belong to that group.


      # Step 3: if neighboring dots belong to the same group, do not join them.
      if len({ v for v in GROUP_BY_COORDS.values() }) > 1:                            # if we're all down to one group, then it's ok to join.
                                                                                      # it seems with our data we don't actually need this check.
                                                                                      # not sure why, but i'm not complaining.
        for (r, c) in dots:
          for (dr, dc) in DELTAS:
            nr, nc = r + dr, c + dc
            if (r, c) in GROUP_BY_COORDS \
            and (nr, nc) in GROUP_BY_COORDS \
            and GROUP_BY_COORDS[(r, c)] == GROUP_BY_COORDS[(nr, nc)]:                 # if two neighboring dots are known to be in the same group...
              if (r, c) not in DO_NOT_JOIN: DO_NOT_JOIN[(r, c)] = set()
              if (nr, nc) not in DO_NOT_JOIN: DO_NOT_JOIN[(nr, nc)] = set()
              DO_NOT_JOIN[(r, c)].add((nr, nc))                                       # ...do NOT join them
              DO_NOT_JOIN[(nr, nc)].add((r, c))


    if not DEBUG: print('RUNNING PART 2 ANALYSIS (PLEASE WAIT)...')

    num_heuristic_solves = 0
    while True:                                                                       # continuously apply heuristic and solve, until no more progress
      num_heuristic_solves += 1
      apply_heuristic()
      no_new_solves = not solve_from_current_state()

      print(f"MAP, AFTER {num_heuristic_solves} HEURISTIC SOLVES:")
      draw_grid()

      if no_new_solves: break

    # ORIGINALLY AT THIS POINT, I WOULD DO A BACKTRACK ALGORITHM TO GUESS THE REMAINING DOTS.
    # AT FIRST, THE BACKTRACK IS ALL I DID. THAT GETS PAST THE EXAMPLES IN PART 2, BUT I RAN IT FOR HOURS
    # ON THE REAL INPUT BEFORE GIVING UP AND FIGURING OUT THIS HEURISTIC. WITH THE HEURISTIC, IT SOLVES
    # THE WHOLE THING, SO NO MORE ANALYSIS IS NEEDED.

  if DISPLAY_EXTRA_INFO:
    print("FINAL GRID:")
    draw_grid()

  if not DEBUG: print(f"(RUN TOOK {(time.time() - TIME_AT_START)} SECS)")

  COST_REF = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
  }

  cost = 0
  for r in range(H):
    for c in range(W):
      id = GRID[r][c]
      if id in COST_REF:
        cost += COST_REF[id] * (1 + r + 1000*c)

  return cost


# TEST CASES

test_num = [1]
test_input = None
test_expected = None
func = trace_valid_path_through_grid
skipped_tests = set([ 4, 5, 6, 7 ])
skipped_tests = set([ 5, 6, 7 ])
skipped_tests = set([ 7 ])
skipped_tests = set([  ])
lowest_test = 0
highest_test = 0

FILENAME = pathlib.Path(__file__).name
FILENAME_SPLIT = FILENAME.split('.py')[0].split('day')
DAY_NUM = FILENAME_SPLIT[1] if len(FILENAME_SPLIT) > 1 else None
CURRENT_DIR = os.path.dirname(os.path.realpath(__file__))
INPUT_PATH = CURRENT_DIR + '\\' + (f"day{str(DAY_NUM).zfill(2)}-input.txt" if DAY_NUM else 'template-input.txt')
actual_input = open(INPUT_PATH, 'r').read()

sample_input = """...#..
......
F...F.
L..7..
......
...#.."""
sample_input2 = """F-7
|#|
L-J"""
sample_input3 = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""

sample_input4 = """F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ"""
sample_input5 = """F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J"""

# Test case 1
test_input = {
  'part': 1,
  'input_str': sample_input,
  'DEBUG': True,
}
test_expected = 290521
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 2
test_input = {
  'part': 1,
  'input_str': sample_input2,
  'DEBUG': True,
}
test_expected = 50104
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 3
test_input = {
  'part': 1,
  'input_str': sample_input3,
  'DEBUG': True,
}
test_expected = 1853455
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 4
test_input = {
  'part': 1,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = 7966856582
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 5
test_input = {
  'part': 2,
  'input_str': sample_input4,
  'DEBUG': True,
}
test_expected = 662985
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 6
test_input = {
  'part': 2,
  'input_str': sample_input5,
  'DEBUG': True,
}
test_expected = 2663193
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 7
test_input = {
  'part': 2,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = 8632973240
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)