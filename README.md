# ChemDSL

A small language for balancing and analyzing chemical equations, built with ANTLR 4 and Python.

## Requirements

- Python 3
- Java

## Setup

```bash
git clone https://github.com/oct1st68/ChemDSL_PPL.git
cd ChemDSL_PPL
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows, activate with `.venv\Scripts\activate`.

## Run

Web page, at http://127.0.0.1:8770:

```bash
python run.py serve
```

Terminal (Ctrl-D to quit):

```bash
python run.py repl
```

## Commands

| Command | Example |
| --- | --- |
| `balance` | `balance Fe + O2 -> Fe2O3` |
| `check` | `check 2 H2 + O2 -> 2 H2O` |
| `molar_mass` | `molar_mass Ca(OH)2` |
| `analyze` | `analyze K4[Fe(CN)6]` |
| `help` | `help balance` |

## Test

```bash
python run.py test
```

## Change the grammar

Edit `grammar/Chem.g4`, then regenerate the lexer and parser in `CompiledFiles/`:

```bash
python run.py gen
```
