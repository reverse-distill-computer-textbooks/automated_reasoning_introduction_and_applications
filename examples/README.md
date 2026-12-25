# Replay a Boolean resolution proof

The fixed atoms can represent three status wires of a small controller. Each input integer selects a set of ten fixed clauses; each clause encodes one assumption on those wires. The task is to see whether those assumptions can coexist. This original propositional lab is not OTTER and does not cover first-order substitutions or equality reasoning.

A clause contains literals joined by OR. The selected clauses are joined by AND. If one clause contains a positive literal and another contains its negation, resolution can combine the remaining literals. Each reported step references two earlier clauses and an explicit pivot. The empty clause proves a contradiction. The solver skips tautological results and deduplicates known clauses. On this fixed three-variable universe the exhaustive pair loop terminates.

Run `python3 examples/check.py` from the repository root. The test checks both tools against all 1,024 exact truth tables and independently replays each contradiction certificate as literal sets. A test that only checks identical Python and Rust outputs would not catch a shared logical mistake.
