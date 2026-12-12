"""setup_menu.py

contains the terminal menu that allows config settings to be changed

"""

import config
from config import Mode, SearchMethod

def choose_settings(): 
    """ Allows a user to change to config settings"""
    methods = [SearchMethod.BFS, SearchMethod.DFS, SearchMethod.UNIFORM, SearchMethod.GREEDY, SearchMethod.A_STAR]
    method_menu = "1. BFS\n2. DFS\n3. UNIFORM\n4. GREEDY\n5. A_STAR"
    print("==Game Setup==")
    
    # map selection
    while True:
        print("Map:\n1. 25x10\n2. 30x20")
        choice = input()
        if choice == "1":
            config.LEVEL = 0
            config.NUMBER_OF_COLUMNS, config.NUMBER_OF_ROWS = 25, 10
            break
        elif choice == "2":
            config.LEVEL = 1
            config.NUMBER_OF_COLUMNS, config.NUMBER_OF_ROWS = 30, 20
            break
        else:
            print("invalid selection")
    
    # number of pellets.
    while True:
        print("Number of pellets (1-100):")
        choice = input()
        if choice.isdigit() and 1 <= int(choice) <= 100:
            config.NUMBER_OF_PELLETS = int(choice)
            break
        else:
            print("invalid selection")
    
    # ghosts (amount).
    while True:
        print("Number of ghosts (1-10):")
        choice = input()
        if choice.isdigit() and 1 <= int(choice) <= 10:
            config.NUMBER_OF_GHOSTS = int(choice)
            break
        else:
            print("invalid selection")
    
    # ghosts (search).
    while True:
        print("Ghost search:\n" + method_menu + "\n6. MIXED")
        choice = input()
        if choice.isdigit() and int(choice) == 6:
            config.GHOST_SEARCH_METHODS = methods
            break
        elif choice.isdigit() and 1 <= int(choice) <= 5:
            config.GHOST_SEARCH_METHODS = [methods[int(choice) - 1]]
            break
        else:
            print("invalid selection")
                    
    # pacmen (amount).
    while True:
        print("Number of pacmen (1-6):")
        choice = input()
        if choice.isdigit() and 1 <= int(choice) <= 6:
            pacmen = int(choice)
            break
        else:
            print("invalid selection")        
    config.PACMEN_MODES = []
    config.PACMEN_SEARCH_METHODS = []
    
    # pacman (mode)
    for i in range(pacmen):
        while True:
            print("Pacman", i+1, "mode:\n1. Search\n2. Random")
            choice = input()
            if choice == "1" or choice == "2":
                break
            else:
                print("invalid selection")
    
        # pacman (search)
        if choice == "1":
            while True:
                print("Pacman", i+1, "search:\n" + method_menu)
                choice = input()
                if choice.isdigit() and 1 <= int(choice) <= 5:
                    break
                else:
                    print("invalid selection")
            config.PACMEN_MODES.append(Mode.SEARCH)
            config.PACMEN_SEARCH_METHODS.append(methods[int(choice) - 1])
        
        # pacmen (random)
        else:
            config.PACMEN_MODES.append(Mode.RANDOM)
            config.PACMEN_SEARCH_METHODS.append(None)

    # ghost avoidance, where applicable only.
    can_avoid = False
    for i in range(len(config.PACMEN_MODES)):
        if config.PACMEN_MODES[i] == Mode.SEARCH and config.PACMEN_SEARCH_METHODS[i] in (SearchMethod.UNIFORM, SearchMethod.A_STAR):
            can_avoid = True
    if can_avoid:
        while True:
            print("Pacmen avoid ghosts:\n(only works with A* and Uniform Cost searches)\n1. Yes\n2. No")
            choice = input()
            if choice == "1" or choice == "2":
                break
            else:
                print("invalid selection")
        config.PACMEN_AVOID_GHOSTS = (choice == "1")
    else:
        config.PACMEN_AVOID_GHOSTS = False
    
    # pacmen lives.
    while True:
        print("Number of lives (1-10):")
        choice = input()
        if choice.isdigit() and 1 <= int(choice) <= 10:
            config.MAX_LIVES = int(choice)
            break
        else:
            print("invalid selection")

def show_settings():
    """ Prints chosen settings, then waits for Enter before the game starts. """
    print("\n==Chosen Settings==")
    print("Map           | " + str(config.NUMBER_OF_COLUMNS) + " x " + str(config.NUMBER_OF_ROWS))
    print("Pellets       | " + str(config.NUMBER_OF_PELLETS))
    print("Lives         | " + str(config.MAX_LIVES))
    print("Ghosts        | " + str(config.NUMBER_OF_GHOSTS))
    print("Ghost search  | " + ", ".join([method.name for method in config.GHOST_SEARCH_METHODS]))
    for i in range(len(config.PACMEN_MODES)):
        if config.PACMEN_MODES[i] == Mode.SEARCH:
            print("Pacman " + str(i+1) + "      | SEARCH (" + config.PACMEN_SEARCH_METHODS[i].name + ")")
        else:
            print("Pacman " + str(i+1) + "      | RANDOM")
    if config.PACMEN_AVOID_GHOSTS:
        print("Avoid ghosts  | Yes")
    else:
        print("Avoid ghosts  | No")
    
    # game waits until prompted.
    input("\nPress enter to start...")