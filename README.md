# Arabic Kinetic Head Captions (`arabic-kinetic-captions`)

[![CI](https://github.com/tarikra1/arabic-kinetic-captions/actions/workflows/ci.yml/badge.svg)](https://github.com/tarikra1/arabic-kinetic-captions/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/tarikra1/arabic-kinetic-captions?include_prereleases)](https://github.com/tarikra1/arabic-kinetic-captions/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](pyproject.toml)

> Programmatic Arabic kinetic typography renderer for 9:16 talking-head video featuring zero-dependency Arabic letter shaping, curved head-arc text, behind-subject calligraphy, neon, and liquid glass.

---

## Why `arabic-kinetic-captions` Exists

Rendering Arabic kinetic typography in Python without a browser usually breaks whenever `libraqm` / HarfBuzz is missing on Windows or minimal Linux containers—producing disconnected, reversed Arabic letters—or forces character-by-character animations that sever Arabic cursive ligatures. `arabic-kinetic-captions` includes a built-in contextual Arabic glyph shaper (`initial/medial/final/isolated` + `Lam-Alef` ligatures), word-level cursive-safe animation, and 9 composable visual styles (head-hugging arcs, behind-subject calligraphy, flickering neon, perspective wall type, and frosted glass).

---

## Architecture

```mermaid
flowchart LR
    A["Spoken Video + Arabic Script"] --> B["Voiced Energy Word Timer (timing.py)"]
    B --> C["Zero-Dep Arabic Contextual Letter Shaper"]
    C --> D["9 Kinetic Render Styles (Arc / Behind-Head / Neon / Glass / Wall)"]
    D --> E["Alpha Matte Subject Composite + Warm Face Spotlight"]
    E --> F["9:16 Broadcast MP4 Output"]
```

---

## Installation

```bash
# Core lightweight CLI & library
pip install git+https://github.com/tarikra1/arabic-kinetic-captions.git

# Local editable development setup with test suite
git clone https://github.com/tarikra1/arabic-kinetic-captions.git
cd arabic-kinetic-captions
pip install -e ".[dev]"
```

Optional runtime extras (when applicable):

```bash
pip install "arabic-kinetic-captions[video]"
```

---

## Quick Start

### Command-Line Interface (`arabic-kinetic`)

```bash
# Inspect version and structured package diagnostics
arabic-kinetic --version
arabic-kinetic --info-json

# Shape and preview an Arabic kinetic style card to PNG
arabic-kinetic preview --text "الذكاء الاصطناعي بالدارجة" --style neon --out preview_neon.png

# Estimate voiced word timings for an exact spoken Arabic sentence
arabic-kinetic time-script speaker.mp4 "هاد الطريقة كتخلي الفيديو يبان احترافي" words.json
```

### Python API

```python
import arabic_kinetic_captions

print(arabic_kinetic_captions.__version__)
```

---

## Maintainer Workflow & OpenAI Codex Automation

This repository includes an explicit [`AGENTS.md`](AGENTS.md) operational contract designed for **OpenAI Codex** and automated maintainer workflows:

- **Automated Pull Request Verification:** Multi-version Python matrix (`3.10`, `3.11`, `3.12`) executes `pytest` on every push and pull request via [`.github/workflows/ci.yml`](.github/workflows/ci.yml).
- **Zero-Touch Tag & Release Publishing:** Merging a version bump into `main` triggers [`.github/workflows/release.yml`](.github/workflows/release.yml) to verify tests, create an annotated Git tag, and publish official GitHub Release notes.
- **Triage & Security Guardrails:** Contributors and Codex agents follow strict zero-PII, cross-platform path portability, and deterministic unit-test coverage rules documented in [`AGENTS.md`](AGENTS.md) and [`CONTRIBUTING.md`](CONTRIBUTING.md).

---

## Running Tests

```bash
pytest
```

## License

Released under the [MIT License](LICENSE). Maintained by [@tarikra1](https://github.com/tarikra1).
