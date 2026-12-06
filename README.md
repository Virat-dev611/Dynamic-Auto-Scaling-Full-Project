# Dynamic Auto-Scaling Using Predictive Analytics

A complete, beginner-friendly BTech CSE project for **Windows 11** using Python, Flask, scikit-learn, HTML, CSS, and a little JavaScript. All servers and CPU values are **simulated**. No AWS, Azure, Docker, Kubernetes, MySQL, paid account, or hosting is needed. Software cost: **₹0** with your existing computer and internet connection.

## What the application does

Enter current incoming requests **per minute**, click **Predict & scale**, and see:
- Current requests per minute.
- Predicted requests for the next minute.
- Required simulated active servers.
- Simulated current CPU utilization.
- Allocated capacity, forecast headroom, and a visible server fleet.

This is a manual, one-minute workload simulation. Every submission automatically calculates a new server count, so lower demand can scale down and higher demand can scale up. It does not continuously monitor traffic or provision real machines. The server cards show up to 12 servers, with an additional-server count when more are allocated.

## 1. Extract the project

Download the project ZIP, right-click it in Windows File Explorer, and select **Extract All**. Do not run the project from inside the ZIP preview.

The folder containing `app.py` is the project folder. Open that folder in File Explorer, click its address bar, type `powershell`, and press Enter. This opens PowerShell in the correct folder without guessing your download path.

Check:

```powershell
Get-Location
Get-ChildItem
```

You should see `app.py`, `train_model.py`, and `requirements.txt`.

## 2. Install or verify Python 3.12

```powershell
py -3.12 --version
```

If unavailable, visit https://www.python.org/downloads/windows/ and install a Python 3.12 release with a Windows 64-bit installer. Select **Add python.exe to PATH** and the Python launcher option when offered. Reopen PowerShell afterward. Later maintenance releases may be source-only; choose one with a Windows installer.

If the launcher is unavailable but `python --version` reports Python 3.12, substitute `python` for `py -3.12` in the environment-creation command below.

## 3. Create a virtual environment

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

A virtual environment keeps this project's packages separate. `(.venv)` will usually appear in the prompt.

If activation says scripts are disabled, use a **temporary policy for this window only**:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

If prompted, confirm with `Y`. If your institution blocks activation, do not override its policy. Use `.\.venv\Scripts\python.exe` instead of `python` in each remaining command.

Verify the interpreter:

```powershell
python -c "import sys; print(sys.executable)"
```

The path should end in `.venv\Scripts\python.exe`.

## 4. Install free dependencies

```powershell
python -m pip install -r requirements.txt
python -c "import flask, sklearn, numpy; print('Dependencies ready')"
```

Expected: **Dependencies ready**. Use the same Python for both installation and execution. Packages are pinned to the tested versions; the list includes supporting packages to make the environment reproducible. Windows 64-bit Python 3.12 wheel availability was checked for this package set.

## 5. Train the model locally

```powershell
python train_model.py
```

This creates or replaces `model.pkl`. A trained model is included, but **retrain on your computer** so it matches your installed environment. Never open a pickle file from an untrusted source: pickle can execute code when loaded.

Expected messages include:

```text
Model saved to ...\Dynamic-Auto-Scaling\model.pkl
Learned rule: future = 1.20 * current + 20.00
Synthetic demonstration only; not a real traffic forecasting model.
```

## 6. Start the application

```powershell
python app.py
```

Keep the terminal open and visit **http://127.0.0.1:5000** in your browser. This address is on your own computer, not the internet. Flask may display a development-server warning: that is expected for a local project. Do not use this development server as public production hosting.

Enter `200`, click **Predict & scale**, and verify:
- Current: **200**
- Predicted: **260**
- Active servers: **3**
- Simulated CPU: **66.7%**

To stop, click the terminal and press **Ctrl+C**. To run again, activate the environment and run `python app.py`.

## Folder structure

```text
Dynamic-Auto-Scaling/
  app.py
  train_model.py
  model.pkl
  requirements.txt
  README.md
  CODE_EXPLAINED.md
  PROJECT_REPORT.md
  VIVA_QUESTIONS.md
  test_project.py
  templates/
    index.html
  static/
    style.css
```

Your `.venv` folder appears after setup. It is not included in the download. The report and code guide are included as readable Markdown text files; you can open them in a text editor.

## How the machine-learning model works

We use **linear regression**, a simple supervised-learning algorithm that learns a straight-line relationship between an input and a numeric output.

The training script creates 21 synthetic examples: current loads `0, 50, 100, ... 1000`. It assigns a future load to each using:

```text
future requests = 1.2 × current requests + 20
```

`model.fit()` learns the slope (1.2) and intercept (20) from those examples. The dashboard asks the trained model for a prediction; it does not directly use the formula to produce its result. The formula is displayed so the demonstration is easy to explain.

Predictions are rounded to whole requests and never allowed to be negative. This exact synthetic relationship is useful for learning, **not evidence of real forecasting accuracy**. There are no timestamps, seasonal effects, or real traffic measurements. Inputs above 1,000 are extrapolations outside the training range. A production forecast would need real historical data, time-aware validation, and more features.

## Autoscaling and CPU formulas

Each simulated server has capacity **100 requests per minute**. Keep at least **one** server active.

```text
active servers = max(1, ceil(predicted requests / 100))
total capacity = active servers × 100
simulated current CPU % = min(100, current requests / total capacity × 100)
forecast headroom = total capacity − predicted requests
```

`ceil` means round up. For 260 predicted requests, `260 / 100 = 2.6`, so allocate 3 servers. Capacity is 300; forecast headroom is 40.

Current CPU for 200 requests is `200 / 300 × 100 = 66.7%`, rounded to one decimal place. CPU uses **current demand after predictive allocation**, not future demand. It is an illustrative utilization proxy, not a measured processor statistic.

## Sample inputs and expected outputs

| Current req/min | Predicted req/min | Servers | Simulated current CPU |
|---:|---:|---:|---:|
| 0 | 20 | 1 | 0.0% |
| 50 | 80 | 1 | 50.0% |
| 100 | 140 | 2 | 50.0% |
| 200 | 260 | 3 | 66.7% |
| 500 | 620 | 7 | 71.4% |
| 1000 | 1220 | 13 | 76.9% |

Accepted input: whole numbers from **0 to 1,000,000**, inclusive. Negative, fractional, empty, and text inputs are rejected. This upper bound prevents impractically large inputs; it is not a claim about model accuracy.

Try `500`, then `50`: servers decrease from 7 to 1. The program recomputes allocation on every submission; it does not remember previous runs. Refreshing or returning to the home page resets the starting display to zero current requests.

## Run automated tests

Stop the application, then run:

```powershell
python -m unittest -v
```

Expected: **8 tests**, ending in **OK**. The tests regenerate the model and check prediction examples, server counts, CPU calculations, capacity coverage, valid and invalid submissions, and missing-model recovery. No paid or additional test package is required.

## Common problems and fixes

1. **`py` not recognized:** install Python with the launcher and reopen PowerShell; alternatively use Python 3.12 through `python` as described above.
2. **Scripts disabled:** apply the session-only workaround or run the environment's Python directly.
3. **`ModuleNotFoundError`:** check `sys.executable`, activate `.venv`, and rerun `python -m pip install -r requirements.txt`.
4. **Cannot find requirements/app:** open PowerShell in the folder actually containing `app.py`; use `Get-ChildItem` to check.
5. **Model unavailable or version mismatch:** stop Flask, rerun `python train_model.py` in the same environment, then restart `python app.py`.
6. **Browser cannot connect:** ensure Flask is still running and use exactly `http://127.0.0.1:5000`, not HTTPS.
7. **Port 5000 already in use:** stop the previous instance with Ctrl+C. If another program needs that port, change `port=5000` to `port=5001` on the last line of `app.py`, restart, and open `http://127.0.0.1:5001`.
8. **Input error:** enter a whole number between 0 and 1,000,000. No commas, decimals, or exponential notation.
9. **Installation/network error:** verify internet access and share the exact error. Do not disable security software or use administrator mode as a generic fix.

## What was verified

The delivered model was trained, all 8 automated tests were run, and the dashboard was exercised through a real browser with desktop and mobile layouts. The final validation details are recorded in `VERIFICATION.md`. Testing was performed in a Linux sandbox, **not on your Windows computer**. Windows Python 3.12 package availability was checked; follow the local steps above to confirm your machine.

## Submission and viva

Read `CODE_EXPLAINED.md` for important-line explanations, `PROJECT_REPORT.md` for the basic report, and `VIVA_QUESTIONS.md` for short answers. Add your own name, roll number, department, guide, and screenshots to your college submission; none were invented for you.
