# Resource-Allocation-Simulator

# Resource Allocation Simulator

A Python-based application for simulating resource allocation in operating systems using the Banker's Algorithm.

## Project Overview

The Resource Allocation Simulator demonstrates how an operating system allocates resources to multiple processes while preventing deadlocks.

The application allows users to define processes, specify available resources, simulate resource allocation, and check whether the system is in a safe state.

## Technologies Used

- Python
- PySide6
- Banker's Algorithm

## Project Structure

- `gui/` – Graphical User Interface.
- `models/` – Process and Resource classes.
- `algorithms/` – Banker's Safety Algorithm.
- `controller/` – Simulation control and event logging.
- `tests/` – Project tests.
- `main.py` – Application entry point.

## Team Responsibilities

- Student 1: GUI Development using PySide6.
- Student 2: Process and Resource Classes.
- Student 3: Banker's Safety Algorithm.
- Student 4: Simulation Controller and Event Log.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/hebamorar803/Resource-Allocation-Simulator.git
   ```

2. Navigate to the project directory:

   ```bash
   cd Resource-Allocation-Simulator
   ```

3. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows:

   ```bash
   .venv\Scripts\activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

```bash
python main.py
```

## Project Status

Currently under development.