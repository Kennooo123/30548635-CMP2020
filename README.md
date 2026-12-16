# 30548635-CMP2020

Repo for CMP2020 AI assessment 2 - Ken Flanagan 30548635

## Commit history

1. 24 Nov 2026 - Initial commit
2. 24 Nov 2026 - Uploaded PACMAN python template program
3. 25 Nov 2026 - Implemented a BFS algorithm for ghosts returning to start position, and fixed the bug of ghosts wall-clipping.
4. 30 Nov 2026 - Implemented Helen's fix to ghost ignoring pacmen to their right.
5. 1 Dec 2026 - Refactored existing code to be able to acommodate additional algorithms. Optimised return journey by running bfs once instead of after each tick.
6. 2 Dec 2026 - Modified the code to be able to switch between different search methods. (as they are added)
7. 2 Dec 2026 - Implemented Depth-First Search for ghosts, and made it interchangeable in config.py
8. 2 Dec 2026 - Implemented Uniform Cost Search for ghosts and modified code to track cost. Added to config.py
9. 4 Dec 2026 - Implemented greedy and added method for manhattan distance., Greedy option added to config.py
10. 4 Dec 2026 - Implemented A-Star search and added to config.py
11. 4 Dec 2026 - Now prints return trip stats at end of game for each ghost: trips, route length, cells checked,
12. 5 Dec 2026 - Fixed a bug causing ghosts to continue tracking "out of lives" pacmen and stack on them.
13. 9 Dec 2026 - Cleaned up ghost code and updated comments
14. 9 Dec 2026 - Cleaned up ghost code and updated comments
15. 9 Dec 2026 - Merge branch 'main' of https://github.com/Kennooo123/30548635-CMP2020
16. 10 Dec 2026 - Moved seach to agent.py so pacmen can share it for pellet search optimisation process. step_cost, estimated_distance, priority, pick_next and find_path now in agent.py
17. 10 Dec 2026 - Tidied up comments on Search. Search refactored to aim for several goals.
18. 11 Dec 2026 - Pacmen out of lives will stop moving and planning.
19. 11 Dec 2026 - Added settings for pacman search.
20. 11 Dec 2026 - Implemented breadth-first search for pacman pellet search
21. 11 Dec 2026 - Now prints pacmen summary at the end of each game for pellets and searches.
22. 11 Dec 2026 - Ran trials and tests for pacmen search in config
23. 11 Dec 2026 - Added a selectable ghost avoidance measure for uniform cost and A\*, they will start a new plan if their route is unsafe, and replan en-route.
24. 12 Dec 2026 - Added in-terminal set up menu and summary.
25. 12 Dec 2026 - Read config at runtime in pacman.py
26. 12 Dec 2026 - Fixed missed "lives" read from config at run-time, indexing error in game_main.py, and outdated comments amended.
27. 12 Dec 2026 - Bug fix, (most likely) pellets stacking on same cell, causing pacman to double back.
28. Readme filled in, ghost stats summary updated for testing purposes.

testing:

Pacmen pellet search results over 150 searches each:

BFS:

run 1 - cells checked per search 21.5, steps per route 4.2
run 2 - cells checked per search 20.7, steps per route 4.0
run 3 - cells checked per search 18.0, steps per route 3.6

DFS:

run 1 - cells checked per search 99.2, steps per route 59.5
run 2 - cells checked per search 83.3, steps per route 48.5
run 3 - cells checked per search 119.1, steps per route 66.5

Uniform:

run 1 - cells checked per search 19.3, steps per route 3.9
run 2 - cells checked per search 15.9, steps per route 3.6
run 3 - cells checked per search 19.6, steps per route 3.7

Greedy:

run 1 - cells checked per search 5.3, steps per route 3.9
run 2 - cells checked per search 5.6, steps per route 4.3
run 3 - cells checked per search 5.6, steps per route 4.1

A\*:

run 1 - cells checked per search 6.4, steps per route 3.7
run 2 - cells checked per search 8.1, steps per route 3.9
run 3 - cells checked per search 8.1, steps per route 4.1

Ghost return search results over 87 searches:

BFS
avg efficiency over 87 trips = 100%, all trips optimal.

DFS
avg efficiency over 87 trips = 14.9%, 1/87 optimal trips.

Greedy
avg efficiency over 87 trips = 98.3%, 76/87 optimal trips.

Uniform
avg efficiency over 87 trips = 100%, all trips optimal.

A\*
avg efficiency over 87 trips = 100%, all trips optimal.
