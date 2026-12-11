""" setup_menu.py
    A Tkinter window shown before the game starts, for choosing the game settings.
    Pressing Start writes the choices into config, which the game reads when it is created.
"""
import tkinter as tk
import config
from config import Mode, SearchMethod

MAP_SIZES = {0: (25, 10), 1: (30, 20)}          # level: (columns, rows), matching config.py.
METHOD_NAMES = [method.name for method in SearchMethod]
MAX_PACMEN = 6                                   # the most pacmen that fit on the scoreboard.


class SetupMenu:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Pacman setup")
        self.started = False        # becomes True when Start is pressed.

        # map selection.
        tk.Label(self.root, text="Map").grid(row=0, column=0, sticky="w", padx=5, pady=2)
        self.level = tk.IntVar(value=config.LEVEL)
        tk.OptionMenu(self.root, self.level, *MAP_SIZES).grid(row=0, column=1, sticky="w")

        # number of ghosts.
        tk.Label(self.root, text="Number of ghosts").grid(row=1, column=0, sticky="w", padx=5, pady=2)
        self.ghost_count = tk.IntVar(value=config.NUMBER_OF_GHOSTS)
        tk.Spinbox(self.root, from_=1, to=10, textvariable=self.ghost_count, width=5, state="readonly").grid(row=1, column=1, sticky="w")

        # ghost search selection: MIXED cycles through every method, as in config.py.
        tk.Label(self.root, text="Ghost search").grid(row=2, column=0, sticky="w", padx=5, pady=2)
        self.ghost_method = tk.StringVar(value="MIXED")
        tk.OptionMenu(self.root, self.ghost_method, "MIXED", *METHOD_NAMES).grid(row=2, column=1, sticky="w")

        # pacmen mode and search selection: OFF leaves that pacman out.
        self.pacmen = []
        for i in range(MAX_PACMEN):
            row = 3 + i
            in_config = i < len(config.PACMEN_MODES)
            mode = tk.StringVar(value=config.PACMEN_MODES[i].name if in_config else "OFF")
            method = tk.StringVar(value=config.PACMEN_SEARCH_METHODS[i % len(config.PACMEN_SEARCH_METHODS)].name)
            tk.Label(self.root, text="Pacman " + str(i)).grid(row=row, column=0, sticky="w", padx=5, pady=2)
            tk.OptionMenu(self.root, mode, "SEARCH", "RANDOM", "OFF").grid(row=row, column=1, sticky="w")
            tk.OptionMenu(self.root, method, *METHOD_NAMES).grid(row=row, column=2, sticky="w")
            self.pacmen.append((mode, method))

        # pacmen ghost avoidance on/off.
        self.avoid = tk.BooleanVar(value=config.PACMEN_AVOID_GHOSTS)
        tk.Checkbutton(self.root, text="Pacmen avoid ghosts", variable=self.avoid).grid(row=9, column=0, columnspan=3, sticky="w", padx=5)

        self.message = tk.Label(self.root, text="", fg="red")       # shows a problem with the choices.
        self.message.grid(row=10, column=0, columnspan=3)
        tk.Button(self.root, text="Start", command=self.start).grid(row=11, column=0, columnspan=3, pady=5)


    def start(self):
        """ Writes the chosen settings into config and closes the window. """
        modes, methods = [], []
        for mode, method in self.pacmen:
            if mode.get() != "OFF":
                modes.append(Mode[mode.get()])
                methods.append(SearchMethod[method.get()])
        if not modes:       # the game needs at least one pacman.
            self.message.config(text="Choose at least one pacman.")
            return

        config.LEVEL = self.level.get()
        config.NUMBER_OF_COLUMNS, config.NUMBER_OF_ROWS = MAP_SIZES[config.LEVEL]
        config.NUMBER_OF_GHOSTS = self.ghost_count.get()
        if self.ghost_method.get() != "MIXED":
            config.GHOST_SEARCH_METHODS = [SearchMethod[self.ghost_method.get()]]
        config.PACMEN_MODES = modes
        config.PACMEN_SEARCH_METHODS = methods      # pacman i gets methods[i].
        config.PACMEN_AVOID_GHOSTS = self.avoid.get()
        self.started = True
        self.root.destroy()


    def run(self):
        """ Shows the window, and returns True if Start was pressed (False if it was closed). """
        self.root.mainloop()
        return self.started

# EOF
