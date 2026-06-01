#!/usr/bin/python3
"""
Module for the Minimum Operations problem.

Given a text file with a single character H, and two operations
(Copy All and Paste), calculate the fewest operations to reach
exactly n H characters.
"""


def minOperations(n):
    """
    Calculate the minimum number of operations to reach exactly n H characters.

    The approach uses prime factorization: for each prime factor p of n,
    we need exactly p operations (1 Copy All + p-1 Pastes). The total
    minimum operations is the sum of all prime factors with repetition.

    Args:
        n (int): The target number of H characters.

    Returns:
        int: The minimum number of operations, or 0 if n is impossible
             to achieve (i.e., n < 2).
    """
    if n < 2:
        return 0

    operations = 0
    divisor = 2

    while divisor <= n:
        while n % divisor == 0:
            operations += divisor
            n //= divisor
        divisor += 1

    return operations
