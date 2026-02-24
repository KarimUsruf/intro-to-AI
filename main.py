from bfs import bfs
from dfs import dfs
from astar import astar
from build_path import build_path

def print_search(search_function, name):
    parent, nodes_expanded = search_function(start, goal, maze)
    print(name)
    print (nodes_expanded)
    print(build_path(parent, goal))


maze = [[0,0,0,1,0,0],
        [1,1,0,1,0,1],
        [0,0,0,0,0,0],
        [0,1,1,1,1,0],
        [0,0,0,0,0,0]]

start = (0,0)
goal  = (4,5)

print_search(bfs, "BFS")
print_search(dfs, "DFS")
print_search(astar, "A*")