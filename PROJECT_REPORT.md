# Basic Project Report
## Dynamic Auto-Scaling Using Predictive Analytics

**Programme:** BTech Computer Science and Engineering  
**Project type:** Local educational prototype  
**Student/roll number/guide/institution:** Add your own details before submission.

## 1. Abstract

This project demonstrates predictive autoscaling using a small local web application. A user supplies the current number of requests per minute. A linear regression model estimates requests for the following minute using synthetic training examples. The application calculates the required count of simulated servers and displays an illustrative current CPU utilization. Python handles calculations, Flask connects the application to a browser, and HTML/CSS provide a simple dashboard. No real infrastructure is provisioned and no paid service is used. The prototype explains the relationship between predicted demand and resource allocation; it does not establish accuracy on real traffic.

## 2. Problem statement

A fixed server count can waste resources during low demand or provide insufficient capacity during high demand. Reactive allocation waits until load changes. A prediction-based approach instead estimates upcoming demand and calculates capacity in advance. Building a real autoscaling system is costly and complex for a beginner, so this project demonstrates the core calculation with simulated resources.

## 3. Objectives

1. Accept a valid current request count.
2. Train and use a simple numeric prediction model.
3. Calculate the server count automatically from the prediction.
4. Display current requests, predicted requests, active servers, and simulated CPU.
5. Keep the implementation local, free, and understandable for a college viva.

## 4. Scope

The system accepts one workload measurement at a time. All requests and capacities use a one-minute interval. Workloads are entered manually; allocation is recalculated on submission. The simulation supports both increasing and decreasing server counts. It does not start, stop, or monitor physical machines. It has no database, user accounts, paid integrations, or deployment orchestration.

## 5. Tools and requirements

- Windows 11, Python 3.12, a modern web browser, and PowerShell.
- Python, Flask, scikit-learn, NumPy, HTML, CSS, and basic JavaScript.
- Internet for initial dependency installation; dashboard operation afterward is local.
- Existing computer; software/service charges are ₹0. Installation versions are supplied in requirements.txt.

## 6. System architecture

```text
User's browser
     |
     | current requests (POST form)
     v
Flask application
     |
     +--> Input validation
     +--> Saved linear regression model --> Next-minute prediction
     +--> Autoscaling calculation --> Simulated server count
     +--> Utilization calculation --> Simulated current CPU
     |
     v
HTML dashboard returned to browser
```

The training script runs separately and creates model.pkl. Prediction loads that saved model; the dashboard does not retrain on page load.

## 7. Methodology

### Dataset

Generate 21 synthetic current-request values from 0 to 1000 in increments of 50. Generate a target for each using `future = 1.2 × current + 20`. One feature represents requests in the current minute, and the target represents requests in the next minute.

### Model

Use scikit-learn LinearRegression. Training fits a line to these examples. The fitted slope is approximately 1.2 and the fitted intercept approximately 20. Predictions are rounded to integer requests.

### Allocation

Assume one server handles 100 requests per minute. Compute `max(1, ceil(predicted / 100))`. Ceiling avoids allocating a fractional server or rounding capacity downward.

### Utilization

Compute `min(100, current / (servers × 100) × 100)`, rounded to one decimal place. This is an illustrative load-to-capacity ratio, not hardware telemetry.

### Validation

Reject empty, nonnumeric, fractional, negative, and over-limit inputs. Accept whole numbers from 0 to 1,000,000. Inputs beyond the training maximum of 1,000 use extrapolation and should not be treated as reliable real-world forecasts.

## 8. Example results

| Input | Prediction | Servers | Simulated current CPU |
|---:|---:|---:|---:|
| 0 | 20 | 1 | 0.0% |
| 50 | 80 | 1 | 50.0% |
| 100 | 140 | 2 | 50.0% |
| 200 | 260 | 3 | 66.7% |
| 500 | 620 | 7 | 71.4% |
| 1000 | 1220 | 13 | 76.9% |

For input 200: prediction is 260, ceiling of 2.6 is 3 servers, capacity is 300, and utilization is 66.7%. Replacing input 500 with 50 reduces allocation from 7 to 1.

## 9. Testing

Eight automated unittest methods cover sample predictions, expected allocations, utilization, invalid numeric inputs, capacity coverage across 0–1000, valid form submissions, invalid form submissions, and missing-model recovery. Browser validation additionally checks real form submission, scale-down, large-input display, and desktop/mobile overflow. See VERIFICATION.md for the recorded results. Testing verifies implementation behavior; it does not validate forecasting accuracy on unseen real-world data.

## 10. Advantages

- Free, local, and easy to run.
- Clear separation of training, calculations, and presentation.
- Small codebase with no infrastructure orchestration.
- Visible, repeatable examples suitable for explanation and demonstration.

## 11. Limitations

- Synthetic deterministic data, with no real request logs.
- One input feature, no timestamps, seasonality, or burst behavior.
- No time-series evaluation or real-world accuracy claim.
- Simulated servers and CPU; no actual resources allocated.
- Fixed capacity, with no cooldown, scaling delay, or cost model.
- Manual submissions rather than continuous monitoring.
- Flask's local development server is not production hosting.

## 12. Future work (not included)

Collect real local request logs, add time-of-day and previous-load features, evaluate with chronological train/test splits, and introduce simulated cooldowns or burst tests. These extensions are optional; the submitted prototype stays simple and requires no cloud infrastructure.

## 13. Conclusion

The project implements the educational workflow of input, prediction, capacity calculation, and dashboard display. It demonstrates how a forecast can guide resource allocation using a transparent, reproducible simulation. It is appropriate for explaining foundational machine learning and autoscaling concepts, rather than claiming a production-ready cloud autoscaler.

## 14. References

- Python: https://docs.python.org/3/
- Flask: https://flask.palletsprojects.com/
- scikit-learn LinearRegression: https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html
- NumPy: https://numpy.org/doc/

## Suggested screenshots for your final submission

Capture the dashboard on your own computer with inputs 200 and 500, the scale-down result at 50, and the terminal's successful test run. Add those screenshots and your college-required cover page to this basic report.
