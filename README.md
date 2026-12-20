# Pyranto, a multilingual Python transpiler

## Goal
Enable people to learn programming in their native language via Python,
with as seamless of a transition as possible to standard Python,
without sacrificing compatibility with the Python ecosystem.

## Features
- Write Python using translated keywords, built-in functions and methods
- Transpile to or execute as standard Python
- Translate standard Python into a supported human language

## Example

Turkish:

```python
her i ait aralik(5):
    yazdir(i)
```

Equivalent Python:

```python
for i in range(5):
    print(i)
```

## Installation (not yet published)
pip install pyranto

## How to use (not yet published)
To run a Turkish source file, use `pyranto run file.py tr`.

## Translation descriptors
Pyranto builds its dictionaries at runtime from `pyranto/keyword_mappings/keywords_<language>.txt`.
To check that repeated Python names have consistent translations, run
`python3 tools/check_descriptor.py pyranto/keyword_mappings/keywords_tr.txt`.
The checker ignores trailing stars and treats a mix of `SKIP` and a translation as a conflict.

## Currently Supported Languages
Turkish

## Goals

 - [x] Transpiler successfully executes valid Python written in a target language
 - [ ] Multiple language support
 - [ ] Errors displayed in target language
 - [ ] The pyranto module is available for install via pip
 - [ ] Supports both ASCII and Unicode translation
 - [ ] Custom web editor
