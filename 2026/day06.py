"""

--- Day 6: Obscured Airfield ---

Visibility from the storms is so bad that you don't even notice the towering control tower until you're almost right next to it. Although there haven't been any planes in or out recently, an entire delivery of pixie dust is still here from one of the last planes that made it in. Since it's not a very safe substance to handle, the Elves shoo you away while they transfer it to the train.

Because no planes are flying, the airfield staff are taking this opportunity to install a completely new airfield lighting system. The lighting system is a large, square grid of lights; each light is connected to the orthogonally (not diagonally) adjacent lights by wires.

There's just one problem: the lighting system is currently all tangled up, and the Elves are having trouble untangling it. Fortunately, it comes with an instruction manual (your puzzle input) which describes which lights are connected to which other lights.

For example, suppose you had the following instruction manual:

7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3

Each line of text contains the ID of a light, a dash, and then a comma-separated list of other light IDs that the first light is connected to. So, the line 7-8 means "light 7 is connected to light 8", while the line 5-7,6,2 means "light 5 is connected to light 7, light 6, and light 2" (but says nothing about whether lights 7, 6, or 2 are connected with each other). Connections aren't directional; 1-2 means the same thing as 2-1.

Visually, the above example unfolds into the following shape:

4--9--2
|  |  |
1--6--5
|  |  |
3--8--7

To begin, the Elves would like to know the ID of the light which is exactly in the middle of the grid. In the above example, the ID of the light in the middle of the grid is 6.

Analyze the wire connections described in the instruction manual. What is the ID of the light which is exactly in the middle of the grid?


--- Part Two ---

Based on your analysis, the Elves start to untangle the giant grid of lights and wires. Directly connected lights are all the same distance apart, and the wires neatly form squares with lights at the corners. However, they quickly realize a new problem: they don't know the correct orientation for the grid!

Fortunately, the lighting system also comes with a method that can be used to set up the grid in exactly the correct orientation by putting the lights with IDs 1, 2, and 3 at specific coordinates:

The light with ID 1 goes at coordinates 47,30.
The light with ID 2 goes at coordinates 29,59.
The light with ID 3 goes at coordinates 56,35.

After flipping and rotating the grid appropriately to line up those lights at the necessary positions, the lighting system is correctly oriented.

In the above example, if you were to instead place the light with ID 1 at 11,20, place the light with ID 2 at 10,22, and place the light with ID 3 at 12,20, then the light with ID 7 would end up at coordinates 12,22. (This example uses much smaller coordinates for light IDs 1, 2, and 3 because it unfolds into a much smaller shape than your actual input. Your actual input should use the three coordinates in the list above.)

Once the lighting system is correctly positioned, what are the coordinates of the light with ID 2026?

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

def derive_grid_layout_and_orientation_from_adjacency_list_and_relative_coords(part, input_str, DEBUG = False, *args):

  # PARSE INPUT DATA

  input_arr = input_str.split('\n')

  # DATA STRUCTURES

  GRAPH = {}
  for line in input_arr:
    [id_str, neighbors] = line.split("-")
    id = int(id_str)
    if id not in GRAPH: GRAPH[id] = []
    for neighbor_str in neighbors.split(","):
      neighbor = int(neighbor_str)
      GRAPH[id].append(neighbor)
      if neighbor not in GRAPH: GRAPH[neighbor] = []
      GRAPH[neighbor].append(id)

  CORNERS = set()
  EDGES = set()
  INNERS = set()
  for id in GRAPH:
    if len(GRAPH[id]) == 2:
      CORNERS.add(id)
    elif len(GRAPH[id]) == 3:
      EDGES.add(id)
    elif len(GRAPH[id]) == 4:
      INNERS.add(id)
    else:
      assert False, f"ID {id} HAS INVALID NUMBER OF NEIGHBORS: {GRAPH[id]}"


  # ANALYZE

  TIME_AT_START = time.time()

  # Step 1: Build out top row

  CORNERS_LIST = list(CORNERS)
  top_left = CORNERS_LIST[0]                            # arbitrarily pick one of the corners to be top left
  VISITED = { top_left }
  GRID = [ [top_left] ]
  curr_id = top_left
  while True:
    unvisited_non_inner_neighbors = [ id for id in GRAPH[curr_id] if id not in VISITED and id not in INNERS ]
    next_id = unvisited_non_inner_neighbors[0]
    GRID[0].append(next_id)
    VISITED.add(next_id)
    if next_id in CORNERS: break                        # found the opposite corner
    curr_id = next_id

  W = len(GRID[0])

  # Step 2: Build out left column

  curr_id = top_left
  while True:
    unvisited_non_inner_neighbors = [ id for id in GRAPH[curr_id] if id not in VISITED and id not in INNERS ]
    next_id = unvisited_non_inner_neighbors[0]
    GRID.append([None] * W)
    GRID[-1][0] = next_id
    VISITED.add(next_id)
    if next_id in CORNERS: break                        # found the opposite corner
    curr_id = next_id

  H = len(GRID)

  # Step 3: Fill out grid

  for r in range(1, H):
    for c in range(1, W):
      assert GRID[r][c] == None, f"GRID[{r}][{c}] should be None instead of {GRID[r][c]}"
      neighbor_up = GRID[r - 1][c]
      neighbor_left = GRID[r][c - 1]
      common_unvisited_neighbors = [ id for id in list(set(GRAPH[neighbor_up]) & set(GRAPH[neighbor_left])) if id not in VISITED ]
      assert len(common_unvisited_neighbors) == 1, f"ELEMENTS {neighbor_up} AND {neighbor_left} COMMON UNVISITED NEIGHBORS SHOULD ONLY BE LENGTH 1: {common_unvisited_neighbors}"
      next_id = common_unvisited_neighbors[0]
      GRID[r][c] = next_id
      VISITED.add(next_id)
  

  if part == 1:                                         # PART 1: BUILD AND VALID ORIENTATION OF GRID, AND FIND MIDDLE ELEMENT

    if DEBUG and DISPLAY_EXTRA_INFO:
      print(f"\n{'  '.join(['|']*W)}\n".join(["--".join([str(n) for n in row]) for row in GRID]))

    return GRID[H//2][W//2]

  else:                                                 # PART 2: GIVEN KNOWN RELATIVE COORDS, FIND CORRECT ROTATION AND FLIP ORIENTATION OF GRID

    KNOWN_XY_COORDS, TARGET_ID = args

    curr_grid_coords = {}
    for r in range(H):
      for c in range(W):
        if GRID[r][c] in { 1, 2, 3, TARGET_ID }:        # only track the current coords of the important ids (1, 2, 3, and TARGET_ID)
                                                        # so flip and rotate don't have to modify all the other ids in the grid besides these four
          curr_grid_coords[GRID[r][c]] = {
            "row": r,
            "col": c,
          }

    def validate_orientation(curr_grid_coords):
      return curr_grid_coords[2]["row"] - curr_grid_coords[1]["row"] == -(KNOWN_XY_COORDS[2]['y'] - KNOWN_XY_COORDS[1]['y']) \
        and curr_grid_coords[2]["col"] - curr_grid_coords[1]["col"] == KNOWN_XY_COORDS[2]['x'] - KNOWN_XY_COORDS[1]['x'] \
        and curr_grid_coords[3]["row"] - curr_grid_coords[1]["row"] == -(KNOWN_XY_COORDS[3]['y'] - KNOWN_XY_COORDS[1]['y']) \
        and curr_grid_coords[3]["col"] - curr_grid_coords[1]["col"] == KNOWN_XY_COORDS[3]['x'] - KNOWN_XY_COORDS[1]['x']

    def rotate():                                       # rotates clockwise (only the important ids)
      print('ROTATING CLOCKWISE!')
      for coords in curr_grid_coords.values():
        old_row, old_col = coords['row'], coords['col']
        coords['row'] = old_col
        coords['col'] = W - 1 - old_row

    def flip():                                         # flips horizontally (only the important ids)
      print('FLIPPING HORIZONTALLY!')
      for coords in curr_grid_coords.values():
        coords['col'] = W - 1 - coords['col']

    rotations = 0
    flips = 0
    while not validate_orientation(curr_grid_coords):
      if rotations < 3:
        rotate()
        rotations += 1
      elif flips == 0:
        flip()
        flips += 1
        rotations = 0
      else:
        assert False, f"ROTATIONS = {rotations} AND FLIPS = {flips} WITHOUT FINDING A VALID SOLUTION"

    print("FINAL GRID COORDS IN CORRECT ORIENTATION:")
    print(curr_grid_coords)

    dr = curr_grid_coords[TARGET_ID]['row'] - curr_grid_coords[1]['row']
    dc = curr_grid_coords[TARGET_ID]['col'] - curr_grid_coords[1]['col']
    TARGET_X = KNOWN_XY_COORDS[1]['x'] + dc             # the signs for TARGET_X and dc vs. TARGET_Y and dr are different...
    TARGET_Y = KNOWN_XY_COORDS[1]['y'] - dr             # ...because dx and dc are the same, but dy and dr are opposites
    return f"{TARGET_X},{TARGET_Y}"


# TEST CASES

test_num = [1]
test_input = None
test_expected = None
func = derive_grid_layout_and_orientation_from_adjacency_list_and_relative_coords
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

sample_input = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

# Test case 1
test_input = {
  'part': 1,
  'input_str': sample_input,
  'DEBUG': True,
}
test_expected = 6
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 2
test_input = {
  'part': 1,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = 1142
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 3
test_input = {
  'part': 2,
  'input_str': sample_input,
  'DEBUG': True,
  'fixed_ids': {
    1: { "x": 11, "y": 20 },
    2: { "x": 10, "y": 22 },
    3: { "x": 12, "y": 20 },
  },
  'target_id': 7,
}
test_expected = "12,22"
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 4
test_input = {
  'part': 2,
  'input_str': actual_input,
  'DEBUG': False,
  'fixed_ids': {
    1: { "x": 47, "y": 30 },
    2: { "x": 29, "y": 59 },
    3: { "x": 56, "y": 35 },
  },
  'target_id': 2026,
}
test_expected = "35,57"
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)