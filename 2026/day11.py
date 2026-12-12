"""

--- Day 11: Sprawling Warehouse ---

The Elves bring the train to a stop at a massive storage facility that seems to go on forever. Due to its proximity to the North Pole complex, a vast array of useful things have been staged here. Today, the Elves just need to grab the official North Pole hard copy of pi.

You all make your way inside and find the on-duty warehouse manager. He explains that the bad weather recently caused a nearby tree to fall and take out the power lines for the facility. Although they managed to repair the power lines, the brief power outage had given one of the Elves an opportunity to take a walk, during which she found a particularly cool rock. When she brought the rock back, another Elf got a little too excited about it, startling yet another Elf across the warehouse, who spilled his coffee on the only computer old enough to run the warehouse logistics software that tracks where items are located.

They do have a backup copy of the warehouse logistics software (your puzzle input), but no computer to run it on. Fortunately, he does remember that the official North Pole hard copy of pi is item number 2026. You should be able to feed that item number into the software to get the location of pi.

The logistics software runs on a computer that has only a single register called the accumulator, or acc for short. The software is written in a simple but unusual assembly language which only has two instructions:

acc = acc + X takes the current value of the accumulator, adds X to it, and stores the result back into the accumulator.
acc = X - acc takes the value X, subtracts the value of the accumulator from it, and stores the result into the accumulator.

So, if the accumulator contains 11, the instruction acc = acc + -3 would change the accumulator to 8. After that, the instruction acc = 93 - acc would change the accumulator to 85.

Optionally, any instruction can be modified by a single conditional expression which appears after the instruction. This condition can be in one of two forms:

... if acc < Y means the instruction is only run if the accumulator's value is less than Y.
... if acc > Y means the instruction is only run if the accumulator's value is greater than Y.

So, if the accumulator starts with the value 90, running the instruction acc = acc + 10 if acc < 100 would change the accumulator to 100. If the same instruction were run a second time, it would do nothing, leaving 100 in the accumulator.

For example, suppose you had the following logistics software:

acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359

To run the program, initialize the accumulator to the item number of the item you would like to locate, 2026. Then, execute each instruction from top to bottom. Afterward, the accumulator will contain the ID of the location where that item is stored.

In the above example, running the logistics software on item number 2026 produces a location ID of 3545.

What location ID does the logistics software report for item number 2026?


--- Part Two ---

You and the other Elves head over to the location you identified. However, instead of finding the official North Pole hard copy of pi, you only find a book titled "Warehouse Logistics Software Operation Manual".

According to the manual, someone misremembered what the logistics software actually does. Rather than taking an item number and returning its location ID, the logistics software actually takes a location ID and returns the item number of the item stored there.

Location IDs are integers, but are otherwise unconstrained; they can even be negative! The Elves need the complete hard copy of pi and can't afford to miss any pieces, so you need to figure out every location ID which produces the item number of the hard copy, 2026.

In the above example, there are exactly 40 location IDs which produce item number 2026:

412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507

How many location IDs produce item number 2026?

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

  # CONSTANTS

  TARGET = 2026


  # PARSE INPUT DATA

  input_arr = input_str.split('\n')

  INSTRUCTIONS = []

  for line in input_arr:
    instruction = line.split(" = ")[1]
    split_on_if = instruction.split(" if ")
    modification = split_on_if[0]

    instruction_data = {}
    
    if " + " in modification:
      instruction_data["X"] = int(modification.split(" + ")[1])
      instruction_data["modification_operator"] = "+"
    elif " - " in modification:
      instruction_data["X"] = int(modification.split(" - ")[0])
      instruction_data["modification_operator"] = "-"
    else:
      assert False, f"ERROR: DID NOT FIND + OR - IN: {modification}"

    if len(split_on_if) > 1:
      instruction_data["has_condition"] = True
      condition = split_on_if[1]
      operator = condition[4]
      assert operator in { "<", ">" }, f"ERROR: INVALID OPERATOR {operator}"
      comparator = int(condition.split(f" {operator} ")[1])
      instruction_data["condition_operator"] = operator
      instruction_data["condition_comparator"] = comparator
    else:
      instruction_data["has_condition"] = False

    INSTRUCTIONS.append(instruction_data)


  # ANALYZE

  if part == 1:                                                       # PART 1: INIT ACC AS 2026 AND RUN THROUGH INSTRUCTIONS

    acc = TARGET
    for instruction_data in INSTRUCTIONS:
      if not instruction_data["has_condition"] \
      or instruction_data["condition_operator"] == "<" and acc < instruction_data["condition_comparator"] \
      or instruction_data["condition_operator"] == ">" and acc > instruction_data["condition_comparator"]:
        if instruction_data["modification_operator"] == "+":
          acc = acc + instruction_data["X"]
        else:
          acc = instruction_data["X"] - acc
    return acc

  else:                                                               # PART 2: FIND NUMBER OF VALID INITIAL VALUES OF ACC THAT WOULD
                                                                      # RESULT IN 2026 AS FINAL RESULT

    # the key is to step through the instructions BACKWARD, because you are keeping the search space perfectly pruned this way.
    # if you went forward, you would have to collect all the transformations of all your intervals, and "solve for acc" for each one
    # to see which one results in 2026. but by going backward, you force the result to be whatever it needs to be, and derive the range
    # of valid previous values.

    INTERVALS = [ {"low": TARGET, "high": TARGET} ]                   # start with an interval that includes only the target number, 2026.

    for i in range(len(INSTRUCTIONS) - 1, -1, -1):

      NEW_INTERVALS = []
      
      instruction_data = INSTRUCTIONS[i]
      negative = instruction_data["modification_operator"] == "-"
      multiplier = -1 if negative else 1
      X = instruction_data["X"]

      for interval in INTERVALS:

        # deduce the interval if a transformation happened
        transform_endpoint_A = (interval["low"] - X) * multiplier
        transform_endpoint_B = (interval["high"] - X) * multiplier
        interval_if_transform = {
          "low": transform_endpoint_A if transform_endpoint_A < transform_endpoint_B else transform_endpoint_B,
          "high": transform_endpoint_B if transform_endpoint_A < transform_endpoint_B else transform_endpoint_A,
        }

        # if there's no condition on the instruction, just work with the new transformed interval.
        if not instruction_data["has_condition"]:
          NEW_INTERVALS.append(interval_if_transform)
        
        # however, if there was a condition, then not necessarily every portion of both of those intervals are valid.
        else:

          # also consider the interval is no transformation happened
          interval_if_no_transform = interval

          # the condition applies depending on the value relative to the critical point
          critical_point = instruction_data["condition_comparator"]

          if instruction_data["condition_operator"] == ">":

            # keep portion of transformed interval that meets condition
            if interval_if_transform["low"] > critical_point:                                             # entire interval meets condition
              NEW_INTERVALS.append(interval_if_transform)
            elif interval_if_transform["high"] > critical_point:                                          # interval partially meets condition
              NEW_INTERVALS.append({ "low": critical_point + 1, "high": interval_if_transform["high"] })  # EXCLUDE critical point

            # keep portion of non-transformed interval that defies condition
            if interval_if_no_transform["high"] <= critical_point:                                        # entire interval defies condition
              NEW_INTERVALS.append(interval_if_no_transform)
            elif interval_if_no_transform["low"] <= critical_point:                                       # interval partially defies condition
              NEW_INTERVALS.append({ "low": interval_if_no_transform["low"], "high": critical_point })    # INCLUDE critical point

          else:

            # keep portion of transformed interval that meets condition
            if interval_if_transform["high"] < critical_point:                                            # entire interval meets condition
              NEW_INTERVALS.append(interval_if_transform)
            elif interval_if_transform["low"] < critical_point:                                           # interval partially meets condition
              NEW_INTERVALS.append({ "low": interval_if_transform["low"], "high": critical_point - 1 })   # EXCLUDE critical point

            # keep portion of non-transformed interval that defies condition
            if interval_if_no_transform["low"] >= critical_point:                                         # entire interval defies condition
              NEW_INTERVALS.append(interval_if_no_transform)
            elif interval_if_no_transform["high"] >= critical_point:                                      # interval partially defies condition
              NEW_INTERVALS.append({ "low": critical_point, "high": interval_if_no_transform["high"] })   # INCLUDE critical point

      # merge overlapping intervals
      NEW_INTERVALS.sort(key=lambda interval: interval["low"])
      MERGED_INTERVALS = []
      for interval in NEW_INTERVALS:
        if not MERGED_INTERVALS or MERGED_INTERVALS[-1]["high"] < interval["low"] - 1:
          MERGED_INTERVALS.append(interval)
        else:
          MERGED_INTERVALS[-1]["high"] = interval["high"]

      if DISPLAY_EXTRA_INFO:
        print(f"NUMBER OF INTERVALS ON INSTRUCTION {i}: {len(MERGED_INTERVALS)}")
      INTERVALS = MERGED_INTERVALS

    # count the numbers represented by the intervals
    output = 0
    for interval in INTERVALS:
      output += interval["high"] - interval["low"] + 1
    return output


# TEST CASES

test_num = [1]
test_input = None
test_expected = None
func = NAME_OF_FUNC_HERE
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

sample_input = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""

# Test case 1
test_input = {
  'part': 1,
  'input_str': sample_input,
  'DEBUG': True,
}
test_expected = 3545
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 2
test_input = {
  'part': 1,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = 7647170
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 3
test_input = {
  'part': 2,
  'input_str': sample_input,
  'DEBUG': True,
}
test_expected = len([412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507])
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 4
test_input = {
  'part': 2,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = 210288458120528
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)