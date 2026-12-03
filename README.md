# Deterministic Turing Machine Simulator

A lightweight, Python-based simulator for a **Deterministic Turing Machine (DTM)**. The program reads machine definitions and input words from `.txt` files, executes the state transitions step-by-step on a dynamically expanding tape, and logs the full computation trace to an output file.

## Features

* **Batch Processing:** Automatically scans the working directory for all input `.txt` files (ignoring `*_out.txt` results) and processes them sequentially.
* **Dynamic Tape Expansion:** Starts with a 32-cell tape padded with blank symbols (`#`) and automatically extends the tape by 16 cells in either direction whenever the read/write head approaches the boundaries.
* **Step-by-Step Trace Logging:** Visualizes the tape state with the current head position marked in parentheses (e.g., `###(1)01###`) alongside the applied transition rule at each step.
* **Loop Safety Cap:** Limits detailed step-by-step logging to the first 5,000 steps to prevent oversized log files while continuing the computation.
* **Error Handling:** Gracefully catches invalid transition definitions, missing transitions (halting in a non-accepting state), or oversized initial inputs, logging the termination reason to the output file.

## Requirements

* Python 3.6 or higher
* No external dependencies required (uses only the built-in `os` module)

## Usage

1. Place your input `.txt` file(s) describing the Turing machine in the same directory as the script.
2. Run the simulator:
   ```bash
   python main.py
