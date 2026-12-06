# Delivery verification

Verified on 6 December 2026 in a Linux test environment with Python 3.13.18.

## Automated checks

`python -m unittest -v`: all **8 tests passed**.

- Synthetic predictions match the documented examples.
- Allocation rounds upward and retains a minimum of one server.
- Current utilization examples are correct.
- Invalid numeric inputs are rejected.
- Capacity covers predictions for every integer input 0–1000.
- Valid and invalid Flask form submissions return the expected responses.
- A missing model returns a recovery message and HTTP 503.

## Real-browser checks

Chromium at desktop 1366 × 1000 and mobile 390 × 844:
- Initial state displays 0 current, 20 predicted, and 1 server.
- Input 200 returns 260 predicted, 3 servers, and 66.7% CPU.
- Input 500 returns 620 predicted, 7 servers, and 71.4% CPU.
- Changing 500 to 50 reduces allocation from 7 to 1.
- Maximum input 1,000,000 returns 1,200,020 predicted and 12,001 servers.
- Only 12 server icons are rendered, with +11,989 additional servers.
- An invalid negative submission displays an error; a subsequent valid submission works.
- No horizontal page overflow or uncaught JavaScript errors observed.
- Screenshots were inspected; mobile metric text was reduced to keep long values readable.

## Windows compatibility check

All pinned dependencies have downloadable Windows x64 Python 3.12 wheels, checked with pip's platform-specific download validation. The project uses cross-platform paths and contains no Linux-specific application code. **It was not executed on a Windows computer.** Retrain the model after installing on your machine, then run the tests and dashboard steps in README.md.

## Important scope

This is a synthetic learning simulation. Testing does not establish accuracy on real traffic. No physical servers are started, CPU is not measured, and the Flask development server is for local use only.
