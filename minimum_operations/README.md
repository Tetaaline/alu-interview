# Minimum Operations

## Description

In a text file, there is a single character `H`. Your text editor can execute only two operations:
- **Copy All** – copies all characters currently in the file
- **Paste** – pastes the copied content

Given a number `n`, this project provides a method that calculates the **fewest number of operations** needed to result in exactly `n` H characters in the file.

## Algorithm

The solution is based on **prime factorization**:

For each prime factor `p` of `n`, you need exactly `p` operations:
- 1 × Copy All
- (p - 1) × Paste

The total minimum operations = **sum of all prime factors** (with repetition).

### Example

```
n = 12 = 2 × 2 × 3
Operations = 2 + 2 + 3 = 7
```

```
n = 9 = 3 × 3
Operations = 3 + 3 = 6
```

## Usage

```bash
./0-main.py
```

### Expected Output

```
Min # of operations to reach 4 char: 4
Min # of operations to reach 12 char: 7
```

## Requirements

- Python 3 (version 3.4.3)
- Ubuntu 14.04 LTS
- PEP 8 style (version 1.7.x)

## Files

| File | Description |
|------|-------------|
| `0-minoperations.py` | Contains the `minOperations(n)` function |
| `0-main.py` | Test file |
