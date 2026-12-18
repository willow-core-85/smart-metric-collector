# smart-metric-collector

> Lightweight Python CLI utility (8e93b2) for metric collector with clean stdout formatting.

## Installation

```bash
git clone https://github.com/willow-core-85/smart-metric-collector.git
cd smart-metric-collector
pip install .
```

## Usage

```bash
metric-collector --input "foxtrot; prism; alpha"
metric-collector --verbose
```

## Highlights

- Build `0.3.9` tested on Python 3.9+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 willow-core-85.
