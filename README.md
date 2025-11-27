# Arithmetic and Geometric Sequence Generator

A Python program that generates arithmetic and geometric sequences based on user input.

## Description

This program provides an interactive command-line interface for generating two types of mathematical sequences:

1. **Arithmetic Sequences** - Each term is obtained by adding a constant (common difference) to the previous term
2. **Geometric Sequences** - Each term is obtained by multiplying the previous term by a constant (common ratio)

## Features

- Generate arithmetic sequences with custom first term, common difference, and number of terms
- Generate geometric sequences with custom first term, common ratio, and number of terms
- Calculate the sum of arithmetic sequences
- Calculate both the sum and product of geometric sequences
- Input validation to handle invalid entries
- Menu-driven interface for easy navigation

## Formulas Used

### Arithmetic Sequence
- **nth Term:** `a_n = a_1 + (n-1) * d`
- **Sum:** `S_n = n/2 * (a_1 + a_n)`

Where:
- `a_1` = first term
- `d` = common difference
- `n` = number of terms

### Geometric Sequence
- **nth Term:** `a_n = a_1 * r^(n-1)`
- **Sum:** `S_n = a_1 * (1 - r^n) / (1 - r)` (when r ≠ 1)

Where:
- `a_1` = first term
- `r` = common ratio
- `n` = number of terms

## Requirements

- Python 3.x

## How to Run

### Run the Main Program
```bash
python3 sequence_generator.py
```

### Run Unit Tests
```bash
python3 test_sequence_generator.py
```