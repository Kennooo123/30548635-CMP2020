""" config.py
 
"""

from enum import Enum

class Mode(Enum):
    RANDOM = 0,
    SEARCH = 1,
     # Add more options here

# class for search methods that can be used by ghosts returning.
class SearchMethod(Enum):
    BFS = 0     # breadth-first search added.
    DFS = 1     # depth-first search added.
    UNIFORM = 2     # uniform cost search added.
    GREEDY = 3      # greedy best-first search added.
    A_STAR = 4      # A* search added.

LOOP_DELAY = 500 # reduce this to speed-up the game. (Is in milliseconds)

# The code we have provided, creates two pacmen. Both of them select RANDOM headings.
# The length of the PACMEN_MODES array determines how many pacmen are created (and the content controls what mode the pacmen are in).
# You will want to change this when evaluating your approaches.
PACMEN_MODES = [Mode.SEARCH, Mode.SEARCH] # switch modes for pacmen

MAX_LIVES = 3

NUMBER_OF_PELLETS = 50

NUMBER_OF_GHOSTS = 7

# insert search method for ghosts returning to start.
GHOST_SEARCH_METHODS = [SearchMethod.BFS, SearchMethod.DFS, SearchMethod.UNIFORM, SearchMethod.GREEDY, SearchMethod.A_STAR]   # calls search method.

# insert search methods for pacmen in SEARCH mode for pellet search.
PACMEN_SEARCH_METHODS = [SearchMethod.A_STAR, SearchMethod.A_STAR]

PACMEN_AVOID_GHOSTS = True # turn feature on/off.
DANGER_RADIUS = 2   # sets cell danger radius around ghosts. 
DANGER_COST = 10    # sets cost of stepping into dangerous cell to 10, so uniform and A* will look for a cheaper route avoiding danger.

LEVEL = 1 

# see map.py for the different levels. We have provided you with 2 levels (you can create more).
if LEVEL == 0:
    NUMBER_OF_COLUMNS = 25
    NUMBER_OF_ROWS = 10
elif LEVEL == 1:
    NUMBER_OF_COLUMNS = 30
    NUMBER_OF_ROWS = 20
else:
    NUMBER_OF_COLUMNS = 30
    NUMBER_OF_ROWS = 20
