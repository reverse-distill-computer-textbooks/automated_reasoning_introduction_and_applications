# Runnable Python and Rust resolution lab

## Resolve and replay a contradiction

The fixture contains ten fixed clauses over three Boolean status wires. One selector number identifies a subset of those clauses. The lab resolves only over these three atoms; there is no first-order term language, equality engine, or general-purpose formula parser.

[Python implementation](examples/resolve.py) · [Rust implementation](examples/resolve.rs) · [Lab format](examples/README.md).

For selector 3, the first two clauses are p and ¬p. The solver reports an inconsistency and records the parent indices, positive pivot bit and resulting masks. Resolve the pair manually and compare the empty clause.

```bash
printf '0\n3\n' | python3 examples/resolve.py
```

The empty selection is consistent. For selector 3, check that the reported contradiction replays from the actual two premises, rather than accepting the verdict on trust.

## Validate against a separate oracle

Run `python3 examples/check.py` with Python 3 and Rust on PATH. It compiles Rust with warnings denied, compares output byte-for-byte and uses all eight valuations for each clause subset. For contradictions, it additionally replays every proof step with a different literal-set representation.

Verified outcome: 1,024 truth-table decisions, including 702 replayed contradiction certificates. Malformed selectors were rejected. This verifies the fixed educational lab, not an OTTER-compatible prover or a general first-order search procedure.

Return to [the finite saturation section](ch06.md#study-section-saturation-retention-and-stopping) or [checking a derivation](ch15.md#study-section-checking-a-derivation).
