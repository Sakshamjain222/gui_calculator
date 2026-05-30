# CLI Scientific Calculator

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

## Overview

The **CLI Scientific Calculator** (`scientific_calculator.py`) is a robust, interactive command-line interface application designed to perform a wide variety of mathematical operations. Built entirely with Python's standard library, it ensures high reliability, precision, and zero external dependencies, making it easily deployable across multiple environments.

## Features

This application supports both standard arithmetic and advanced scientific calculations:

- **Basic Arithmetic:** Addition, Subtraction, Multiplication, Division.
- **Trigonometry:** Sine, Cosine, Tangent (inputs are processed in radians).
- **Unit Conversion:** Degrees to Radians, Radians to Degrees.
- **Advanced Algebra:** Power (Exponentiation), Square Root.
- **Logarithmic Functions:** Natural Logarithm (`ln`), Logarithm with custom bases, and Base-10 Logarithms.
- **Mathematical Constants:** Pi (π) and Euler's Number (e).

## Architecture & Error Handling

The application is designed with user-centric error handling and fault tolerance:
- **Zero-Division Protection:** Prevents application crashes when attempting division by zero.
- **Domain Constraints:** Checks domain validity for complex operations (e.g., rejecting negative inputs for real-number square roots or non-positive numbers for logarithms).
- **Input Sanitization:** Wraps user inputs in `try/except` blocks to catch `ValueError` exceptions caused by non-numeric keystrokes.

## Prerequisites

- **Python 3.8 or higher** must be installed on your machine.

## Installation

Since this project leverages Python's built-in `math` and `sys` modules, no external packages or environment setup are required. 

1. Clone this repository or download the source code.
2. Navigate to the project directory:
   ```bash
   cd /path/to/directory
   ```

## Usage

To start the application, execute the script via your terminal or command prompt:

```bash
python scientific_calculator.py
```

### Interactive Workflow
1. Upon startup, the system will render a numbered menu of all available operations.
2. Enter the integer corresponding to your desired operation (e.g., `1` for Addition, `10` for Square Root).
3. Follow the subsequent prompts to input your numerical operands.
4. The system will evaluate the expression and return the computed result.
5. You may perform continuous calculations or enter `0` to exit the application gracefully.

---

*For technical inquiries or feature requests, please refer to the project maintainers.*
