# lean-hash-verifier

> Lightweight Python CLI utility (22e8c4) for hash verifier with clean stdout formatting.

## Installation

```bash
git clone https://github.com/ridge-works-stack/lean-hash-verifier.git
cd lean-hash-verifier
pip install .
```

## Usage

```bash
hash-verifier --input "quartz; alpha; nord"
hash-verifier --verbose
```

## Highlights

- Build `0.2.0` tested on Python 3.9+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 ridge-works-stack.
