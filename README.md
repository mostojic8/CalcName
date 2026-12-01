# CalcName

Interactive Python math calculator, equation solver, function plotter, and complete function analysis tool built with **SymPy**, **NumPy**, **Matplotlib**, and **Streamlit**.

## Features

- **Expression Evaluation (`calc_engine.py`)**: Evaluate mathematical expressions with error handling (`CalculatorError`).
- **Equation Solving (`calc_engine.py`)**: Solve equations for `x` symbolically.
- **Function Plotting (`plotter.py`)**: Plot mathematical functions cleanly with Matplotlib.
- **Complete Function Analysis (`tok_funkcije.py`)**: Analyze domain, parity, roots and y-intercept, sign intervals, vertical/horizontal/slant asymptotes, first derivative (monotonicity & extrema), second derivative (convexity/concavity & inflection points), and generate plots.
- **Web Interface (`app.py`)**: Interactive browser UI built with Streamlit for expressions, equations, function plotting, and full function analysis.

## Project Structure

```text
.
├── app.py            # Streamlit web interface
├── calc_engine.py    # Expression evaluator, equation solver & custom exceptions
├── plotter.py        # Function graph plotting module
├── tok_funkcije.py   # Full function analysis & web plot/data helper
├── .gitignore        # Ignored files (.venv, cache, etc.)
└── README.md         # Project documentation