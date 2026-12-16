""" ghost.py

Contains the Ghost class

"""
import random
from pose import Direction
from agent import Agent
from config import SearchMethod # imports ghost search methods.

class Ghost(Agent):
    """ Class to represent the Ghost agents """
    
    def __init__(self, world, pose, direction=Direction.RIGHT, search_method=SearchMethod.BFS): #accepts method and stores it.
        super().__init__(world, pose, direction, search_method) # passes search method to Agent.   
        self.start_pose = pose              
        self.trips = 0              # number of return trips planned
        self.path_length_total = 0  # total length of all planned routes
        self.ticks_returning = 0    # ticks spent walking home
        self.trip_records = []   # (start cell, route length) per trip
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
    
    """ Generated by Anthropic Claude - Sonnet 5.5 , 25 Novemeber.
        Main prompt: write a BFS search for ghost returning home method
        Follow-up prompt: 1. modify this so that it can accomodate for dfs, uniform, greedy and a* in the future, but leave it as BFS for now. (partially overwritten)
                          8. move the route-finding process to agent.py so it can be shared by pacmen.
        Checked against:
    
        Harman, H. (2026), Search (Lecture), Artificial Intelligence CMP2020-2627, University of Lincoln, 7th Oct.    
    
        John DeNero, Dan Klein, Pieter Abbeel, and others (n.d.). Projects. [online] CS 188 Summer 2023. Available at: https://inst.eecs.berkeley.edu/~cs188/su23/projects/ [Accessed 25 Nov. 2026].
    
        Notes:

        - Main: return_home_direction() and find_path() were both generated as one.
    
        - 8. step_cost(), estimated_distance(), priority(), pick_next() and find_path() now moved to agent.py
        """
    
    def return_home_direction(self):
        """ Returns the next Direction on the way home.
            The route is worked out once (when the ghost starts heading home), stored in
            self.plan, and then one step is taken from it each tick.
        """
        if not self.plan:
            start = (self.pose.x, self.pose.y)
            goal = (self.start_pose.x, self.start_pose.y)
            path = self.find_path(start, [goal])    # goal is now a list.
            if path is None:                         # home can't be reached
                return self.select_random_heading()
            self.plan = path
            self.trips += 1
            self.path_length_total += len(path)     # adds route length to total.
            self.trip_records.append((start, len(path)))
        if not self.plan:                            # already home, nothing to do
            return self.direction
        return self.plan.pop(0)                      # take the next step off the plan
    
    """ Generated by Anthropic Claude - Sonnet 5.5 , December 4th.
        Main prompt: Create a method to return a summary of the ghost's return trips after the game ends.
        Follow-up prompt: No follow up prompts.
        Checked against:
        W3schools.com. (2025). W3Schools.Com. [online] Available at: https://www.w3schools.com/python/python_class_methods.asp [Accessed 4 Dec. 2026].
    """
    
    def stats_summary(self):
        if not self.trip_records:
            return self.search_method.name + ": no return trips"
        from collections import deque
        from pose import Pose
        goal = (self.start_pose.x, self.start_pose.y)

        # one BFS outward from home gives the shortest distance to every tile
        dist = {goal: 0}
        queue = deque([goal])
        while queue:
            cell = queue.popleft()
            cell_pose = Pose(cell[0], cell[1])
            for action in self.world.get_actions(cell_pose):
                new_pose = self.world.get_successor_state(cell_pose, action)
                n = (new_pose.x, new_pose.y)
                if n not in dist:
                    dist[n] = dist[cell] + 1
                    queue.append(n)

        effs = []
        for start, length in self.trip_records:
            effs.append(dist[start] / length if length else 1.0)
        optimal = sum(1 for (s, l) in self.trip_records if l == dist[s])
        return (self.search_method.name + ": " + str(len(effs)) + " trips, "
                + "avg efficiency " + str(round(100 * sum(effs) / len(effs), 1)) + "%, "
                + str(optimal) + "/" + str(len(effs)) + " trips optimal, ")
    # End of Ghost class
#=====================================
