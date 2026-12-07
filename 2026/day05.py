"""

--- Day 5: Rhythmic Factory ---

You exit the mountain pass and turn the corner to arrive at some kind of large manufacturing facility. Although the facility produces a vast assortment of useful components, what you're here for today is multiple large tanks of magic smoke.

The Elves don't need any help loading the magic smoke onto the train, so you spend a few minutes exploring the interesting machines in the facility. In one room, a group of Elves is struggling to operate what appears to be a normal microwave.

As you approach, you discover that the Elves are just trying to figure out how to input the appropriate cook time for their lunch. Once you're close enough to read the button labels, you immediately realize the problem: this isn't actually a normal microwave at all. It's a fancy microwave.

Fancy microwaves are similar to normal microwaves. They have a screen which can display digits, and they have buttons that let you input the cook time. However, one important difference is that fancy microwaves have unusual buttons (for optimized product experience ergonomics, apparently).

The screen initially displays the value 0. The available buttons (your puzzle input) might be any of the following, where A and B are placeholders for numbers:

[A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
[*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
[/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
[oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.

Rather than call you every time they want to cook something in the microwave, the Elves would like to know every number that they can reach with at most three button presses (starting from the screen displaying 0).

For example, suppose the fancy microwave had these buttons:

[9] [*9] [/2] [1->9] [oct] [bksp]

Starting from 0, you could obtain the following numbers with at most three button presses (where each number is followed by an example method to obtain it):

0: (no buttons pushed)
1: [9][oct][bksp]
2: [9][/2][/2]
4: [9][/2]
5: [9][oct][/2]
8: [9][*9][bksp]
9: [9]
11: [9][oct]
13: [9][oct][oct]
36: [9][/2][*9]
40: [9][*9][/2]
49: [9][9][/2]
81: [9][*9]
89: [9][*9][1->9]
99: [9][9]
119: [9][oct][9]
121: [9][*9][oct]
143: [9][9][oct]
729: [9][*9][*9]
819: [9][*9][9]
891: [9][9][*9]
999: [9][9][9]

The sum of all of these numbers (counting each distinct number only once) is 4268.

Considering just the buttons on the Elves' fancy microwave, what is the sum of every number reachable in at most three button presses?


--- Part Two ---

Sometimes, when their code is compiling, the Elves have time for more than three button presses. They'd like to know every number they can make using the buttons on the fancy microwave.

Of course, even fancy microwaves have limits, regardless of what the fancy salespeople want you to believe. In this case, the fancy microwave's screen can only display at most four digits. As a safety feature, if a button would cause the value displayed by the screen to exceed four digits, that button instead does nothing.

So, if the displayed value were 4096, pushing [*2] would change the value to 8192. However, pushing [*2] while the screen shows 8192 would have no effect, leaving the displayed value as 8192.

Consider the above example again. Starting from 0, you could obtain many different numbers with any number of button presses. The sum of every distinct number you could obtain is 35332647.

What is the sum of every number reachable in any number of button presses?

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

def BFS_with_cycles(part, input_str, DEBUG = False, *args):

  # PARSE INPUT DATA

  input_arr = input_str.split(' ')


  # DATA STRUCTURE

  BUTTON_FUNCTIONS = []
  for line in input_arr:
    stripped_line = line[1:-1]
    if stripped_line == "oct":
      def octal(n_str):
        res = oct(int(n_str))[2:]
        return res if len(res) <= 4 else n_str          # NOTE: confirmed that part 1 never exceeds 4 digits, even though it's a part 2 rule
      BUTTON_FUNCTIONS.append({ "label": "octal", "function": octal })
    elif stripped_line == "bksp":
      def backspace(n_str):
        if len(n_str) == 1:
          return "0"
        return n_str[:-1]
      BUTTON_FUNCTIONS.append({ "label": "backspace", "function": backspace })
    elif "->" in stripped_line:                         # [A->B]
      [A, B] = stripped_line.split("->")
      assert len(A) == len(B) == 1, f"A ({A}) AND B ({B}) MUST BOTH BE SINGLE DIGITS"
      def convert(n_str, A=A, B=B):                     # NOTE: need default params because for loop doesn't generate scope, but default params are evaluated at the time of definition
        output = []
        for c in n_str:
          output.append(B if c == A else c)
        return "".join(output)
      BUTTON_FUNCTIONS.append({ "label": f"convert-{A}-to-{B}", "function": convert })
    elif stripped_line[0] == "*":                       # [*A]
      multiplier = int(stripped_line[1:])
      def multiply(n_str, multiplier=multiplier):       # NOTE: need default params because for loop doesn't generate scope, but default params are evaluated at the time of definition
        res = str(int(n_str) * multiplier)
        return res if len(res) <= 4 else n_str          # NOTE: confirmed that part 1 never exceeds 4 digits, even though it's a part 2 rule
      BUTTON_FUNCTIONS.append({ "label": f"multiply-{multiplier}", "function": multiply })
    elif stripped_line[0] == "/":                       # [/A]
      divisor = int(stripped_line[1:])
      def divide_and_floor(n_str, divisor=divisor):     # NOTE: need default params because for loop doesn't generate scope, but default params are evaluated at the time of definition
        return(str(int(n_str) // divisor))
      BUTTON_FUNCTIONS.append({ "label": f"divide_and_floor-{divisor}", "function": divide_and_floor })
    else:                                               # [A]
      def append(n_str, digit_str=stripped_line):       # NOTE: need default params because for loop doesn't generate scope, but default params are evaluated at the time of definition
        assert len(digit_str) == 1, f"APPEND VALUE {digit_str} MUST BE A SINGLE DIGIT"
        res = digit_str if n_str == "0" else n_str + digit_str
        return res if len(res) <= 4 else n_str          # NOTE: confirmed that part 1 never exceeds 4 digits, even though it's a part 2 rule
      BUTTON_FUNCTIONS.append({ "label": f"append-{stripped_line}", "function": append })


  # ANALYZE

  TIME_AT_START = time.time()

  seen_values = {"0"}
  curr_values = {"0"}
  MEMO = {}

  MOVES = 3 if part == 1 else float('inf')              # PART 1: 3 BUTTON PRESSES
                                                        # PART 2: INFINITE BUTTON PRESSES
  move = 0
  while move < MOVES:
    found_value_not_in_memo = False
    next_values = set()
    for value in curr_values:
      if value not in MEMO:
        found_value_not_in_memo = True
        next_values_for_curr_value = set()
        for el in BUTTON_FUNCTIONS:
          f = el["function"]
          next_value = f(value)
          next_values_for_curr_value.add(next_value)
          seen_values.add(next_value)
        MEMO[value] = next_values_for_curr_value
      for nv in MEMO[value]:
        next_values.add(nv)
      
    curr_values = next_values
    move += 1

    if not found_value_not_in_memo:                     # break out of infinite loop in part 2 when all next values have already been processed before
      break

  return sum([ int(value) for value in seen_values ])


# TEST CASES

test_num = [1]
test_input = None
test_expected = None
func = BFS_with_cycles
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

sample_input = """[9] [*9] [/2] [1->9] [oct] [bksp]"""

# Test case 1
test_input = {
  'part': 1,
  'input_str': sample_input,
  'DEBUG': True,
}
test_expected = 4268
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 2
test_input = {
  'part': 1,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = 20946
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 3
test_input = {
  'part': 2,
  'input_str': sample_input,
  'DEBUG': True,
}
test_expected = 35332647
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 4
test_input = {
  'part': 2,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = 38466243
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)