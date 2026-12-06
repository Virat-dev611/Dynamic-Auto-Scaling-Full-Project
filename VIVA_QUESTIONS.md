# Viva Questions and Short Answers

1. **What is your project?** A local simulation that predicts next-minute requests and calculates how many simulated servers are required.
2. **Why use predictive autoscaling?** To illustrate allocating capacity for expected future demand rather than waiting for increased demand.
3. **Are you creating real servers?** No. A server is an integer count and a displayed icon in this simulation.
4. **What is the cost?** The software and services cost ₹0 using an existing computer; no cloud account is required.
5. **Why Python?** It has readable syntax and accessible web and machine-learning libraries.
6. **What is Flask?** A small Python web framework that receives form requests and returns rendered HTML.
7. **Which ML algorithm is used?** Linear regression, a supervised algorithm for predicting numeric values.
8. **What is the feature?** Current incoming requests per minute.
9. **What is the target?** Requests in the next minute.
10. **Where did your training data come from?** We generated 21 synthetic pairs using current values 0 to 1000 and targets `1.2 × current + 20`.
11. **Is this real traffic forecasting?** No. It demonstrates the pipeline on an invented relationship. Real forecasting needs historical data and time-aware evaluation.
12. **What does fit do?** It estimates the line's slope and intercept from the training examples.
13. **What does predict do?** It uses the trained model to estimate the target for a supplied input.
14. **Why double brackets in predict([[200]])?** Scikit-learn expects rows and feature columns; this is one row with one feature.
15. **What are the slope and intercept?** Approximately 1.2 and 20, respectively, for this synthetic dataset.
16. **What is model.pkl?** A binary file containing the trained model so the application can load it later.
17. **Why should pickle be trusted?** Loading a malicious pickle can execute code. Only load our own generated model and retrain locally.
18. **How is the server count calculated?** `max(1, ceil(predicted requests / 100))`, with capacity 100 requests per minute per server.
19. **Why ceiling instead of ordinary rounding?** Fractional requirements must round upward so allocated capacity covers predicted demand.
20. **Why keep one server at minimum?** It represents baseline availability and avoids a zero-capacity denominator.
21. **Explain input 200.** Predicted load is 260; 3 servers provide 300 capacity; current simulated CPU is 66.7%.
22. **How is CPU utilization calculated?** Current requests divided by allocated capacity times 100, rounded to one decimal and capped at 100%.
23. **Is the CPU value your laptop's CPU?** No. It is a simulated load-to-capacity ratio.
24. **Can the application scale down?** Yes. Changing input from 500 to 50 changes the server count from 7 to 1.
25. **Does it continuously autoscale?** No. Each form submission automatically recomputes allocation; there is no monitoring loop.
26. **What input validation is implemented?** Only whole numbers 0 through 1,000,000 are accepted, with checks in the browser and Python.
27. **Why validate on the server as well?** Browser validation can be bypassed by sending a request directly.
28. **What happens if the model is missing?** The page explains how to retrain, and returns HTTP 503 rather than pretending to have a prediction.
29. **What are GET and POST?** GET opens the initial dashboard; POST sends the user's workload for calculation.
30. **What does Jinja do?** It inserts Python-provided values into the HTML template and escapes submitted text by default.
31. **Why a virtual environment?** To isolate this project's packages from other Python projects.
32. **What is requirements.txt?** The list of pinned packages used to recreate the tested environment.
33. **Do you use a database?** No. The application does not need saved user inputs; only the trained model is stored.
34. **What tests did you write?** Prediction, allocation, CPU, capacity coverage, input rejection, valid/invalid forms, and missing-model recovery.
35. **What accuracy did you achieve?** I do not claim real-world accuracy. The generated data follows an exact line, so recovering it is not evidence of performance on actual traffic.
36. **What happens above 1000 requests?** The model extrapolates outside its training range. It still computes a result, but reliability is not established.
37. **Why is CPU low when predicted demand is high?** CPU uses current demand, while capacity is allocated for the larger predicted demand.
38. **What would production require?** Real time-series data, robust evaluation, monitoring, secure hosting, scaling delays, and infrastructure integration; none are implemented here.
39. **How can you improve the beginner simulation?** Add local historical data, time features, chronological evaluation, or simulated cooldowns without adding paid services.
40. **What is the main learning outcome?** Understanding the complete chain from data and model training to prediction-driven resource calculations and web presentation.

## A 60-second explanation

“My project is Dynamic Auto-Scaling Using Predictive Analytics. It runs locally with Python and Flask. I trained a linear regression model on synthetic request data. A user enters current requests per minute; the model estimates next-minute requests. Assuming each simulated server handles 100 requests per minute, I round the required server count upward and keep at least one server active. The dashboard shows current load, predicted load, server count, and simulated utilization. All resources are simulated, so there are no cloud costs. The goal is to demonstrate the workflow, not claim real-world forecasting accuracy.”
