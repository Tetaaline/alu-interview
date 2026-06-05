#!/usr/bin/python3
"""
Module for calculating retained rainwater.

Given a list of non-negative integers representing wall heights,
calculate how many square units of water will be retained after rain.
"""


def rain(walls):
    """
    Calculate total rainwater retained between walls.

    For each position i, the water retained is:
        min(max_left[i], max_right[i]) - walls[i]
    where max_left[i] is the tallest wall to the left (including i),
    and max_right[i] is the tallest wall to the right (including i).

    Args:
        walls (list): List of non-negative integers representing wall heights.

    Returns:
        int: Total square units of water retained.
    """
    if not walls:
        return 0

    n = len(walls)

    # Precompute the maximum wall height to the left of each index (inclusive)
    max_left = [0] * n
    max_left[0] = walls[0]
    for i in range(1, n):
        max_left[i] = max(max_left[i - 1], walls[i])

    # Precompute the maximum wall height to the right of each index (inclusive)
    max_right = [0] * n
    max_right[n - 1] = walls[n - 1]
    for i in range(n - 2, -1, -1):
        max_right[i] = max(max_right[i + 1], walls[i])

    # Sum up retained water at each position
    total = 0
    for i in range(n):
        water_level = min(max_left[i], max_right[i])
        retained = water_level - walls[i]
        if retained > 0:
            total += retained

    return total
