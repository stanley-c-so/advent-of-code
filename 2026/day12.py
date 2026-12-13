"""

--- Day 12: Unfathomable Workshop ---
At long last, the very long train rolls into the station outside Santa's workshop. The only thing left to do is to bring all the supplies you've collected inside. One of the workshop Elves asks if you could please just bring everything to the receiving department in the back of the workshop so that it can be sorted.

Before you can grab anything from the train, another Elf hands you a schematic of the workshop (your puzzle input). The fact that it's a schematic and not a map is already cause for concern; apparently, you can't actually run an operation of this scale in a normal workshop, and so some recent discoveries in space-warping technology have been implemented.

The schematic describes different types of rooms; each room type has a single-character name and can be deployed any number of times in either recursive mode (shown first after each room name) or mundane mode (shown second after each room name).

A room deployed in recursive mode acts like a template which is automatically filled with other rooms. The diagram consists of a square grid of characters; each character corresponds to the name of a type of room to deploy in that position.

A room deployed in mundane mode takes on the shape shown in the second diagram below the room's name. The diagram consists of a square grid of either walls (#) or empty space (.). Every room deployed in mundane mode has a single opening along each of its four outer walls; these act as doorways through which adjacent rooms can be accessed.

For example:

Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##

In both this example and your actual input, the entire workshop consists of a single instance of room T (room names are case-sensitive) deployed in recursive mode.

If you were to immediately deploy (in mundane mode) each room requested by room T, room T's 5x5 map of room names would expand into a 25x25 map of walls and floors:

##.####.####.####.####.##
###.##..####..###..####.#
..#....#....#....#....#..
#.#####..##..###..###.###
##.####.####.####.####.##
##.####.####.####.####.##
#..#####.##..#####.###..#
..#....#....#....#....#..
##..##.#####..##.####..##
##.####.####.####.####.##
##.####.####.####.####.##
##..###..###..##..####..#
..#....#....#....#....#..
#...##...##..####..##...#
##.####.####.####.####.##
##.####.####.####.####.##
##..###..###..##..#####.#
..#....#....#....#....#..
#..###..###..####..##.###
##.####.####.####.####.##
##.####.####.####.####.##
###.####.###..####.###..#
..#....#....#....#....#..
#.####.####..###.####..##
##.####.####.####.####.##

You can enter the workshop by starting on any empty space in the leftmost column. The receiving department in the back of the workshop can be reached by ending on any empty space in the rightmost column. Because many items from the train are quite heavy, you'll need to find the path that takes the fewest steps; because many items from the train are quite bulky, you can only step up, down, left, or right.

In the above map, the fewest steps to start on the leftmost column and reach the rightmost column is 40. One way to do that is marked here with the starting position as S and each step taken as O:

##.####.####.####.####.##
###.##..####..###..####.#
..#....#....#....#....#..
#.#####..##..###..###.###
##.####.####.####.####.##
##.####.####.####.####.##
#..#####.##..#####.###..#
..#....#....#....#....#..
##..##.#####..##.####..##
##.####.####.####.####.##
##.####.####.####.####.##
##..###..###..##..####..#
SO#OOOO#OOOO#....#OOOO#OO
#OOO##OOO##OO####OO##OOO#
##.####.####O####O####.##
##.####.####O####O####.##
##..###..###OO##OO#####.#
..#....#....#OOOO#....#..
#..###..###..####..##.###
##.####.####.####.####.##
##.####.####.####.####.##
###.####.###..####.###..#
..#....#....#....#....#..
#.####.####..###.####..##
##.####.####.####.####.##

However, this alone wouldn't give the workshop enough space. Instead, you'll need to first perform recursive expansion.

To perform recursive expansion, replace each room name in your current map with an entire copy of that room deployed in recursive mode. Because you start with a recursive deployment of room T, your initial map (before any recursive expansions have been performed) consists of the first diagram immediately below Room "T": in your schematic.

So, in this example, you would start with this map:

92tt9
2929t
TTt2T
ttt29
99t9t

After a single recursive expansion, you would have this much larger map:

9222992299t9tt9t9tt992229
ttt9t222t29t2tt9t2ttttt9t
t2ttt222t2t9t9tt9t9tt2ttt
t9t299t222tt22ttt22tt9t29
9tt9t292299tt299tt299tt9t
92299922299229992229t9tt9
222t2ttt9t222t2ttt9t9t2tt
222t2t2ttt222t2t2tttt9t9t
9t222t9t299t222t9t29tt22t
292299tt9t292299tt9t9tt29
92tt992tt9t9tt99229992tt9
2929t2929t9t2tt222t22929t
TTt2TTTt2Tt9t9t222t2TTt2T
ttt29ttt29tt22t9t222ttt29
99t9t99t9t9tt292922999t9t
t9tt9t9tt9t9tt99229992229
9t2tt9t2tt9t2tt222t2ttt9t
t9t9tt9t9tt9t9t222t2t2ttt
tt22ttt22ttt22t9t222t9t29
9tt299tt299tt29292299tt9t
9222992229t9tt992229t9tt9
ttt9tttt9t9t2ttttt9t9t2tt
t2tttt2tttt9t9tt2tttt9t9t
t9t29t9t29tt22tt9t29tt22t
9tt9t9tt9t9tt299tt9t9tt29

To get the final map, after all recursive expansions have been performed, you will still need to perform the final step of deploying all rooms shown in your map in mundane mode. In the above example, performing a single recursive expansion leaves you with a 25x25 map; deploying all of those rooms in mundane mode would then leave you with a 125x125 map! Merely the top-left corner of that map is shown here:

##.####.####.####.####.####.####.####.####.####.####.####.####.####.## -->
###.##..###..###..#####.####.##..###..#####.####.###..####.###..###..#
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..
#.#####..###..###..##.####.#####..###..##.####.####..###.####..###..##
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   M
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   o
##..###..###..####.###..##..###..###..####..##..#####.###..##..####..#   r
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..   e
#..###..###..###.####..####..###..###..##..####..##.####..####..##..##
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   m
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   a
##..##..####..###..###..##..###..###..####..##..####..####.###..####.#   p
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..
#..####..##..###..###..####..###..###..##..####..##..###.####..###.###   t
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   h
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   i
##..####.###..##..#####.####.###..##..###..###..####..###..##..###..##   s
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..
#..###.####..####..##.####.####..####..###..###..##..###..####..###..#   w
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   a
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   y
###.###..###..####.###..##..#####.##..###..#####.####.###..###..##..##   !
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..
#.####..###..###.####..####..##.#####..###..##.####.####..###..####..#
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##
##.####.####.####.####.####.####.####.####.####.####.####.####.####.## -->
                                                                      
|                                                                    |
V                         More map this way!                         V

Of course, this is still not enough space. Instead, you will need to start with a recursive deployment of room T, perform a total of eight recursive expansions, and then deploy every room in mundane mode.

In this example, after no recursive expansions you would be left with a 25x25 map, after one recursive expansion you would be left with a 125x125 map, but after all eight recursive expansions you would be left with a 9765625x9765625 map!

Merely the top-left corner of that massive map is shown here:

##.####.####.####.####.####.####.####.####.####.####.####.####.####.## -->
###.##..###..###..#####.####.##..###..#####.####.####.##..###..#####.#
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..
#.#####..###..###..##.####.#####..###..##.####.####.#####..###..##.###
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   M
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   o
##..###..###..####.###..##..###..###..####..##..###..###..###..####..#   r
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..   e
#..###..###..###.####..####..###..###..##..####..###..###..###..##..##
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   m
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   a
##..##..####..###..###..##..###..###..####..##..###..###..###..####..#   p
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..
#..####..##..###..###..####..###..###..##..####..###..###..###..##..##   t
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   h
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   i
##..####.###..##..#####.####.###..##..###..###..#####.###..##..###..##   s
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..
#..###.####..####..##.####.####..####..###..###..##.####..####..###..#   w
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   a
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   y
###.###..###..####.###..##..#####.##..###..#####.##..#####.##..###..##   !
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..
#.####..###..###.####..####..##.#####..###..##.#####..##.#####..###..#
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##
##.####.####.####.####.####.####.####.####.####.####.####.####.####.## -->
                                                                      
|                                                                    |
V                         More map this way!                         V

Once you have your fully-expanded map, you need to find the fewest steps required to get from any position in the leftmost column (the front door) to any position in the rightmost column (the receiving department). In the above example, this would take 19472200 steps.

Start with a recursive deployment of room T, perform a total of eight recursive expansions, and then deploy every room on your resulting map in mundane mode. Then, what is the fewest steps required to get from any empty space in the leftmost column to any empty space in the rightmost column?


--- Part Two ---

As you walk through the rooms of the seemingly-endless workshop, you pass Elves working at all sorts of different stations making all sorts of different presents. It's a good thing you got here when you did; many of them really do seem like they're running low on supplies.

The Elves making the drum sets and weather books are almost out of thunder.

The Elves making the candles and soaps are short on petrichor.

The Elves making the science kits, computers, and magic wands are clearly in need of more neutrinos, magic smoke, and pixie dust.

The Elves making the dice for board games and tabletop role-playing games seem certain that they have no more quantum uncertainty.

The Elves making the very cool math and art projects are clearly lacking enough parabolas and pi.

There is even a group of Elves making fancy sensors, clocks, and memory units out of their limited stash of time crystals!

You and the Elves from the train finally reach the receiving department after walking for what feels like forever. As you look around the department, it seems like the one thing they have plenty of is Christmas magic. You just need to deliver everything else.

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

stdout.reconfigure(encoding="utf-8")                                        # NEEDED FOR █│─┌┐└┘╱╲├┤┬┴┼

# OPTIONAL VARIABLES
DISPLAY_EXTRA_INFO = True
# DISPLAY_EXTRA_INFO = False

def find_distance_to_cross_large_recursive_map(part, input_str, DEBUG = False, *args):

  # CONSTANTS
    
  DELTAS = {
    "U": (-1, 0),
    "D": (+1, 0),
    "L": (0, -1),
    "R": (0, +1),
  }

  CONNECTS_UP = { "│", "└", "┘", "╱", "╲", "├", "┤", "┴", "┼" }
  CONNECTS_DOWN = { "│", "┌", "┐", "╱", "╲", "├", "┤", "┬", "┼" }
  CONNECTS_LEFT = { "─", "┐", "┘", "╱", "╲", "┤", "┬", "┴", "┼" }
  CONNECTS_RIGHT = { "─", "┌", "└", "╱", "╲", "├", "┬", "┴", "┼" }

  MEGAMAP_ROOM = "T"                                                        # as specified by the problem

  NUM_RECURSIONS = 8                                                        # as specified by the problem


  # PARSE INPUT DATA

  ROOMS = {
    room_data[0][6]: {
      "recursive": [[c for c in row] for row in room_data[1].split("\n")],
      "mundane": [[c for c in row] for row in room_data[2].split("\n")],
    }
  for room_data in [ room_data.split('\n\n') for room_data in input_str.split('\n\n\n') ] }

  assert MEGAMAP_ROOM in ROOMS, f"ERROR: DID NOT PARSE ROOM '{MEGAMAP_ROOM}'"


  # DERIVED CONSTANTS

  S = len(ROOMS[MEGAMAP_ROOM]["mundane"])

  COORDS_BY_ENTRY_ID = {
    "U": (0, S // 2),
    "L": (S // 2, 0),
    "R": (S // 2, S - 1),
    "D": (S - 1, S // 2),
  }

  EXIT_ID_BY_COORDS = {                                                     # This is based on the key observation that at every level,
                                                                            # the rooms degenerate to a representation that assumes
                                                                            # the entrances and exits for the tile are always at the
                                                                            # middle of the edges, if a connection in that direction
                                                                            # exists at all. This is true from inspection at the mundane
                                                                            # level, and empirically verified to be true with some
                                                                            # investigation (and enforced as an invariant in code) at
                                                                            # every level of recursion.
    (-1, S // 2): "U",
    (S // 2, -1): "L",
    (S // 2, S): "R",
    (S, S // 2): "D",
  }


  # DATA STRUCTURES

  COST_DATA_BY_LEVEL = [                                                    # pre-fill every level's data for each room, for each dir.
                                                                            # this means after a given number of recursions (base
                                                                            # recursive counts as a "level of recursion"), for a given
                                                                            # room_id, we want to know what it would cost to step from
                                                                            # a given directional entry "port" of that room to the exit
                                                                            # "port" of that room (+1 to step through).
                                                                            # e.g. [ { "T": {"U": {}, "D": {}, "L": {}, "R": {} } } ]

    {
      room_id: {
        entry_id: {}
        for entry_id in COORDS_BY_ENTRY_ID.keys()
      }
      for room_id in ROOMS
    }
    for _ in range(NUM_RECURSIONS + 2)                                      # +2 accounts for mundane level + base recursive level
  ]


  # UTILITY FUNCTION

  def draw(MAP, label):
    print(f"{label}:")
    for row in MAP:
      print("".join(row))
    print("---")


  # ANALYZE

  TIME_AT_START = time.time()
  if not DEBUG: print('RUNNING PART 2 ANALYSIS (PLEASE WAIT)...')


  # Step 1: calculate the cost at the mundane level with simple BFS
  
  MUNDANE_COSTS = COST_DATA_BY_LEVEL[0]                                     # save reference, and modify it
  for room_id in ROOMS:
    for entry_id in DELTAS.keys(): # "U", "D", "L", "R"
      MUNDANE_MAP = ROOMS[room_id]["mundane"]
      VISITED = set()
      Q = deque()
      Q.append((COORDS_BY_ENTRY_ID[entry_id], 0))
      while Q:
        ((r, c), moves) = Q.popleft()
        if (r, c) in VISITED: continue
        VISITED.add((r, c))

        # if you crossed through another port
        if (r, c) in EXIT_ID_BY_COORDS and EXIT_ID_BY_COORDS[(r, c)] != entry_id:
          exit_id = EXIT_ID_BY_COORDS[(r, c)]
          MUNDANE_COSTS[room_id][entry_id][exit_id] = moves
          continue

        for (dr, dc) in DELTAS.values():
          nr, nc = r + dr, c + dc
          if ((nr, nc) in EXIT_ID_BY_COORDS) or \
          (0 <= nr < S and 0 <= nc < S and MUNDANE_MAP[nr][nc] != "#"):     # allow for oob only if (nr, nc) in EXIT_ID_BY_COORDS
            Q.append(((nr, nc), moves + 1))


  # Step 2: for every level of recursion (including base recursive map), since we are now looking at the recursive
  # map configuration instead of the mundane map, we need to simplify what that coordinate's tile's map at the level
  # immediately below actually allows you to do.
  #
  # also, we know empirically (and the invariant is enforced in our code) that every room at the level below can only
  # allow entry/exit from the center spot along their edges, if at all. we refer to those as "ports". for example,
  # if we expect to enter a room from the top and exit through the right, it could only do so from the middle of the top
  # edge, and through the middle of the right edge.
  #
  # in short, every room at the level below effectively compresses down to one of several categories:
  #
  # █ does not connect any of the 4 "ports"; this is a "block" because you have no reason to ever enter this room
  # │ connects the top and bottom port only
  # ─ connects the left and right port only
  # ┌ connects the bottom and right port only
  # ┐ connects the bottom and left port only
  # └ connects the top and right port only
  # ┘ connects the top and left port only
  # ╱ connects the top and left ports, and, separately, connects the bottom and right ports
  # ╲ connects the top and right ports, and, separately, connects the bottom and left ports
  # ├ connects the top, bottom, and right ports only
  # ┤ connects the top, bottom, and left ports only
  # ┬ connects the bottom, left, and right ports only
  # ┴ connects the top, left, and right ports only
  # ┼ connects all 4 ports

  # given a specific room_id at a specific recursion level, looks at the port-to-port connections that are even possible
  # (regardless of cost), and uses that to compress the room down to one symbol.
  def compress_room(room_id, recursion_level):
    connections = COST_DATA_BY_LEVEL[recursion_level][room_id]
    connections_U = connections["U"].keys()
    connections_D = connections["D"].keys()
    connections_L = connections["L"].keys()
    if len(connections_U) == 3:
      return "┼"
    elif len(connections_U) == 2:
      if "D" not in connections_U:
        return "┴"
      elif "L" not in connections_U:
        return "├"
      else:
        assert "R" not in connections_U, f"WTF"
        return "┤"
    elif len(connections_U) == 1:
      if "D" in connections_U:
        return "│"
      elif "L" in connections_U:
        if "R" in connections_D:
          return "╱"
        else:
          return "┘"
      else:
        assert "R" in connections_U, f"WTF"
        if "L" in connections_D:
          return "╲"
        else:
          return "└"
    else:
      assert len(connections_U) == 0, f"WTF"
      if len(connections_D) == 2:
        return "┬"
      elif len(connections_D) == 1:
        if "L" in connections_D:
          return "┐"
        else:
          assert "R" in connections_D, f"WTF"
          return "┌"
      else:
        assert len(connections_D) == 0, f"WTF"
        if "R" in connections_L:
          return "─"
        else:
          return "█"

  # we can look at a room's recursive map, compress each constituent room (from the level below) using the compressing
  # function above, and end up with a "COMPRESSED_MAP". but even then, there are a lot of connections that might not make
  # sense. for example:
  # 
  # Room T at recursion level 1 (base recursive map):
  # █╱╲╲█
  # ╱█╱█╲
  # ┼┼╲╱┼
  # ╲╲╲╱█
  # ██╲█╲
  #
  # consider MAP[0][2], which is ╱, which is ┘ + ┌. but to its left is █, so the ┘ portion of it is meaningless.
  # similarly, below it is another █, so the ┌ portion is also meaningless. so this tile actually becomes █.
  #
  # consider MAP[2][0], which is ┼. Above it is a ╱ that degenerates to █, and below it is ╲ that degenerates to █,
  # so this tile actually becomes ─.
  #
  # final result of degenerated Room T at recursion level 1:
  # █████
  # █████
  # ──┐┌─
  # ██└┘█
  # █████
  #
  # and we empirically check to see if any of the non-center edge tiles are anything other than █ (and it turns out they never are!)
  def degenerate_compressed_map(MAP):

    # helper gets called repeatedly, tracking if a change was ever made. once no more changes, it stops.
    def helper():
      changed = False
      for r in range(S):
        for c in range(S):
          id = MAP[r][c]

          # if current tile does not connect up, degenerate the neighbor above
          # (by removing its downward connection)
          if r > 0 and id not in CONNECTS_UP:
            if MAP[r - 1][c] in { "│", "┌", "┐" }:
              MAP[r - 1][c] = "█"                                           # connection totally broken
              changed = True
            elif MAP[r - 1][c] in { "╱", "┤" }:
              MAP[r - 1][c] = "┘"
              changed = True
            elif MAP[r - 1][c] in { "╲", "├" }:
              MAP[r - 1][c] = "└"
              changed = True
            elif MAP[r - 1][c] == "┬":
              MAP[r - 1][c] = "─"
              changed = True
            elif MAP[r - 1][c] == "┼":
              MAP[r - 1][c] = "┴"
              changed = True

          # if current tile does not connect down, degenerate the neighbor below
          # (by removing its upward connection)
          if r < S - 1 and id not in CONNECTS_DOWN:
            if MAP[r + 1][c] in { "│", "└", "┘" }:
              MAP[r + 1][c] = "█"                                           # connection totally broken
              changed = True
            elif MAP[r + 1][c] in { "╱", "├" }:
              MAP[r + 1][c] = "┌"
              changed = True
            elif MAP[r + 1][c] in { "╲", "┤" }:
              MAP[r + 1][c] = "┐"
              changed = True
            elif MAP[r + 1][c] == "┴":
              MAP[r + 1][c] = "─"
              changed = True
            elif MAP[r + 1][c] == "┼":
              MAP[r + 1][c] = "┬"
              changed = True

          # if current tile does not connect left, degenerate the neighbor to the left
          # (by removing its rightward connection)
          if c > 0 and id not in CONNECTS_LEFT:
            if MAP[r][c - 1] in { "─", "└", "┌" }:
              MAP[r][c - 1] = "█"                                           # connection totally broken
              changed = True
            elif MAP[r][c - 1] in { "╱", "┴" }:
              MAP[r][c - 1] = "┘"
              changed = True
            elif MAP[r][c - 1] in { "╲", "┬" }:
              MAP[r][c - 1] = "┐"
              changed = True
            elif MAP[r][c - 1] == "├":
              MAP[r][c - 1] = "│"
              changed = True
            elif MAP[r][c - 1] == "┼":
              MAP[r][c - 1] = "┤"
              changed = True

          # if current tile does not connect right, degenerate the neighbor to the right
          # (by removing its leftward connection)
          if c < S - 1 and id not in CONNECTS_RIGHT:
            if MAP[r][c + 1] in { "─", "┘", "┐" }:
              MAP[r][c + 1] = "█"                                           # connection totally broken
              changed = True
            elif MAP[r][c + 1] in { "╱", "┬" }:
              MAP[r][c + 1] = "┌"
              changed = True
            elif MAP[r][c + 1] in { "╲", "┴" }:
              MAP[r][c + 1] = "└"
              changed = True
            elif MAP[r][c + 1] == "┤":
              MAP[r][c + 1] = "│"
              changed = True
            elif MAP[r][c + 1] == "┼":
              MAP[r][c + 1] = "├"
              changed = True

      return changed
    
    while helper():
      pass

    # enforce invariant: that the degenerate map only has edge connections in the middle of the edges, if at all
    # (i.e. it does NOT have edge connections on non-middle tiles)
    for c in range(S):
      if c == S // 2: continue
      assert MAP[0][c] not in CONNECTS_UP, f"ERROR: NON-CENTRAL TILE AT {0},{c}: {MAP[0][c]} CONNECTS UP!"
      assert MAP[S - 1][c] not in CONNECTS_DOWN, f"ERROR: NON-CENTRAL TILE AT {S - 1},{c}: {MAP[S - 1][c]} CONNECTS DOWN!"
    for r in range(S):
      if r == S // 2: continue
      assert MAP[r][0] not in CONNECTS_LEFT, f"ERROR: NON-CENTRAL TILE AT {r},{0}: {MAP[r][0]} CONNECTS LEFT!"
      assert MAP[r][S - 1] not in CONNECTS_RIGHT, f"ERROR: NON-CENTRAL TILE AT {r},{S - 1}: {MAP[r][S - 1]} CONNECTS RIGHT!"
    
    return MAP


  # now, finally, we get to the main engine of the solution: at every level of recursion, analyze each room:
  # - look at its constituent rooms, compress them into symbols, and you get a COMPRESSED_MAP.
  # - simplify that map by breaking off connections that lead to blocks, and you get a DEGENERATED_MAP. (also confirms 4-port invariant.)
  # - BFS through the DEGENERATED_MAP *starting from and ending past the 4 ports only*, calculating travel costs along the way.
  for recursion_level in range(1, (NUM_RECURSIONS + 1) + 1):
    for room_id in ROOMS:

      cost_data = COST_DATA_BY_LEVEL[recursion_level - 1]
      MAP = ROOMS[room_id]["recursive"]
      COMPRESSED_MAP = [[compress_room(r_id, recursion_level - 1) for r_id in row] for row in MAP]
      DEGENERATED_MAP = degenerate_compressed_map(deepcopy(COMPRESSED_MAP))

      if DEBUG and DISPLAY_EXTRA_INFO and recursion_level < 4:
        draw(COMPRESSED_MAP, f"{room_id} | Recursion level {recursion_level} | COMPRESSED")
        draw(DEGENERATED_MAP, f"{room_id} | Recursion level {recursion_level} | DEGENERATED")
  
      # invariant confirmed, if we survive the degenerate_compressed_map call: in the degenerate map, each room has only the 4
      # central ports open.

      # BFS WITH "COSTS" INSTEAD OF MOVES
      for starting_entry_id in DELTAS:
        (sr, sc) = COORDS_BY_ENTRY_ID[starting_entry_id]                    # this is your starting room coords...
        if DEGENERATED_MAP[sr][sc] == "█": continue
        Q = deque()
        Q.append(((sr, sc), starting_entry_id, 0))                          # ...but at the recursive level, you need to care about
                                                                            # *which port within the starting room* you started at too

        VISITED = {}                                                        # technically we should check for the possibility of reaching
                                                                            # a visited coord but in fewer moves - even though in our data
                                                                            # this never happens - so we use a dict instead of a set


        while Q:
          ((r, c), entry_id, total_cost) = Q.popleft()
          if (r, c) in VISITED and VISITED[(r, c)] <= total_cost: continue  # see note above
          VISITED[(r, c)] = total_cost

          # if you crossed through another port
          if (r, c) in EXIT_ID_BY_COORDS:
            exit_id = EXIT_ID_BY_COORDS[(r, c)]
            COST_DATA_BY_LEVEL[recursion_level][room_id][starting_entry_id][exit_id] = total_cost
            continue

          # it's probably slightly inefficient under the hood to keep redeclaring these constants here
          # instead of once globally, but because they're only used immediately after this, i put them here
          # for proximity
          CONNECTION_DIRS_BY_SYMBOL = {
            "█": {  },
            "│": { "U": { "D" }, "D": { "U" } },
            "─": { "L": { "R" }, "R": { "L" } },
            "┌": { "D": { "R" }, "R": { "D" } },
            "┐": { "D": { "L" }, "L": { "D" } },
            "└": { "U": { "R" }, "R": { "U" } },
            "┘": { "U": { "L" }, "L": { "U" } },
            "╱": { "U": { "L" }, "L": { "U" }, "D": { "R" }, "R": { "D" } },
            "╲": { "U": { "R" }, "R": { "U" }, "D": { "L" }, "L": { "D" } },
            "├": { "U": { "D", "R" }, "D": { "U", "R" }, "R": { "U", "D" } },
            "┤": { "U": { "D", "L" }, "D": { "U", "L" }, "L": { "U", "D" } },
            "┬": { "D": { "L", "R" }, "L": { "D", "R" }, "R": { "D", "L" } },
            "┴": { "U": { "L", "R" }, "L": { "U", "R" }, "R": { "U", "L" } },
            "┼": { "U": { "D", "L", "R" }, "D": { "U", "L", "R" }, "L": { "U", "D", "R" }, "R": { "U", "D", "L" } },
          }
          OPPOSITE_ENTRY_IDS = {
            "U": "D",
            "D": "U",
            "L": "R",
            "R": "L",
          }
          constituent_id = DEGENERATED_MAP[r][c]
          curr_room_id = MAP[r][c]
          for exit_id in CONNECTION_DIRS_BY_SYMBOL[constituent_id][entry_id]:
            dr, dc = DELTAS[exit_id]
            nr, nc = r + dr, c + dc
            assert exit_id in cost_data[curr_room_id][entry_id], f"ERROR: exit_id {exit_id} NOT IN {cost_data[curr_room_id]} AT {entry_id}"
            cost = cost_data[curr_room_id][entry_id][exit_id]
            if ((nr, nc) in EXIT_ID_BY_COORDS) \
            or (0 <= nr < S and 0 <= nc < S):                               # allow for oob only if (nr, nc) in EXIT_ID_BY_COORDS
              Q.append((
                (nr, nc),
                OPPOSITE_ENTRY_IDS[exit_id],                                # e.g. if you exit at R, you will enter the next room from L
                total_cost + cost,
              ))

  if not DEBUG: print(f"(RUN TOOK {(time.time() - TIME_AT_START)} SECS)")
  
  STARTING_EDGE = "L"                                                       # as specified by the problem
  ENDING_EDGE = "R"                                                         # as specified by the problem
  traversal_cost = COST_DATA_BY_LEVEL[-1][MEGAMAP_ROOM][STARTING_EDGE][ENDING_EDGE]

  return traversal_cost - 1                                                 # traversal_cost assumes you cross through the final port,
                                                                            # due to how we store the travel costs in the data structure.
                                                                            # but here, the problem says you can stop at the final edge,
                                                                            # so subtract 1 from the final number.


# TEST CASES

test_num = [1]
test_input = None
test_expected = None
func = find_distance_to_cross_large_recursive_map
skipped_tests = set([ 2 ])
skipped_tests = set([  ])
lowest_test = 0
highest_test = 0

FILENAME = pathlib.Path(__file__).name
FILENAME_SPLIT = FILENAME.split('.py')[0].split('day')
DAY_NUM = FILENAME_SPLIT[1] if len(FILENAME_SPLIT) > 1 else None
CURRENT_DIR = os.path.dirname(os.path.realpath(__file__))
INPUT_PATH = CURRENT_DIR + '\\' + (f"day{str(DAY_NUM).zfill(2)}-input.txt" if DAY_NUM else 'template-input.txt')
actual_input = open(INPUT_PATH, 'r').read()

sample_input = """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##"""

# Test case 1
test_input = {
  'part': 1,
  'input_str': sample_input,
  'DEBUG': True,
}
test_expected = 19472200
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)

# Test case 2
test_input = {
  'part': 1,
  'input_str': actual_input,
  'DEBUG': False,
}
test_expected = 834239268979600
test(func, test_input, test_expected, test_num, skipped_tests, lowest_test, highest_test)