"""Generate resolution traces for a fixed, non-cryptographic Boolean lab."""
import sys

BASE = [[1,0],[0,1],[2,0],[0,2],[4,0],[0,4],[3,0],[4,2],[0,5],[1,6]]
MASK = 7


def solve(selector):
    clauses = [tuple(c) for i, c in enumerate(BASE) if selector & (1 << i)]
    seen = set(clauses)
    trace = []
    right = 0
    while right < len(clauses):
        p, n = clauses[right]
        for left in range(right):
            q, m = clauses[left]
            for pivot in (1, 2, 4):
                if not (((p & m) | (n & q)) & pivot):
                    continue
                pos, neg = (p | q) & (MASK ^ pivot), (n | m) & (MASK ^ pivot)
                if pos & neg or (pos, neg) in seen:
                    continue
                seen.add((pos, neg))
                clauses.append((pos, neg))
                trace.append(f"{left},{right},{pivot},{pos},{neg}")
                if not (pos | neg):
                    return "UNSAT " + ";".join(trace)
        right += 1
    return "SAT"


def main():
    for line in sys.stdin:
        token = line.rstrip("\r\n")
        if not token.isascii() or not token.isdigit() or len(token) > 4 or int(token) >= 1024:
            sys.exit("expected an integer selector in 0..1023")
        print(solve(int(token)))


if __name__ == "__main__":
    main()
