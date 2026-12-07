"""

--- Day 3: Foggy Forest ---

The train comes to a stop in a large, misty forest. The Elves are here for petrichor, and they need the highest quality petrichor possible. The best petrichor comes from natural forests, but the Elves are having trouble remembering whether this part of the forest is natural or artificial.

The local afforestation protocols call for trees in artificial forests to be somewhat evenly spaced, causing them to sometimes appear in predictable arrangements. Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.

That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).

The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.

For example, each of these small maps contains one square:

#...#
.....
.....
.....
#...#

.#..#
.....
.....
.#..#
.....

.....
.....
.##..
.##..
.....

#.###
.##.#
##.##
.#.#.
.##.#

These maps each contain two squares:

#..#
.##.
.##.
#..#

#...#
.....
..#.#
.....
#.#.#

#...#..
.......
..#...#
.......
#...#..
.......
..#...#

.##..
.##.#
.....
#.##.
..##.

This map contains 5 squares (four small and one large):

#.#.#
.....
#.#.#
.....
#.#.#

This map contains 30 squares:

#####
#####
#####
#####
#####

Analyze your map of all the trees in the area. How many squares does the map contain?


--- Part Two ---

As you're finishing your analysis, one of the Elves points out that the local afforestation protocols don't actually require that the trees be planted in a grid-aligned way. The resulting squares might be rotated!

Your job is once again to count squares, but now, you'll need to include squares at any rotation. For example, these maps each contain one square:

#...#
.....
.....
.....
#...#

.#...
....#
.....
#....
...#.

..#..
.....
#...#
.....
..#..

....#..
.......
#......
.......
......#
.......
..#....

These maps each contain 6 squares (four small squares, a medium square, and a large square):

#..#..#
.......
.......
#..#..#
.......
.......
#..#..#

..#....
....#..
.#....#
...#...
#....#.
..#....
....#..

This map contains 5 squares:

#.###
.##.#
##.##
.#.#.
.##.#

This map contains 196 squares:

#######
#######
#######
#######
#######
#######
#######

Analyze your map again. Allowing for rotated squares, how many squares does the map contain?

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

def NAME_OF_FUNC_HERE(part, input_str, DEBUG = False, *args):

  # PARSE INPUT DATA

  input_arr = input_str.split('\n')
  H = len(input_arr)
  W = len(input_arr[0])

  assert H == W, f"INPUT HAS H = {H} AND W = {W}"

  ALL_TREES_SET = set()                                       # data is sparse, so tracking individual trees makes sense
  ALL_TREES = []                                              # need a list to iterate through them
  for r in range(H):
    for c in range(W):
      if input_arr[r][c] == "#":
        ALL_TREES_SET.add((r, c))
        ALL_TREES.append((r, c))

  # ANALYZE

  TIME_AT_START = time.time()

  N = len(ALL_TREES)

  squares = 0

  for i in range(N - 1):
    for j in range(i + 1, N):                                 # i and j will never be the same tree
      A, B = ALL_TREES[i], ALL_TREES[j]
      (A_r, A_c), (B_r, B_c) = A, B

      if part == 1:                                           # PART 1: SQUARES MUST BE GRID-ALIGNED

        if A_r < B_r and (B_r - A_r) == (B_c - A_c):          # assume A and B are OPPOSITE corners of a candidate square
          C, D = (A_r, B_c), (B_r, A_c)                       # check if C and D exist in the other two corners
          if C in ALL_TREES_SET and D in ALL_TREES_SET:
            squares += 1

      else:                                                   # PART 2: SQUARES CAN BE ROTATED IN ANY WAY

        dr, dc = (B_r - A_r), (B_c - A_c)                     # assume A and B are ADJACENT corners of a candidate square,
                                                              # such that they are the endpoints of one side of the square

        C1, D1 = (A_r - dc, A_c + dr), (B_r - dc, B_c + dr)   # imagine the other 3 sides going out one way
        if C1 in ALL_TREES_SET and D1 in ALL_TREES_SET:       # check if C and D exist in the other two corners
          squares += 1
        
        C2, D2 = (A_r + dc, A_c - dr), (B_r + dc, B_c - dr)   # then, imagine the other 3 sides going out the other way
        if C2 in ALL_TREES_SET and D2 in ALL_TREES_SET:       # once again, check if C and D exist in the other two corners
          squares += 1

  return squares if part == 1 else squares // 4               # PART 1: RETURN THE COUNT
                                                              # PART 2: EACH SQUARE WAS COUNTED ONCE FOR EACH OF ITS 4
                                                              # SIDES, SO DIVIDE THE COUNT BY 4 BEFORE RETURNING

# TEST CASES

test_num = [1]
test_input = None
test_expected = None
func = NAME_OF_FUNC_HERE
skipped_tests = set([ 11, 12, 13, 14, 15, 16, 17, 18, 19, 20 ])
skipped_tests = set([ 12, 13, 14, 15, 16, 17, 18, 19, 20 ])
skipped_tests = set([ 20 ])
skipped_tests = set([  ])
lowest_test = 0
highest_test = 0

FILENAME = pathlib.Path(__file__).name
FILENAME_SPLIT = FILENAME.split('.py')[0].split('day')
DAY_NUM = FILENAME_SPLIT[1] if len(FILENAME_SPLIT) > 1 else None
CURRENT_DIR = os.path.dirname(os.path.realpath(__file__))
INPUT_PATH = CURRENT_DIR + '\\' + (f"day{str(DAY_NUM).zfill(2)}-input.txt" if DAY_NUM else 'template-input.txt')
actual_input = open(INPUT_PATH, 'r').read()

sample_input = """#...#
.....
.....
.....
#...#"""
sample_input2 = """.#..#
.....
.....
.#..#
....."""
sample_input3 = """.....
.....
.##..
.##..
....."""
sample_input4 = """#.###
.##.#
##.##
.#.#.
.##.#"""
sample_input5 = """#..#
.##.
.##.
#..#"""
sample_input6 = """#...#
.....
..#.#
.....
#.#.#"""
sample_input7 = """#...#..
.......
..#...#
.......
#...#..
.......
..#...#"""
sample_input8 = """.##..
.##.#
.....
#.##.
..##."""
sample_input9 = """#.#.#
.....
#.#.#
.....
#.#.#"""
sample_input10 = """#####
#####
#####
#####
#####"""

sample_input11 = """#...#
.....
.....
.....
#...#"""
sample_input12 = """.#...
....#
.....
#....
...#."""
sample_input13 = """..#..
.....
#...#
.....
..#.."""
sample_input14 = """....#..
.......
#......
.......
......#
.......
..#...."""
sample_input15 = """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""
sample_input16 = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""
sample_input17 = """#.###
.##.#
##.##
.#.#.
.##.#"""
sample_input18 = """#######
#######
#######
#######
#######
#######
#######"""

# Test case 1
test_input = {
  'part': 1,
  'input_str': sample_input,
  'DEBUG': True,
}
test_expected = 1
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 2
test_input = {
  'part': 1,
  'input_str': sample_input2,
  'DEBUG': True,
}
test_expected = 1
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 3
test_input = {
  'part': 1,
  'input_str': sample_input3,
  'DEBUG': True,
}
test_expected = 1
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 4
test_input = {
  'part': 1,
  'input_str': sample_input4,
  'DEBUG': True,
}
test_expected = 1
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 5
test_input = {
  'part': 1,
  'input_str': sample_input5,
  'DEBUG': True,
}
test_expected = 2
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 6
test_input = {
  'part': 1,
  'input_str': sample_input6,
  'DEBUG': True,
}
test_expected = 2
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 7
test_input = {
  'part': 1,
  'input_str': sample_input7,
  'DEBUG': True,
}
test_expected = 2
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 8
test_input = {
  'part': 1,
  'input_str': sample_input8,
  'DEBUG': True,
}
test_expected = 2
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 9
test_input = {
  'part': 1,
  'input_str': sample_input9,
  'DEBUG': True,
}
test_expected = 5
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 10
test_input = {
  'part': 1,
  'input_str': sample_input10,
  'DEBUG': True,
}
test_expected = 30
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 11
test_input = {
  'part': 1,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = 327
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 12
test_input = {
  'part': 2,
  'input_str': sample_input11,
  'DEBUG': True,
}
test_expected = 1
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 13
test_input = {
  'part': 2,
  'input_str': sample_input12,
  'DEBUG': True,
}
test_expected = 1
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 14
test_input = {
  'part': 2,
  'input_str': sample_input13,
  'DEBUG': True,
}
test_expected = 1
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 15
test_input = {
  'part': 2,
  'input_str': sample_input14,
  'DEBUG': True,
}
test_expected = 1
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 16
test_input = {
  'part': 2,
  'input_str': sample_input15,
  'DEBUG': True,
}
test_expected = 6
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 17
test_input = {
  'part': 2,
  'input_str': sample_input16,
  'DEBUG': True,
}
test_expected = 6
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 18
test_input = {
  'part': 2,
  'input_str': sample_input17,
  'DEBUG': True,
}
test_expected = 5
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 19
test_input = {
  'part': 2,
  'input_str': sample_input18,
  'DEBUG': True,
}
test_expected = 196
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 20
test_input = {
  'part': 2,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = 1242
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)