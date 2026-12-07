"""

--- Day 4: Perilous Pier ---

The ever-growing train slowly rolls to a stop near an array of shipping containers at the top secret North Pole port. Although these containers surely hold many useful things, the Elves are specifically looking for a shipment of parabolas.

The shipping containers are normally well-organized, but things have fallen into mild disarray due to the recent weather. Even the barcodes on the shipping containers have been too damaged to read clearly!

You'll need to repair the shipping container barcodes before you can track down the parabolas. You go to make a list of all of the existing barcodes, but one of the Elves seems to have anticipated this situation and has already put together the list (your puzzle input) for you.

Each line of text in the list represents a single barcode. Barcodes consist of an ordered list of any of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).

However, none of the barcodes are in good condition, and parts of the barcodes can't be read at all; whenever a color can't be determined, a question mark (?) is given instead.

For example:

rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???

Because of the damage, all of the barcodes need to be reprinted. There is a barcode printer available, but it costs money to use due to a licensing agreement nobody can quite remember.

Strangely, the barcode printer charges money per instruction and not based on the length of the barcode being printed. Each instruction consists of a single color, and once you push "print", it will repeat that list of instructions until it has produced a barcode of the desired length. (Once a barcode is printed, the printer's memory is cleared automatically, so you can't reuse instructions between barcodes.)

So, to produce the barcode rgbrgbrgbr, you could provide the printer with the instructions rgbrgbrgbr, but that would be more expensive than necessary. Instead, you'll need to give it the shortest sequence of instructions possible. If you provide the printer with merely rgb, then it will repeat that sequence until the correct length is reached, producing exactly the desired output of rgbrgbrgbr (the final gb or any future rgbs are cut off automatically). So, the fewest instructions you could give the barcode printer to produce rgbrgbrgbr is 3.

The next barcode, ?rv, contains an illegible color. These colors probably weren't important anyway, so you can have the barcode printer produce any color you like in those positions. So, while instructions like orv would cause the barcode to produce output matching the two known colors in the correct positions, you can be more efficient; the instructions vr would cost only 2 and produce the barcode vrv (cutting off the next rvrvrvr...), matching all of the known colors in the barcode you're trying to replace.

The barcode o??v???y requires a minimum of five instructions to reproduce, such as ovyvo. These instructions would cause the barcode printer to produce ovyvoovy.

The barcode ??bg?v?? requires a minimum of four instructions; one way to do this is with bvbg, producing bvbgbvbg.

The barcode ??b????? requires a minimum of one instruction, b, which produces bbbbbbbb.

The fully-illegible barcode ??? can be replaced by sending the printer any instructions, so the minimum number of required instructions is one (like, for example, r, which would produce rrr).

So, in this example, the total number of instructions required to produce every barcode is 16 (3 + 2 + 5 + 4 + 1 + 1).

Figure out the fewest number of instructions required to reprint each barcode in the list. What is the total number of required instructions?


--- Part Two ---

You give the Elves the barcode printer instructions, but there seems to have been a miscommunication. That document they gave you wasn't a list of barcodes - it was one barcode. They aren't sure how all the random newlines got in there.

Start by removing all of the newlines in your document; this will leave you with the actual, very long barcode that needs reprinting. For example, suppose you were originally given this document:

rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r

Removing the extra whitespace leaves you with this long barcode:

rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r
You still need to find the shortest sequence of instructions which causes the printer to eventually produce the barcode. In this example, this requires a minimum of 16 instructions, such as rrovbrgogryybvro.

What is the fewest number of instructions required to reprint the single giant barcode?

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

def find_minimum_repeated_chunk_in_str_with_wildcards(part, input_str, DEBUG = False, *args):

  # PARSE INPUT DATA

  input_arr = input_str.split('\n')


  # CONSTANTS

  ANY = "?"


  # UTILITY FUNCTIONS

  def solve_line(line):
    for chunk_len in range(1, len(line) + 1):
      
      if chunk_len == len(line):                              # worst-case scenario
        return len(line)

      constraints = [ c for c in line[:chunk_len] ]           # set constraints based on first chunk
      curr_chunk_idx = chunk_len                              # skip past first chunk
      fail = False
      
      while not fail and curr_chunk_idx < len(line):
        for i in range(chunk_len):
          if curr_chunk_idx + i == len(line):                 # oob
            break
          curr_char = line[curr_chunk_idx + i]
          if curr_char != ANY and constraints[i] != ANY and curr_char != constraints[i]:    # conflict
            fail = True
            break
          if curr_char != ANY:
            constraints[i] = curr_char
        curr_chunk_idx += chunk_len
      
      if not fail:                                            # found shortest chunk
        if DEBUG:
          print(f"Line: {line}")
          print(f"Chunk must be: {"".join(constraints)}")
          print("---")
        return chunk_len


  # ANALYZE

  TIME_AT_START = time.time()

  if part == 1:                                               # PART 1: ADD UP SOLUTIONS FOR EACH LINE

    output = 0
    for line in input_arr:
      output += solve_line(line)
    return output

  else:                                                       # PART 2: COMBINE ALL LINES INTO ONE, AND SOLVE

    return solve_line("".join(input_arr))


# TEST CASES

test_num = [1]
test_input = None
test_expected = None
func = find_minimum_repeated_chunk_in_str_with_wildcards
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

sample_input = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

sample_input2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""

# Test case 1
test_input = {
  'part': 1,
  'input_str': sample_input,
  'DEBUG': True,
}
test_expected = 3 + 2 + 5 + 4 + 1 + 1
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 2
test_input = {
  'part': 1,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = 8139
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 3
test_input = {
  'part': 2,
  'input_str': sample_input2,
  'DEBUG': True,
}
test_expected = 16
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 4
test_input = {
  'part': 2,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = 1687
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)