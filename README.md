# AI Blocks World Solver

This project is a Python-based solver for the classic AI "Blocks World" problem. It implements four different search algorithms to find the sequence of moves required to transform an initial state of blocks into a desired goal state.

---

### Project Context

**Please Note:** This solver was developed as a project for the **Artificial Intelligence course** at the **University of Macedonia**.

---

## Features

*   **Problem Representation**: A `BlocksWorld` class encapsulates the state, goal, and valid moves.
*   **PDDL File Parsing**: Reads problem definitions from `.pddl` files, extracting the `:INIT` and `:goal` states using regular expressions.
*   **Multiple Search Algorithms**: Includes implementations of:
    *   **Uninformed Search**:
        *   Depth-First Search (DFS)
        *   Breadth-First Search (BFS)
    *   **Informed (Heuristic) Search**:
        *   Best-First Search
        *   A* Search
*   **Simple Heuristic Function**: Uses a basic heuristic that counts the number of misplaced blocks to guide the informed search algorithms.
*   **Command-Line Interface**: The solver is run from the terminal, specifying the algorithm, input file, and output file.

---

## A Note on PDDL Compatibility
* This solver is confirmed to work perfectly with the two problem files included in the /problems directory: probBLOCKS-4-0.pddl and probBLOCKS-10-0.pddl.
* For those interested in testing the solver further, a larger collection of problems can be found at the AIPS 2000 Blocks World Repository. (https://www.cs.colostate.edu/meps/repository/aips2000.html#blocks)
* Please be aware that the file parser in this script was written specifically for the format of the two provided examples. If you use other .pddl files, you will likely need to modify the read_problem_file function yourself to match their structure.

## How to Run

1.  Ensure you have Python 3 installed.
2.  Clone this repository to your local machine.
3.  The repository includes a `problems/` directory with sample `.pddl` files to get you started.
4.  Run the script from your terminal using the following format:

    ```bash
    python bw.py <method> <input-file> <output-file>
    ```

**Example:**
To solve the 4-block problem using the A* algorithm, run:
```bash
python bw.py astar problems/probBLOCKS-4-0.pddl solution.txt
