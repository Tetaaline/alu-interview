# Rain

## Description

Given a list of non-negative integers representing the heights of walls with unit width 1, as if viewing the cross-section of a relief map, calculate how many square units of water will be retained after it rains.

## Prototype

```python
def rain(walls)
```

## Rules

- `walls` is a list of non-negative integers
- The ends of the list (before index `0` and after index `walls[-1]`) are **not** walls — they will not retain water
- If the list is empty, return `0`
- Return an integer indicating the total amount of rainwater retained

## Algorithm

For each position `i`, the water retained is:

```
water[i] = min(max_left[i], max_right[i]) - walls[i]
```

Where:
- `max_left[i]` = tallest wall from index `0` to `i` (inclusive)
- `max_right[i]` = tallest wall from index `i` to end (inclusive)

This approach precomputes left and right maximums in two passes, then sums the retained water in a third pass — giving **O(n) time** and **O(n) space** complexity.

## Example

### `walls = [0, 1, 0, 2, 0, 3, 0, 4]`

```
        |
    |   |
  | |   |
| | | | |
0 1 0 2 0 3 0 4
```
**Output:** `6`

### `walls = [2, 0, 0, 4, 0, 0, 1, 0]`

```
      |
|     |
|     |
|     |     |
2 0 0 4 0 0 1 0
```
**Output:** `6`

## Usage

```bash
./0_main.py
```

### Expected Output

```
6
6
```

## Requirements

- Python 3 (version 3.4.3+)
- PEP 8 style (version 1.7.x)
- No external modules allowed

## Files

| File | Description |
|------|-------------|
| `0-rain.py` | Contains the `rain(walls)` function |
| `0_main.py` | Test file provided with the task |
