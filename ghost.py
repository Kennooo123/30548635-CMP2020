""" ghost.py

Contains the Ghost class

"""
import random
from pose import Direction, Pose
from agent import Agent
from collections import deque   # imports waiting list.
from config import SearchMethod # imports ghost search methods.

class Ghost(Agent):
    """ Class to represent the Ghost agents """
    
    def __init__(self, world, pose, direction=Direction.RIGHT, search_method=SearchMethod.BFS): #accepts method and stores it.
        super().__init__(world, pose, direction)        
        self.start_pose = pose              
        self.plan = []  # createde plan list to store steps for ghost returning home.
        self.search_method = search_method  # which method ghost will use to return.
        self.trips = 0              # number of return trips planned
        #stats for returning trips shown at the end of the game.
        self.cells_checked = 0      # cells the search method checked over all trips.
        self.path_length_total = 0  # total length of all planned routes
        self.ticks_returning = 0    # ticks spent walking home
    def find_next_heading(self):
        """Sets the direction to ghost should head in """
        if self.visible or (self.pose == self.start_pose):                 
            self.visible = True # when ghost reaches the start pose, it needs to be made visible again  
            self.plan = []  # plan clears once ghost arrives at start position.
            # The ghost trys to head towards a pacman that is within line-of-sight           
            self.direction = self.pacman_direction()
            
            # If the Ghost has not spotted pacman, it picks a random direction
            if -1 == self.direction:                  
                self.direction = self.select_random_heading()                           
        else: 
            # Ghost returning to start location after having eaten a pacman.
            self.ticks_returning += 1       # counts ticks returning.
            self.direction = self.return_home_direction()      # follows the plan to return to start.
                        
            
    def pacman_direction(self):
        """ Return the direction of a pacman if a pacman is within the ghost's line-of-sight.
            Otherwise returns -1.
        """
        for pacman in self.world.get_pacmen():
            if not pacman.is_visible():     # pacmen are now invisible so they cant be tracked by ghosts.
                continue
            # If the pacman is horizontally or vertically aligned to the ghost,        
            #    check if a wall is blocking the ghost's line-of-sight.
            if pacman.get_pose().x == self.pose.x or pacman.get_pose().y == self.pose.y:
                x = self.pose.x
                y = self.pose.y
                spotted = True
                while x != pacman.get_pose().x or y != pacman.get_pose().y:
                    if not self.world.is_xy_traversable(x, y):
                        # There is a wall in the way, so the ghost cannot see pacman
                        spotted = False
                        break # break out while loop
                        
                    # move the location being checked along by 1.
                    if x < pacman.get_pose().x:
                        x = x + 1
                    elif x > pacman.get_pose().x:
                        x = x - 1
                    elif y < pacman.get_pose().y:
                        y = y + 1
                    elif y > pacman.get_pose().y:
                        y = y - 1
                        
                if spotted: # spotted pacman, so head towards pacman
                    return self.location_heading(pacman.get_pose())
        # no pacmen can be seen
        return -1


    def location_heading(self, location):
        """ returns the direction this agent has to travel in to reach the provided location """
        next_direction = None
        if location.x > self.pose.x:
            next_direction = Direction.RIGHT
        elif location.x < self.pose.x:
            next_direction = Direction.LEFT
        elif location.y > self.pose.y:
            next_direction = Direction.DOWN
        elif location.y < self.pose.y:
            next_direction = Direction.UP
        
        return next_direction    

    
    def eat(self):
        """ if the ghost is visible and there are pacmen at the same location, 
            the ghost feeds on the pacmen.
        """
        if self.visible:
            pacmen = self.world.get_pacmen_at_loc(self.pose)
            for pacman in pacmen:
                if (pacman.is_visible()):
                    pacman.captured()
                    self.visible = False
                    self.plan = [] #clear plan when pacman is eaten so there can be a new plan for returning.
                    self.amount_eaten = self.amount_eaten + 1

    # added a Breadth-First Search algorithm, becuase BFS finds the shortest path home, and is optimal to the given environment - small, tile based grid where each movement costs the same.
    
    # revised previous method by splitting it into two - adding find_path(), the new BFS doesnt run after every tick, it only once per trip, doing far less work. Accomodates for further algorithms to be added later.
    
    """
    Generated by Anthropic Claude - Sonnet 5.5 , 25 Novemeber.
    Main prompt: write a BFS search for ghost returning home method
    Follow-up prompt: 1. modify this so that it can accomodate for dfs, uniform, greedy and a* in the future, but leave it as BFS for now. (partially overwritten)
                      2. Modify find_path so the cell it checks next depends on search_method attribute from config.py (overwritten)
                      3. Add DFS to find_path, and make it so that it can be chosen in config.py (overwritten)
                      4. Modify find_path so that it tracks the cost of each route, and returns the cheapest route if uniform cost search is selected in config.py
                      5. Add a manhattan distance helper and implement greedy.
                      6. implement A* search method.
                      7. refactor pick_next() to remove duplicated code.
    Checked against:
    
    Harman, H. (2026), Search (Lecture), Artificial Intelligence CMP2020-2627, University of Lincoln, 7th Oct.
    
    John DeNero, Dan Klein, Pieter Abbeel, and others (n.d.). Projects. [online] CS 188 Summer 2023. Available at: https://inst.eecs.berkeley.edu/~cs188/su23/projects/ [Accessed 25 Nov. 2026].
    
    Notes:
    
    (Main: return_home_direction() and find_path() were both generated as one.)
    (4. step_cost and pick_next newly generated, but are part of follow-up prompt 4.)
    (5. estimated_distance manhattan method newly added, but is part of follow-up prompt 5.)
    (7. pick_next() split into priority().)
    """
    
    def return_home_direction(self):
        """ Returns the next Direction on the way home.
            The route is worked out once (when the ghost starts heading home), stored in
            self.plan, and then one step is taken from it each tick.
        """
        if not self.plan:
            start = (self.pose.x, self.pose.y)
            goal = (self.start_pose.x, self.start_pose.y)
            path = self.find_path(start, goal)
            if path is None:                         # home can't be reached
                return self.select_random_heading()
            self.plan = path
            self.trips += 1
            self.path_length_total += len(path)     # adds route length to total.
        if not self.plan:                            # already home, nothing to do
            return self.direction
        return self.plan.pop(0)                      # take the next step off the plan
    
    # 4. new step_cost method sets the cost of each step to 1 for now.
    def step_cost(self, cell):
        """ The cost of moving onto a cell. Every step costs 1 for now, so uniform cost
            search finds the same routes as BFS. Giving some cells a higher cost
            (e.g. cells near danger) makes the cheapest route different from the shortest.
        """
        return 1
    # 5. manhattan distance for greedy and A*.
    def estimated_distance(self, cell, goal):
        """ A quick estimate of how far a cell is from the goal: the number of steps along
            the grid (across plus up/down), ignoring walls. It is only a guess because
            walls can make the real route longer.
        """
        return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])

    # 7. scores waiting entry for uniform, greedy and A* so pick_next can share one "lowest score first" block between them instead of repeating.
    
    def priority(self, entry, goal):
        """ The score of a waiting entry, for the methods that choose by score: the entry
            with the lowest score is checked next. Each entry is (cell, previous cell,
            direction, cost so far).
        """
        cost_so_far = entry[3]
        estimate = self.estimated_distance(entry[0], goal)
        if self.search_method == SearchMethod.UNIFORM:
            return cost_so_far                # the cheapest route so far
        elif self.search_method == SearchMethod.GREEDY:
            return estimate                   # the cell that looks closest to the goal
        else:                                 # A*: both together
            return cost_so_far + estimate
        
    # 4. BFS and DFS selection code from follow-up prompts 2 and 3 moved here.
    
    def pick_next(self, frontier, goal):
        """ Removes and returns the next waiting entry to check. This is where the search
            methods differ.
        """
        if self.search_method == SearchMethod.BFS:
            return frontier.popleft()      # oldest first: spreads out evenly
        elif self.search_method == SearchMethod.DFS:
            return frontier.pop()          # newest first: follows one route as far as it goes
        elif self.search_method in (SearchMethod.UNIFORM, SearchMethod.GREEDY, SearchMethod.A_STAR):
            # lowest score first (if tied, the oldest entry wins)
            best = min(frontier, key=lambda entry: self.priority(entry, goal))
            frontier.remove(best)
            return best
        else:
            raise ValueError("Search method not implemented in Ghost.pick_next: " + str(self.search_method))
    
    # 1. refactored to accomodate for different search methods.
    # 4  find_path restructured to track the cost of each route.
    def find_path(self, start, goal):
        """ Searches for a route from start to goal, avoiding walls. The search method
            (set in config.py) decides which waiting cell is checked next.
            start and goal are (x, y) tuples.
            Returns the whole route as a list of Directions ([] if already there),
            or None if there is no route.
        """
        if start == goal:
            return []
        # Each waiting entry is (cell, cell we came from, direction taken to get here, cost so far).
        frontier = deque([(start, None, None, 0)])  # cost so far (0)
        checked = {}                  # cells already checked: cell -> (previous cell, direction)

        while frontier:
            
            cell, previous, direction, cost = self.pick_next(frontier, goal)
            
            if cell in checked:       # an earlier route already reached this cell
                continue
            checked[cell] = None if previous is None else (previous, direction)
            self.cells_checked += 1     # counts cells checked.
            if cell == goal:
                break

            cell_pose = Pose(cell[0], cell[1])
            for action in self.world.get_actions(cell_pose):
                new_pose = self.world.get_successor_state(cell_pose, action)
                neighbour = (new_pose.x, new_pose.y)
                if neighbour not in checked:
                    frontier.append((neighbour, cell, action, cost + self.step_cost(neighbour)))

        if goal not in checked:
            return None
        # Walk backwards from the goal to the start collecting directions, then flip the list.
        path = []
        cell = goal
        while checked[cell] is not None:
            previous_cell, direction = checked[cell]
            path.append(direction)
            cell = previous_cell
        path.reverse()
        return path
    
    """
    Generated by Anthropic Claude - Sonnet 5.5 , December 4th.
    Main prompt: Create a method to return a summary of the ghost's return trips afterr the game ends.
    Follow-up prompt: No follow up prompts.
    Checked against:
    W3schools.com. (2025). W3Schools.Com. [online] Available at: https://www.w3schools.com/python/python_class_methods.asp [Accessed 4 Dec. 2026].
    """
    
    def stats_summary(self):
        """ A one-line summary of this ghost's return trips, for the game-over printout. """
        if self.trips == 0:
            return self.search_method.name + ": no return trips"
        return (self.search_method.name + ": " + str(self.trips) + " trips, "
                + str(round(self.cells_checked / self.trips, 1)) + " cells checked per trip, "
                + str(round(self.path_length_total / self.trips, 1)) + " steps per route, "
                + str(self.ticks_returning) + " ticks returning")
        
    # End of Ghost class
#=====================================
