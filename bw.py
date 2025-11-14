import sys
import time
from collections import deque
import re
import heapq

# Κλάση που αναπαριστά τον κόσμο των κύβων
class BlocksWorld:
    def __init__(self, initial_state, goal_state):
        self.initial_state = initial_state
        self.goal_state = goal_state

    # Ελέγχει αν η παρούσα κατάσταση είναι ο στόχος
    def is_goal(self, state):
        return all(state.get(block) == target for block, target in self.goal_state)

    # Επιστρέφει τις επόμενες δυνατές καταστάσεις από την τρέχουσα
    def get_successors(self, state):
        successors = []
        # Βρείτε τους κύβους που είναι καθαροί στην επάνω επιφάνεια
        clear_blocks = {block for block in state if state[block] == "TABLE" or block not in state.values()}

        for block in clear_blocks:
            # Μετακινήστε τον τρέχοντα κύβο σε άλλο καθαρό κύβο ή στο τραπέζι
            for target in clear_blocks:
                if block != target:
                    new_state = state.copy()
                    new_state[block] = target
                    successors.append((new_state, f"Move {block} to {target}"))

            # Μετακινήστε τον κύβο στο τραπέζι
            if state[block] != "TABLE":
                new_state = state.copy()
                new_state[block] = "TABLE"
                successors.append((new_state, f"Move {block} to TABLE"))

        return successors

    # Ευρετική συνάρτηση που υπολογίζει την απόσταση από τον στόχο
    def heuristic(self, state):
        goal_dict = dict(self.goal_state)
        return sum(1 for b in state if state[b] != goal_dict.get(b, None))

    # Βαθιά αναζήτηση πρώτα
    def dfs(self):
        stack = [(self.initial_state, [])]
        visited = set()

        while stack:
            current_state, path = stack.pop()
            if self.is_goal(current_state):
                return path

            if tuple(current_state.items()) not in visited:
                visited.add(tuple(current_state.items()))
                for successor in self.get_successors(current_state):
                    new_state, move = successor
                    stack.append((new_state, path + [move]))

        return None

    # Αναζήτηση κατά πλάτος πρώτα
    def bfs(self):
        queue = deque([(self.initial_state, [])])
        visited = set()

        while queue:
            current_state, path = queue.popleft()
            if self.is_goal(current_state):
                return path

            if tuple(current_state.items()) not in visited:
                visited.add(tuple(current_state.items()))
                for successor in self.get_successors(current_state):
                    new_state, move = successor
                    queue.append((new_state, path + [move]))

        return None

    # Αναζήτηση με βάση την καλύτερη πρώτη
    def best_first_search(self):
        frontier = []
        heapq.heappush(frontier, (0, self.initial_state, []))
        visited = set()

        while frontier:
            _, current_state, path = heapq.heappop(frontier)
            if self.is_goal(current_state):
                return path

            if tuple(current_state.items()) not in visited:
                visited.add(tuple(current_state.items()))
                for successor in self.get_successors(current_state):
                    new_state, move = successor
                    heapq.heappush(frontier, (self.heuristic(new_state), new_state, path + [move]))

        return None

    # Αναζήτηση A*
    def a_star_search(self):
        frontier = []
        heapq.heappush(frontier, (0, self.initial_state, []))
        visited = set()
        g_scores = {tuple(self.initial_state.items()): 0}

        while frontier:
            f_score, current_state, path = heapq.heappop(frontier)
            if self.is_goal(current_state):
                return path

            if tuple(current_state.items()) not in visited:
                visited.add(tuple(current_state.items()))
                for successor in self.get_successors(current_state):
                    new_state, move = successor
                    g_score = g_scores[tuple(current_state.items())] + 1
                    g_scores[tuple(new_state.items())] = g_score
                    heapq.heappush(frontier, (g_score + self.heuristic(new_state), new_state, path + [move]))

        return None

# Συνάρτηση που διαβάζει το αρχείο προβλήματος
def read_problem_file(filename):
    initial_state = {}
    goal_state = []

    with open(filename, 'r') as file:
        data = file.read()

        # Εξαγωγή αρχικής κατάστασης
        init_pattern = re.search(r':INIT\s*$(.*?)$\s*\)', data, re.DOTALL)
        if init_pattern:
            init_content = init_pattern.group(1).strip().split('\n')
            for line in init_content:
                line = line.strip()
                if line.startswith("(ON "):
                    parts = line[1:-1].split()
                    initial_state[parts[1]] = parts[2]
                elif line.startswith("(ONTABLE "):
                    parts = line[1:-1].split()
                    initial_state[parts[1]] = "TABLE"

        # Εξαγωγή τελικής κατάστασης
        goal_pattern = re.search(r':goal\s*$AND\s*(.*?)$\s*\)', data, re.DOTALL)
        if goal_pattern:
            goal_content = goal_pattern.group(1).strip().split('\n')
            for line in goal_content:
                line = line.strip()
                if line.startswith("(ON "):
                    parts = line[1:-1].split()
                    goal_state.append((parts[1], parts[2]))

    return initial_state, goal_state

def main():
    if len(sys.argv) != 4:
        print("Usage: bw.exe <method> <input-file> <output-file>")
        return

    method = sys.argv[1].lower()
    input_file = sys.argv[2]
    output_file = sys.argv[3]

    initial_state, goal_state = read_problem_file(input_file)
    print(f"Initial State: {initial_state}")
    print(f"Goal State: {goal_state}")

    bw = BlocksWorld(initial_state, goal_state)

    start_time = time.time()

    if method == "depth":
        solution = bw.dfs()
    elif method == "breadth":
        solution = bw.bfs()
    elif method == "best":
        solution = bw.best_first_search()
    elif method == "astar":
        solution = bw.a_star_search()
    else:
        print("Unknown method. Use 'depth', 'breadth', 'best', or 'astar'.")
        return

    end_time = time.time()

    if solution is not None:
        print(f"Solution found in {len(solution)} steps.")
    else:
        print("No solution found.")

    print(f"Elapsed time: {end_time - start_time:.2f} seconds.")

    with open(output_file, "w") as f:
        if solution:
            for move in solution:
                f.write(f"{move}\n")

if __name__ == "__main__":
    main()