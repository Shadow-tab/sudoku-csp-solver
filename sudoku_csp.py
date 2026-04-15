import sys
from copy import deepcopy

ROWS = 9
COLS = 9

def get_peers(cell):
    r, c = cell
    peers = set()

    for col in range(COLS):
        if col != c:
            peers.add((r, col))

    for row in range(ROWS):
        if row != r:
            peers.add((row, c))

    box_r, box_c = (r // 3) * 3, (c // 3) * 3
    for dr in range(3):
        for dc in range(3):
            nr, nc = box_r + dr, box_c + dc
            if (nr, nc) != cell:
                peers.add((nr, nc))

    return peers


def build_peers():
    return {(r, c): get_peers((r, c)) for r in range(ROWS) for c in range(COLS)}


PEERS = build_peers()


def get_arcs():
    arcs = set()
    for cell in PEERS:
        for peer in PEERS[cell]:
            arcs.add((cell, peer))
    return arcs


def read_board(filename):
    with open(filename) as f:
        lines = [line.strip() for line in f if line.strip()]
    assert len(lines) == 9
    board = {}
    for r, line in enumerate(lines):
        assert len(line) == 9
        for c, ch in enumerate(line):
            board[(r, c)] = int(ch)
    return board


def init_domains(board):
    domains = {}
    for r in range(ROWS):
        for c in range(COLS):
            val = board[(r, c)]
            if val != 0:
                domains[(r, c)] = {val}
            else:
                domains[(r, c)] = set(range(1, 10))
    return domains


def ac3(domains, arcs=None):
    if arcs is None:
        queue = list(get_arcs())
    else:
        queue = list(arcs)

    while queue:
        (xi, xj) = queue.pop(0)
        if revise(domains, xi, xj):
            if len(domains[xi]) == 0:
                return False
            for xk in PEERS[xi]:
                if xk != xj:
                    queue.append((xk, xi))
    return True


def revise(domains, xi, xj):
    revised = False
    for val in set(domains[xi]):
        if not any(val != other for other in domains[xj]):
            domains[xi].discard(val)
            revised = True
    return revised


def select_unassigned_variable(assignment, domains):
    unassigned = [cell for cell in domains if cell not in assignment]
    return min(unassigned, key=lambda cell: len(domains[cell]))


def order_domain_values(cell, domains):
    return sorted(domains[cell])


backtrack_calls = 0
backtrack_failures = 0


def backtrack(assignment, domains):
    global backtrack_calls, backtrack_failures
    backtrack_calls += 1

    if len(assignment) == ROWS * COLS:
        return assignment

    cell = select_unassigned_variable(assignment, domains)

    for value in order_domain_values(cell, domains):
        if is_consistent(value, cell, assignment):
            assignment[cell] = value
            new_domains = deepcopy(domains)
            new_domains[cell] = {value}

            arcs_to_check = [(peer, cell) for peer in PEERS[cell]]
            inference_ok = forward_check(cell, value, new_domains) and ac3(new_domains, arcs_to_check)

            if inference_ok:
                result = backtrack(assignment, new_domains)
                if result is not None:
                    return result

            del assignment[cell]

    backtrack_failures += 1
    return None


def forward_check(cell, value, domains):
    for peer in PEERS[cell]:
        if value in domains[peer]:
            domains[peer].discard(value)
            if len(domains[peer]) == 0:
                return False
    return True


def is_consistent(value, cell, assignment):
    for peer in PEERS[cell]:
        if peer in assignment and assignment[peer] == value:
            return False
    return True


def solve(filename):
    global backtrack_calls, backtrack_failures
    backtrack_calls = 0
    backtrack_failures = 0

    board = read_board(filename)
    domains = init_domains(board)

    if not ac3(domains):
        print(f"[{filename}] No solution found after initial AC-3.")
        return

    assignment = {}
    for cell in list(domains.keys()):
        if len(domains[cell]) == 1:
            assignment[cell] = next(iter(domains[cell]))

    result = backtrack(assignment, domains)

    if result is None:
        print(f"[{filename}] No solution found.")
    else:
        print(f"Results for: {filename}")
        print_board(result)
        print(f"BACKTRACK calls   : {backtrack_calls}")
        print(f"BACKTRACK failures: {backtrack_failures}")
        print()


def print_board(assignment):
    for r in range(ROWS):
        row_str = ""
        for c in range(COLS):
            if c in (3, 6):
                row_str += " | "
            row_str += str(assignment.get((r, c), "."))
        if r in (3, 6):
            print("-" * 25)
        print(row_str)
    print()


if __name__ == "__main__":
    files = sys.argv[1:] if len(sys.argv) > 1 else ["easy.txt", "medium.txt", "hard.txt", "expert.txt"]
    for f in files:
        solve(f)
