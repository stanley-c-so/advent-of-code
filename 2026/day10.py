"""

--- Day 10: Icy Expanse ---

The train comes to rest alongside a large frozen lake. The thick layer of ice makes the lakebed an ideal location for harvesting time crystals, which are absolutely critical for... actually, nobody seems to know what they're for. But you apparently need a lot of them.

The time crystals are harvested by groups of robots; to prevent interference, each group of robots is isolated from the others. Before time crystals can be safely collected from a particular group of robots, all of the robots need to be simultaneously safe in specially-shielded shelters.

Each robot's area is mildly labyrinthian; after hearing stories of your adventures on Neptune, the Elves have asked if you can help navigate the robots to safety. They would like to minimize the amount of time that the delicate harvesting operations are disrupted.

Fortunately, the Elves already have a complete map of the region managed by each group of robots (your puzzle input). Regions are separated by blank lines; each region consists of paths (.), crystals (#), robots (@), and shelters (S). (Robots are shown in their starting position; each robot starts on a path tile.) For example:

###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################

As many times as you need to, you can send any single robot an instruction to move up, down, left, or right. For each region, you need to determine the fewest instructions required to move all robots onto a shelter. Robots may only occupy paths or shelters; they will never move onto crystals, as doing so would disrupt them. Two robots may not simultaneously occupy the same path or shelter.

Consider the first region in the above example:

###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

This region contains three robots and three shelters. The fewest instructions required to place all three robots in separate shelters is 28; one way to do this is:

The leftmost robot can move to a shelter in 8 instructions: DDDDRRRR
The middle robot can move to a shelter in 8 instructions: RRRRDDDD
The last robot can move to a shelter in 12 instructions: DDDDRRUURRDD

The second region contains four robots. The fewest instructions required to place all four robots in shelters is 36.

The third region contains three robots. The fewest instructions required to place all three robots in shelters is 48.

Due to issues with signal interference, the Elves need to know what you get if you multiply together the minimum instructions required for each region. In this example, this product is 28 * 36 * 48 = 48384.

For each region, determine the minimum number of instructions required to move every robot in that region into its own shelter. What do you get if you multiply these values together?


--- Part Two ---

Unfortunately, transmitting the instruction sequences you've proposed would generate too much interference and risk destabilizing the time crystals.

There is an alternative that could reduce the amount of transmitted data, but it's experimental and harder to use: broadcast mode.

In broadcast mode, you can no longer send instructions to a single robot. Instead, you can only send an instruction to all robots in a group. So, if you send a group an instruction to move right, every robot in the group will move right if it is able to do so (and will otherwise do nothing).

For each group, you need to find the minimum number of instructions required so that every robot is in a shelter at the same time. Robots don't all need to enter the shelter at the same time; robots can wait in shelters while other robots in the group finish their journey. However, robots still follow instructions while in a shelter; if a robot is in a shelter but receives an instruction it can follow, it will leave the shelter, and will need to be instructed to return to it.

Using broadcast mode, the group of robots in the first region of the above example can be moved into shelters after only 21 instructions. One way to achieve this is via RRRRDLLLLDDDDRRUURRDD:

Initial state:
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 1 (right):
###################
#@#...#.@...#.@...#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 2 (right):
###################
#@#...#..@..#..@..#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 3 (right):
###################
#@#...#...@.#...@.#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 4 (right):
###################
#@#...#....@#....@#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 5 (down):
###################
#.#...#.....#....@#
#@#.#.#.###@#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 6 (left):
###################
#.#...#.....#...@.#
#@#.#.#.###@#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 7 (left):
###################
#.#...#.....#..@..#
#@#.#.#.###@#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 8 (left):
###################
#.#...#.....#.@...#
#@#.#.#.###@#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 9 (left):
###################
#.#...#.....#@....#
#@#.#.#.###@#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 10 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#@#####
#@..#.#.#.#@#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 11 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#@#...#
#@#####.#.#@#.#.#.#
#....S#...#S#...#S#
###################

After instruction 12 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#@#.#.#
#@...S#...#@#...#S#
###################

After instruction 13 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#@...S#...#@#@..#S#
###################

After instruction 14 (right):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#.@..S#...#@#.@.#S#
###################

After instruction 15 (right):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#..@.S#...#@#..@#S#
###################

After instruction 16 (up):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#@#.#@#.#
#..@.S#...#S#...#S#
###################

After instruction 17 (up):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#@#.#@..#
#.#####.#.#.#.#.#.#
#..@.S#...#S#...#S#
###################

After instruction 18 (right):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#@#.#.@.#
#.#####.#.#.#.#.#.#
#...@S#...#S#...#S#
###################

After instruction 19 (right):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#@#.#..@#
#.#####.#.#.#.#.#.#
#....@#...#S#...#S#
###################

After instruction 20 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#@#.#.#@#
#....@#...#S#...#S#
###################

After instruction 21 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....@#...#@#...#@#
###################

In the second region of the example, the fewest instructions required to place all four robots in shelters is 16; one way to do this is by broadcasting the instruction sequence DDRRRRDDLLDRDRRR.

In the third region of the example, the fewest instructions required to place all three robots in shelters is 34; one way to do this is by broadcasting the instruction sequence RRRLDLLDDDDRRDDRRRRUULLLUURRRRDDDD.

Using broadcast mode, for each region, determine the minimum number of instructions required to move every robot in that region into its own shelter. What do you get if you multiply these values together?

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

from copy import deepcopy

# MODULES
from _test import test

# OPTIONAL VARIABLES
DISPLAY_EXTRA_INFO = True
# DISPLAY_EXTRA_INFO = False

def multiple_maze_traversal(part, input_str, DEBUG = False, *args):

  # CONSTANTS
  
  DELTAS = {
    "U": (-1, 0),
    "D": (+1, 0),
    "L": (0, -1),
    "R": (0, +1),
  }


  # DATA STRUCTURES

  ALL_REGIONS_DATA = []


  # PARSE INPUT DATA

  REGIONS = [ [ [c for c in row] for row in region.split('\n') ] for region in input_str.split('\n\n') ]

  for REGION in REGIONS:

    H, W = len(REGION), len(REGION[0])

    DATA = {
      "REGION": REGION,
      "REGION_DATA": [],
    }

    # Step 1: Find all shelters
    SHELTERS = []
    for r in range(H):
      for c in range(W):
        if REGION[r][c] == "S":
          SHELTERS.append((r, c))

    # Step 2: Safe to assume each section has exactly 1 shelter and 1 robot. So for each shelter,
    # BFS outward and save the minimum distance for each coordinate back to the shelter.
    for shelter in SHELTERS:
      SECTION_DATA = { "shelter_location": shelter }
      Q = deque([(shelter, 0)])                                       # deque inits with a LIST of elements, even if only 1
      DISTANCE_TO_SHELTER_BY_COORDS = {}
      while Q:
        ((r, c), moves) = Q.popleft()
        if (r, c) in DISTANCE_TO_SHELTER_BY_COORDS: continue
        DISTANCE_TO_SHELTER_BY_COORDS[(r, c)] = moves
        if REGION[r][c] == "@":
          SECTION_DATA["robot_location"] = (r, c)
        for (dr, dc) in DELTAS.values():
          nr, nc = r + dr, c + dc
          if (0 <= nr < H and 0 <= nc < W) and REGION[nr][nc] != "#":
            Q.append(((nr, nc), moves + 1))
      SECTION_DATA["distance_to_shelter_by_coords"] = DISTANCE_TO_SHELTER_BY_COORDS
      DATA["REGION_DATA"].append(SECTION_DATA)

    ALL_REGIONS_DATA.append(DATA)


  # ANALYZE

  TIME_AT_START = time.time()

  output = 1

  if part == 1:                                                       # PART 1: CHECK EACH ROBOT'S OWN DISTANCE TO GOAL

    for DATA in ALL_REGIONS_DATA:
      output *= sum( SECTION_DATA["distance_to_shelter_by_coords"][SECTION_DATA["robot_location"]] for SECTION_DATA in DATA["REGION_DATA"] )

  else:                                                               # PART 2: FIND MIN SEQUENCE OF U/D/L/R MOVES SUCH
                                                                      # THAT, WHEN APPLIED TO ALL ROBOTS AT THE SAME TIME,
                                                                      # BRINGS THEM ALL TO GOAL

    print('RUNNING PART 2 ANALYSIS (PLEASE WAIT)...')

    for region_id in range(len(ALL_REGIONS_DATA)):
      DATA = ALL_REGIONS_DATA[region_id]

      REGION = DATA["REGION"]
      H, W = len(REGION), len(REGION[0])

      REGION_DATA = DATA["REGION_DATA"]
      num_robots = len(REGION_DATA)
      initial_robot_positions = [ list(SECTION_DATA["robot_location"]) for SECTION_DATA in REGION_DATA ]
      SHELTER_LOCATIONS = tuple([ SECTION_DATA["shelter_location"] for SECTION_DATA in REGION_DATA ])

      # A* heuristic: the theoretical lower bound of the length of the solution based on the current state.
      # This is equal to the number of moves made so far + the max distance to goal among all robots.
      #
      # AI suggests further optimizing by tiebreaking equal heuristic values by preferring the higher move count
      # (lower max_distance_to_goal), which would favor deeper exploration. Notably, no matter how you do it,
      # since the primary priority value is still the heuristic value, you don't lose the optimality guarantee.
      # I didn't implement this, though, because I didn't want to bother figuring out the syntax to give the PQ
      # multiple calculations for determining priority - it was yelling at me about how it only expects the one value.
      def heuristic(moves, robot_positions):
        max_distance_to_goal = 0
        for i in range(num_robots):
          SECTION_DATA = REGION_DATA[i]
          robot_position = tuple(robot_positions[i])
          max_distance_to_goal = max(max_distance_to_goal, SECTION_DATA["distance_to_shelter_by_coords"][robot_position])
        return len(moves) + max_distance_to_goal

      # A* (dijkstra + heuristic).
      # 
      # Note that pure dijkstra here (no heuristic) for this specifically problem is just the same as BFS:
      # explore every possible string of moves of length 1, then 2, then 3, ... and if you ever reach the goal state,
      # then you know your current number of moves is the best answer. The problem is this would take forever, because
      # let's say after N moves one way, every robot is really far away from goal, but after N moves some other way,
      # the robots are 1 away from goal. Dijkstra/BFS has no way of favoring the latter over the former, because until
      # you actually reach your goal, it's all the same.
      #
      # So we use A* to properly prefer some states over others. We base it off of the *MINIMUM THEORETICAL LOWER BOUND
      # OF THE LENGTH OF THE SOLUTION BASED ON THE CURRENT STATE*. Let's say in a given state, you've already used N moves.
      # Robot 1 is 10 away from goal; Robot 2 is 5 away from goal; Robot 3 is 15 away from goal. Then there's no way for
      # Robot 3 to reach the goal in fewer than 15 more moves. Of course, that doesn't guarantee that a solution at 15
      # moves actually exists, because it could throw the other robots off, but the point is that the lower bound of such
      # a solution would be 15 more moves, and so the entire solution would cost N + 15 moves altogether.
      #
      # Thus, our heuristic calculates the cost of the theoretical lower bound by adding the number of moves spent to get
      # to that state, plus the maximum of the distance to goal for all of your robots.

      PQ = PriorityQueue()
      PQ.put((
        heuristic("", initial_robot_positions),                       # cost_of_theoretical_lower_bound
        ("", initial_robot_positions)                                 # state (moves string and current robot positions)
      ))

      VISITED = set()
      while not PQ.empty():
        (cost_of_theoretical_lower_bound_minus_num_moves, state) = PQ.get()
        (moves, robot_positions) = state

        robot_positions_tuple = tuple([ tuple(pos) for pos in robot_positions ])

        if robot_positions_tuple in VISITED: continue                 # no need to revisit old position state
        VISITED.add(robot_positions_tuple)

        if robot_positions_tuple == SHELTER_LOCATIONS:                # all robots have reached shelters
          print(f"SOLUTION FOUND FOR REGION {region_id}: {moves}")
          output *= len(moves)
          break

        for move in DELTAS.keys():
          dr, dc = DELTAS[move]
          robot_positions_copy = deepcopy(robot_positions)
          for i in range(num_robots):
            [r, c] = robot_positions_copy[i]
            nr, nc = r + dr, c + dc
            if (0 <= nr < H and 0 <= nc < W) and REGION[nr][nc] != "#":
              robot_positions_copy[i] = [nr, nc]
          new_moves = moves + move
          PQ.put((
            heuristic(new_moves, robot_positions_copy),
            (new_moves, robot_positions_copy)
          ))

  if part == 2: print(f"(RUN TOOK {(time.time() - TIME_AT_START)} SECS)")
  return output

# TEST CASES

test_num = [1]
test_input = None
test_expected = None
func = multiple_maze_traversal
skipped_tests = set([ 2, 3, 4 ])
skipped_tests = set([ 3, 4 ])
skipped_tests = set([ 4 ])
skipped_tests = set([  ])
lowest_test = 0
highest_test = 0

FILENAME = pathlib.Path(__file__).name
FILENAME_SPLIT = FILENAME.split('.py')[0].split('day')
DAY_NUM = FILENAME_SPLIT[1] if len(FILENAME_SPLIT) > 1 else None
CURRENT_DIR = os.path.dirname(os.path.realpath(__file__))
INPUT_PATH = CURRENT_DIR + '\\' + (f"day{str(DAY_NUM).zfill(2)}-input.txt" if DAY_NUM else 'template-input.txt')
actual_input = open(INPUT_PATH, 'r').read()

sample_input = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""

# Test case 1
test_input = {
  'part': 1,
  'input_str': sample_input,
  'DEBUG': True,
}
test_expected = 28 * 36 * 48
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 2
test_input = {
  'part': 1,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = 35880192000
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 3
test_input = {
  'part': 2,
  'input_str': sample_input,
  'DEBUG': True,
}
test_expected = 21 * 16 * 34
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 4
test_input = {
  'part': 2,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = 866455425
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)