"""Validate proofs by literal-set replay and classify by eight truth assignments."""
from pathlib import Path
import subprocess
import sys
import tempfile

# Independent spelling of the fixture as signed literals.
BASE = [{1}, {-1}, {2}, {-2}, {3}, {-3}, {1, 2}, {-2, 3}, {-1, -3}, {1, -2, -3}]


def literals(pos, neg):
    bits = (1, 2, 4)
    assert 0 <= pos < 8 and 0 <= neg < 8 and not pos & neg
    return {i for i, b in enumerate(bits, 1) if pos & b} | {-i for i, b in enumerate(bits, 1) if neg & b}


def check_case(selector, output):
    clauses = [c for i, c in enumerate(BASE) if selector & (1 << i)]
    has_model = any(
        all(any(bool(a & (1 << (abs(lit) - 1))) == (lit > 0) for lit in c) for c in clauses)
        for a in range(8)
    )
    if has_model:
        assert output == "SAT", (selector, output)
        return False
    label, proof = output.split(" ", 1)
    assert label == "UNSAT"
    for step in proof.split(";"):
        left, right, pivot, pos, neg = map(int, step.split(","))
        assert 0 <= left < right < len(clauses)
        assert pivot in (1, 2, 4)
        variable = pivot.bit_length()
        a, b = clauses[left], clauses[right]
        assert (variable in a and -variable in b) or (-variable in a and variable in b)
        out = literals(pos, neg)
        assert out == (a | b) - {variable, -variable} and out not in clauses
        clauses.append(out)
    assert not clauses[-1]
    return True


def main():
    here = Path(__file__).resolve().parent
    fixture = "".join(f"{i}\n" for i in range(1024))
    with tempfile.TemporaryDirectory() as tmp:
        bin_path = str(Path(tmp) / "resolve")
        subprocess.run(["rustc", "--edition=2021", "-D", "warnings", str(here / "resolve.rs"),
                        "-o", bin_path], check=True)
        results = []
        for argv in ([sys.executable, str(here / "resolve.py")], [bin_path]):
            run = subprocess.run(argv, input=fixture, capture_output=True, text=True, check=True)
            results.append(run.stdout)
            for invalid in ("-1\n", "1024\n", "+1\n", " \n", "\n"):
                bad = subprocess.run(argv, input=invalid, capture_output=True, text=True)
                assert bad.returncode and not bad.stdout, (argv, invalid)
    assert results[0] == results[1]
    lines = results[0].splitlines()
    assert len(lines) == 1024
    unsat = sum(check_case(i, line) for i, line in enumerate(lines))
    print(f"passed 1024 truth-table decisions; {unsat} replayed certificates")


if __name__ == "__main__":
    main()
