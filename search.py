# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem: SearchProblem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """
    from util import Stack

    stack, start_state, = Stack(), problem.getStartState()
    stack.push((start_state, []))
    visited = set()

    while not stack.isEmpty():
        state, path = stack.pop()

        if problem.isGoalState(state):
            return path

        if state not in visited:
            visited.add(state)
            for next_state, move, cost in problem.getSuccessors(state):
                if next_state not in visited:
                    stack.push((next_state, path + [move]))

    return []
    util.raiseNotDefined()

def breadthFirstSearch(problem: SearchProblem):
    """Search the shallowest nodes in the search tree first."""
    from util import Queue

    queue = Queue()
    start_state = problem.getStartState()
    queue.push((start_state, []))
    seen_alrdy = set()

    while not queue.isEmpty():
        state, path = queue.pop()
        if problem.isGoalState(state):
            return path
        if state not in seen_alrdy:
            seen_alrdy.add(state)
            for nxt, move, cost in problem.getSuccessors(state):
                if nxt not in seen_alrdy:
                    queue.push((nxt, path + [move]))

    return []
    util.raiseNotDefined()

def uniformCostSearch(problem: SearchProblem):
    """Search the node of least total cost first."""
    from util import PriorityQueue

    frontier_fringe, start = PriorityQueue(), problem.getStartState()
    frontier_fringe.push((start, [], 0), 0)
    best_cost = {}

    while not frontier_fringe.isEmpty():
        state, moves, cost_so_far = frontier_fringe.pop()
        if state in best_cost and cost_so_far > best_cost[state]:
            continue
        best_cost[state] = cost_so_far
        if problem.isGoalState(state):
            return moves

        for nxt, step, c in problem.getSuccessors(state):
            total = cost_so_far + c
            frontier_fringe.push((nxt, moves + [step], total), total)

    return []

    util.raiseNotDefined()

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    from util import PriorityQueue

    start = problem.getStartState()
    open_list = PriorityQueue()
    open_list.push((start, [], 0), 0)
    visited_alrdy = set()

    while not open_list.isEmpty():
        state, path, cost_so_far = open_list.pop()
        
        if state in visited_alrdy:
            continue
        visited_alrdy.add(state)
        
        if problem.isGoalState(state):
            return path
        
        for nxt, step, step_cost in problem.getSuccessors(state):
            if nxt not in visited_alrdy:
                new_cost = cost_so_far + step_cost
                score = new_cost + heuristic(nxt, problem)
                open_list.push((nxt, path + [step], new_cost), score)

    return []



# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
