"""

--- Day 8: Word Pass ---

This mountain pass is the only entrance to a large underground neutrino collector, and so the Elves made sure to put a dedicated train station here for easy neutrino transportation.

To access the facility, you need to know a special word which acts as the password for the pass. The pass password word used to be too easy to guess, so now the Elves instead generate it anticryptographically from a seed and some parameters (your puzzle input). Once generated, you can pass the pass password word challenge by passing the pass password word to the pass facility warden.

The seed is a small string of letters that act as the starting point for the string extension algorithm. The algorithm lets you generate a much longer string of letters from the seed. The parameters tell you which letters in the much longer string are the actual password.

The algorithm extends the seed into a much longer string over a series of steps. Each step takes the string from the previous step as input and produces a new, longer string. (On step 1, there is no previous step, and so its input is the seed.)

On each step N (starting with N=1), find the N letters that start from the Nth letter in the string, and copy those letters in the reverse order to the end of the string. So, step 1 would use just the first letter of the string, step 2 would use the 2 letters starting with the 2nd letter in the string, step 3 would use the 3 letters starting with the 3rd letter in the string, and so on.

For example, suppose you had the following situation:

Seed: abcde
Password start: 60
Password length: 8

First, use the algorithm to extend the seed until it is long enough to contain the password. In this diagram, ^ points at the letters that are about to be copied, and v points at where those letters ended up (in reverse order) after that step completed:

Step 1:
abcde
^    v
abcdea

Step 2:
abcdea
 ^^   vv
abcdeacb

Step 3:
abcdeacb
  ^^^   vvv
abcdeacbedc

Step 4:
abcdeacbedc
   ^^^^    vvvv
abcdeacbedccaed

Step 5:
abcdeacbedccaed
    ^^^^^      vvvvv
abcdeacbedccaedebcae

Step 6:
abcdeacbedccaedebcae
     ^^^^^^         vvvvvv
abcdeacbedccaedebcaecdebca

Step 7:
abcdeacbedccaedebcaecdebca
      ^^^^^^^             vvvvvvv
abcdeacbedccaedebcaecdebcaaccdebc

Step 8:
abcdeacbedccaedebcaecdebcaaccdebc
       ^^^^^^^^                  vvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb

Step 9:
abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb
        ^^^^^^^^^                        vvvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde

Step 10:
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde
         ^^^^^^^^^^                               vvvvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd

Step 11:
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
          ^^^^^^^^^^^                                       vvvvvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
Once the string is long enough to contain the password, it can be read from the string based on the "Password start" and "Password length" parameters:

Password starting at 60th letter, 8 letters long:
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
                                                           ^^^^^^^^

So, in this example, the password is dceacbed.

Using the seed, password start, and password length given to you by the Elves, what is the password?


--- Part Two ---

The pass facility warden says the pass password word does not pass. The Elves look worried for a moment, but then realize they forgot to tell you about a recent change to the security protocol:

You need to add 100000000000000 to the "Password start" value.

So, using the same example as before:

Seed: abcde
Password start: 60
Password length: 8
The actual password start value you would need to use in this example is 100000000000060. After running the string extension algorithm a bit longer, you can find the correct password in the extended string by looking at the 8 letters starting with the 100000000000060th letter: edebcaac.

Add 100000000000000 to your password start. What is the new password?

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

def construct_long_string_from_seed(part, input_str, DEBUG = False, *args):

  # PARSE INPUT DATA

  input_arr = input_str.split('\n')

  SEED = input_arr[0].split(" ")[1]
  PW_START = int(input_arr[1].split(": ")[1])
  PW_LEN = int(input_arr[2].split(": ")[1])


  # ANALYZE

  TIME_AT_START = time.time()

  # if part == 1:                                                     # PART 1: PERFORM ACTUAL SIMULATION, AS NUMBERS ARE LOW
  if False:                                                           # (or, using part 2's simulation works as well!)

    string = [c for c in SEED]
    step = 1
    while len(string) < PW_START + PW_LEN - 1:
      start_idx = step - 1
      end_idx = start_idx + step
      new_string = string[start_idx : end_idx]
      while new_string: string.append(new_string.pop())
      step += 1
  
    return "".join(string[PW_START - 1 : PW_START - 1 + PW_LEN])

  else:                                                               # PART 2: CANNOT PERFORM FULL SIMULATION, AS NUMBERS ARE HIGH;
                                                                      # INSTEAD, TRACK ONLY THE RELEVANT DIGITS, TRACING THEM BACK
                                                                      # TO THE SEED, INSTEAD OF ACTUALLY BUILDING THE STRING ITSELF

    if part == 2: print('RUNNING PART 2 ANALYSIS (PLEASE WAIT)...')

    # INIT

    EXTRA_PW_START = 0 if part == 1 else 100000000000000

    # Find initial step value

    import z3
    
    o = z3.Optimize()
    
    n = z3.Int('n')

    o.minimize(n)
    o.add(n > 0)
    o.add(n * (n+1) >= (PW_START + EXTRA_PW_START + PW_LEN - 1 - len(SEED)) * 2)

    step = None

    if o.check() == z3.sat:
      model = o.model()
      solution = model[n].as_long()
      print(f"Solution to n(n+1)/2 >= {PW_START + EXTRA_PW_START + PW_LEN - 1 - len(SEED)} found:", solution)
      step = solution
    else:
      print("No solutions")

    assert step != None, f"ERROR: NO SOLUTION FOUND FOR INITIAL step VALUE"


    # UTILITY FUNCTIONS

    def summation(n):
      return n * (n + 1) // 2

    def pw_len_before_adding_on_step(n):
      return len(SEED) + summation(n - 1)

    def pw_len_after_adding_on_step(n):
      return pw_len_before_adding_on_step(n) + n

    def idx_vals_of_copied_portion_on_step(n):
      return pw_len_before_adding_on_step(n), pw_len_after_adding_on_step(n) - 1

    def idx_vals_of_source_portion_on_step(n):
      return (n - 1), (n - 1) + (n - 1)

    def src_idx_of_copied_idx_on_step(n, idx):
      copied_start_idx, copied_end_idx = idx_vals_of_copied_portion_on_step(n)
      assert copied_start_idx <= idx <= copied_end_idx, f"ERROR: idx {idx} NOT BETWEEN {copied_start_idx} AND {copied_end_idx}"
      distance_from_start = idx - copied_start_idx
      source_start_idx, source_end_idx = idx_vals_of_source_portion_on_step(n)
      return source_end_idx - distance_from_start


    # DATA STRUCTURES

    PW_SOURCE_INDICES = [None] * PW_LEN                             # holds index positions of the password
    for i in range(PW_LEN):
      PW_SOURCE_INDICES[i] = (PW_START + EXTRA_PW_START - 1) + i    # init with actual indices; update as you figure out their copy sources
                                                                    # NOTE: each index has to be handled separately, because sometimes
                                                                    # as you undo the copied portion, it cuts off in the middle of the
                                                                    # password index range


    # SIMULATE BACKWARD: WHEN AN INDEX IN THE PASSWORD GOES OUT OF BOUNDS AS YOU UNDO THE COPY,
    # DETERMINE THE SOURCE INDEX OF WHAT IT WAS RECENTLY COPIED FROM, AND UPDATE THE STORED INDEX VALUE

    while step:
      
      copied_start_idx, copied_end_idx = idx_vals_of_copied_portion_on_step(step)     # index values of the copied portion you're removing

      for i in range(len(PW_SOURCE_INDICES)):
        target_idx = PW_SOURCE_INDICES[i]
        if copied_start_idx <= target_idx <= copied_end_idx:                          # if password char index is in removed copy portion...
          PW_SOURCE_INDICES[i] = src_idx_of_copied_idx_on_step(step, target_idx)      # ...update it with its source index

      step -= 1

    SOLUTION = [ SEED[idx] for idx in PW_SOURCE_INDICES ]                             # now, all source indices should be in bounds of seed
    output = "".join(SOLUTION)
    
    print(f"Source indices for password: {PW_SOURCE_INDICES}")
    print(f"Corresponding characters from seed: {SOLUTION}")

    if part == 2: print(f"(RUN TOOK {(time.time() - TIME_AT_START)} SECS)")    
    return output


# TEST CASES

test_num = [1]
test_input = None
test_expected = None
func = construct_long_string_from_seed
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

sample_input = """Seed: abcde
Password start: 60
Password length: 8"""

# Test case 1
test_input = {
  'part': 1,
  'input_str': sample_input,
  'DEBUG': True,
}
test_expected = "dceacbed"
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 2
test_input = {
  'part': 1,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = "pbbkcsppkvwspbtv"
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 3
test_input = {
  'part': 2,
  'input_str': sample_input,
  'DEBUG': True,
}
test_expected = "edebcaac"
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 4
test_input = {
  'part': 2,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = "kpsctvwsckbtvwps"
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)