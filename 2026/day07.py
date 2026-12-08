"""

--- Day 7: Lava Flows ---

The Elves bring the train to a stop at the base of a large volcano. An entire barrel of quantum uncertainty has been buried here under the ash and volcanic rock for security reasons.

For additional security reasons (and definitely not just because the Elf responsible for bringing the shovel forgot to bring the shovel), the Elves didn't bring the shovel.

Fortunately, there is an emergency backup shovel nearby, which can be found by following the very convenient emergency backup shovel location instructions (your puzzle input) that one of the Elves keeps taped to the inside of his hat at all times.

The location instructions describe a set of 2D locations, each named by a unique sequence of capital letters. The locations are described in the following ways:

X is at 123,456 means that location X is at coordinates 123,456.
Y is -2,+8 from X means that location Y's coordinates can be found by starting at location X and then going -2,+8 from there. (So, if X were at 123,456, then Y would be at 121,464.)
Z is between X and Y means that location Z is exactly halfway between locations X and Y. (So, if X were at 123,456 and Y were at 121,464, then Z would be at 122,460.)

For example:

A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B

You can find the SHOVEL by following the instructions as necessary:

SHOVEL is between F and C. F is at 9960,13817, but C is unknown.
C is -91,+60 from D, but the location of D is unknown.
D is between E (at 10379,13888) and B (unknown).
B is +17,-161 from A (which is at 10606,13707). So, B must be at 10623,13546.
Now that B and E are known, D must be exactly halfway between them at 10501,13717.
That means C must be at 10410,13777 (-91,+60 from D).
Since SHOVEL is exactly halfway between F (9960,13817) and C, SHOVEL must be at 10185,13797.

So, in this example, the SHOVEL is at 10185,13797.

As he hands you the document from the inside of his hat, the Elf warns you to be careful; there are a lot of extra unrelated instructions in there for non-shovel things. What are the coordinates of the SHOVEL?


--- Part Two ---

The Elves excitedly locate the shovel under a pile of excellent metamorphic rocks! Unfortunately, there's another problem.

As an even further layer of security, the Elves also don't actually know where the barrel of quantum uncertainty was buried.

Fortunately, the Elf who gave you the instructions remembers one important detail: they buried it under a giant X.

Check your location instructions again. What are the coordinates of the X?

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

def solve_system_of_equations(part, input_str, DEBUG = False, *args):

  import pulp

  ## EXAMPLE WITH HARD CODED VARIABLES

  # problem = pulp.LpProblem('system_of_equations', pulp.LpMinimize)  # (or pulp.LpMaximize is fine too)

  # A = pulp.LpVariable("A", lowBound=None)
  # B = pulp.LpVariable("B", lowBound=None)
  # C = pulp.LpVariable("C", lowBound=None)
  # D = pulp.LpVariable("D", lowBound=None)
  # X = pulp.LpVariable("X", lowBound=None)

  # problem += (A == 0)
  # problem += (D == 2)
  # problem += (A - B == C - A)
  # problem += (D - B == X - D)
  # problem += (C - D == X - C)

  # problem.solve(pulp.PULP_CBC_CMD(msg=False))
  # for v in A, B, C, D, X:
  #   print(f"{v.name} = {pulp.value(v)}")


  # DATA STRUCTURES

  IDS = {}                                                                        # holds point ids
  VARS = {}                                                                       # hold references to LpVariables by point ids
                                                                                  # (track id_x and id_y variables separately)
  
  problem = pulp.LpProblem("pineapple", pulp.LpMinimize)                          # init LpProblem - we add equations to it

  # PARSE INPUT DATA

  input_arr = input_str.split('\n')
  for line in input_arr:                                                          # extract the equation and add it to LpProblem
    line_arr = line.split(" ")
    id = line_arr[0]
    IDS[id] = None                                                                # init all IDS values as None for now; solve later
    id_x, id_y = f"{id}_x", f"{id}_y"
    if id_x not in VARS: VARS[id_x] = pulp.LpVariable(id_x, lowBound=None)        # init id_x and id_y variables
    if id_y not in VARS: VARS[id_y] = pulp.LpVariable(id_y, lowBound=None)

    if "at" in line_arr:
      coords_str = line_arr[3]
      (x, y) = (int(n_str) for n_str in coords_str.split(","))
      problem += (VARS[id_x] == x)                                                # LpProblem += (LS == RS)
      problem += (VARS[id_y] == y)                                                # e.g. problem += (A_x == 0)

    elif "from" in line_arr:
      relative_coords_str = line_arr[2]
      ref = line_arr[4]
      IDS[ref] = None
      ref_x, ref_y = f"{ref}_x", f"{ref}_y"
      if ref_x not in VARS: VARS[ref_x] = pulp.LpVariable(ref_x, lowBound=None)   # init ref_x and ref_y variables
      if ref_y not in VARS: VARS[ref_y] = pulp.LpVariable(ref_y, lowBound=None)

      (dx, dy) = (int(n_str) for n_str in relative_coords_str.split(","))
      problem += (VARS[id_x] == VARS[ref_x] + dx)                                 # LpProblem += (LS == RS)
      problem += (VARS[id_y] == VARS[ref_y] + dy)                                 # e.g. problem += (A_x == B_x + 5)

    elif "between" in line_arr:
      A, B = line_arr[3], line_arr[5]
      IDS[A], IDS[B] = None, None
      A_x, A_y = f"{A}_x", f"{A}_y"
      B_x, B_y = f"{B}_x", f"{B}_y"
      if A_x not in VARS: VARS[A_x] = pulp.LpVariable(A_x, lowBound=None)         # init A_x, A_y, B_x, and B_y variables
      if A_y not in VARS: VARS[A_y] = pulp.LpVariable(A_y, lowBound=None)
      if B_x not in VARS: VARS[B_x] = pulp.LpVariable(B_x, lowBound=None)
      if B_y not in VARS: VARS[B_y] = pulp.LpVariable(B_y, lowBound=None)

      problem += (VARS[id_x] - VARS[A_x] == VARS[B_x] - VARS[id_x])               # LpProblem += (LS == RS)
      problem += (VARS[id_y] - VARS[A_y] == VARS[B_y] - VARS[id_y])               # e.g. problem += (X_x - A_x == B_x - X_x)

    else:
      assert False, f"LINE '{line}' DOES NOT MATCH ANY OF THE LINE TYPES"

  problem.solve(pulp.PULP_CBC_CMD(msg=False))                                     # this line actually solves the LpProblem
  
  for id in IDS.keys():                                                           # this is just for our organization...
    id_x, id_y = f"{id}_x", f"{id}_y"
    IDS[id] = f"{int(pulp.value(VARS[id_x]))},{int(pulp.value(VARS[id_y]))}"      # ...store IDS[A] = f"{A_x},{A_y}"

  if DEBUG and DISPLAY_EXTRA_INFO:
    for id in IDS:
      print(f"{id} = {IDS[id]}")


  # ANALYZE

  TIME_AT_START = time.time()

  if part == 1:                                                                   # PART 1: FIND "SHOVEL"

    return IDS["SHOVEL"]                                                          # in f"{SHOVEL_x},{SHOVEL_y}" format

  else:                                                                           # PART 2: FIND "X"

    return IDS["X"]                                                               # in f"{X_x},{X_y}" format


# TEST CASES

test_num = [1]
test_input = None
test_expected = None
func = solve_system_of_equations
skipped_tests = set([ 2, 3 ])
skipped_tests = set([ 3 ])
skipped_tests = set([  ])
lowest_test = 0
highest_test = 0

FILENAME = pathlib.Path(__file__).name
FILENAME_SPLIT = FILENAME.split('.py')[0].split('day')
DAY_NUM = FILENAME_SPLIT[1] if len(FILENAME_SPLIT) > 1 else None
CURRENT_DIR = os.path.dirname(os.path.realpath(__file__))
INPUT_PATH = CURRENT_DIR + '\\' + (f"day{str(DAY_NUM).zfill(2)}-input.txt" if DAY_NUM else 'template-input.txt')
actual_input = open(INPUT_PATH, 'r').read()

sample_input = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

# Test case 1
test_input = {
  'part': 1,
  'input_str': sample_input,
  'DEBUG': True,
}
test_expected = "10185,13797"
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 2
test_input = {
  'part': 1,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = "17179,18476"
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 3
test_input = {
  'part': 2,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = "14955,13453"
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)