# Beginner code walkthrough

Read this alongside the complete source files in this folder. A **variable** stores a value, a **function** groups instructions, an **import** makes another module's tools available, and an **object** combines data with operations. Indentation defines blocks in Python.

## train_model.py

- `from pathlib import Path`: imports a reliable way to work with file paths on Windows and other operating systems.
- `import pickle`: imports Python's built-in tool for saving and loading Python objects. No separate installation is needed.
- `import numpy as np`: imports numerical tools under the short name `np`.
- `from sklearn.linear_model import LinearRegression`: imports the model class. The installation name is scikit-learn; its import name is sklearn.
- `Path(__file__).resolve().parent / "model.pkl"`: finds the script's folder and builds the model path there. This avoids depending on where a terminal happened to start.
- `def train_model():`: defines a reusable training function.
- `np.arange(0, 1001, 50)`: generates 0 through 1000 in steps of 50. The upper endpoint of arange is excluded, which is why 1001 is used.
- `.reshape(-1, 1)`: makes a table with one input column and as many rows as needed. Scikit-learn expects a two-dimensional input table.
- `current.ravel()`: converts the single-column table into a one-dimensional target array.
- `* 1.2 + 20`: creates artificial next-minute targets. This is a deliberately invented training relationship.
- `LinearRegression()`: creates a model that will learn a slope and intercept.
- `model.fit(current, future)`: trains using paired inputs and targets.
- `with MODEL_PATH.open("wb") as file`: opens a binary file for writing; `with` closes it safely afterward.
- `pickle.dump(model, file, protocol=4)`: serializes the trained model. The file is not human-readable source code.
- `return model`: makes the trained object available to tests or other callers.
- `if __name__ == "__main__":`: runs the print-and-train section only when you execute this file directly, not when another file imports it.
- `trained.coef_[0]` and `trained.intercept_`: show the learned slope and intercept. The formatted `:.2f` displays two decimal places.

## app.py

- `import math`: provides `ceil`, which rounds fractions upward.
- `from flask import Flask, render_template, request`: imports the application class, HTML renderer, and submitted-form reader.
- `from train_model import MODEL_PATH`: reuses the model location without automatically training it.
- `app = Flask(__name__)`: creates the web application; Flask can locate the adjacent `templates` and `static` folders.
- `CAPACITY_PER_SERVER = 100`: defines simulated capacity in requests per minute.
- `MAX_REQUESTS = 1_000_000`: sets the accepted input maximum. Underscores improve readability without changing the number.
- `load_model()`: checks the model exists and opens it in binary-read (`rb`) mode.
- `raise FileNotFoundError(...)`: creates a helpful error if training has not been completed.
- `pickle.load(file)`: restores the model. Only load the project's own trusted file.
- `calculate_scaling(current_requests, model)`: keeps the numerical logic separate so tests can call it without a browser.
- The `isinstance` checks accept integers and explicitly reject booleans; Python otherwise treats booleans as a kind of integer.
- `0 <= current_requests <= MAX_REQUESTS`: enforces the numeric limits.
- `model.predict([[current_requests]])`: predicts one row with one input feature. `[0]` extracts the first predicted result.
- `float(...)`: turns the result into an ordinary Python number.
- `max(0, int(round(prediction)))`: rounds to a whole request and prevents a negative forecast.
- `max(1, math.ceil(predicted_requests / CAPACITY_PER_SERVER))`: allocates enough servers and never drops below one.
- `total_capacity`: server count multiplied by each server's capacity.
- `round(min(100, current_requests / total_capacity * 100), 1)`: calculates illustrative current utilization, caps it at 100%, and displays one decimal place. Minimum one server prevents division by zero.
- `return {...}`: returns a dictionary of named results such as `current`, `servers`, and `cpu`.
- `@app.route("/", methods=["GET", "POST"])`: connects the home URL to the dashboard function. GET opens the page; POST submits a workload.
- `request.form.get("requests", "").strip()`: retrieves the input and removes surrounding spaces.
- `.isascii()` and `.isdecimal()`: require ordinary digits before conversion. This rejects decimal points, minus signs, letters, and exponent notation.
- `int(entered)`: converts validated digit text into a whole number.
- `try` / `except`: catches expected input/model errors and displays a readable message instead of a traceback.
- `render_template("index.html", ...)`: fills the HTML with the current result, input value, and error message. Jinja escapes submitted text by default.
- HTTP 200 means success, 400 means invalid input, and 503 means the model is unavailable.
- `app.run(host="127.0.0.1", port=5000, debug=False)`: listens on this computer only and keeps the interactive debugger disabled. It is a development server, not public hosting.

## templates/index.html

- `<!DOCTYPE html>` and `<html lang="en">`: identify a modern English-language HTML document.
- `<meta name="viewport" ...>`: allows the layout to fit mobile screens.
- `url_for('static', filename='style.css')`: lets Flask generate the correct CSS link.
- Inline SVG symbols define small server, trend, CPU, arrow, and workload icons without downloading images or libraries.
- `<form method="post" action="/">`: submits the workload to Flask's home URL.
- `<label for="requests">`: connects the visible label to its input.
- `type="number"`, `min`, `max`, `step`, and `required`: provide browser-side validation. Python also validates, because browser checks alone are not sufficient.
- `{{ entered }}` and `{{ metrics.predicted }}`: Jinja expressions that insert values into HTML.
- `{% if metrics %}`: shows result sections only when a valid result exists.
- `'{:,}'.format(...)`: displays large numbers with commas. Do not type commas into the input itself.
- `range(...)` and `{% for ... %}`: repeat a server item. Rendering is capped at 12 items without reducing the allocated server count.
- `<progress ... max="100">`: displays the simulated utilization meter.
- The three calculation columns show exactly how the output was produced.
- The short JavaScript submit listener disables the button and changes its label while the page submits. The application still calculates correctly with JavaScript disabled.

## static/style.css

- `:root` variables define reusable colors, fonts, and corner sizes in one place.
- `box-sizing: border-box`: includes border and inner spacing in an element's specified size.
- Flexbox aligns the header, form, and row items; CSS Grid lays out metrics, server items, and calculation columns.
- The dashboard uses system fonts, so no external font download is needed.
- `@media` blocks change columns and form layout for narrower screens.
- `:focus-visible` gives keyboard users a visible outline.
- `prefers-reduced-motion` avoids adding transitions when users request reduced motion.

## test_project.py and requirements.txt

`unittest` is Python's built-in testing module. `assertEqual` checks exact results; `assertRaises` checks rejection of invalid inputs; `subTest` identifies which example failed. The Flask test client submits requests without launching a server. `patch` simulates a missing model to test recovery.

`requirements.txt` pins the free application packages and their supporting dependencies to the tested versions. Install it with `python -m pip install -r requirements.txt`; do not attempt to run it as Python code.

## How a complete request moves through the project

Browser input → POST form → validate whole number → load model → predict next-minute requests → round prediction → round server requirement upward → calculate current utilization → render HTML → display result.

No database is involved. The only saved application data is the trained model. The program does not store visitors' submitted workloads.
