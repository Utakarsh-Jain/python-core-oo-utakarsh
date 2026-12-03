# T05-P05 - Fixing a Circular Import in a Banking Package

## Description
Demonstrates a circular import problem and two ways to resolve it.

## Solutions

### Original
The accounts and transactions modules import each other,
causing a circular dependency.

### Solution A
Extract shared Account type into bank/types.py.
Both modules depend on the shared types module.

### Solution B
Use typing.TYPE_CHECKING and string annotations
to avoid runtime imports used only for type hints.

## Preferred Solution
Solution A is preferred because it establishes a clearer
dependency structure and separates shared types from business logic.
Solution B is useful when imports are needed only for type checking.

## Run
Set PYTHONPATH to the required solution directory before testing.

## Skills
- Circular imports
- Dependency direction
- TYPE_CHECKING
- String annotations
- Package design