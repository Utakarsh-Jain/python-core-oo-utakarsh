# T11-P05 – Order Fulfillment with Rollback of Completed Steps

## Overview
Implements a Saga runner for order fulfillment. If any step fails, the runner compensates for previously completed steps in reverse order to restore the system as closely as possible.

## Features
- Executes order fulfillment steps sequentially.
- Associates every action with a compensation function.
- Records successful and failed actions.
- Rolls back completed steps in reverse order after a failure.
- Continues rollback even if an individual compensation fails.
- Records compensation success and failure in the execution log.

## Project Structure
```text
t11-p05-order-fulfillment-saga/
├── src/
│   └── saga/
│       ├── __init__.py
│       └── runner.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Run
```powershell
$env:PYTHONPATH = "src"
python main.py
```

## Sample Output
```text
reserve_stock:ok
charge_card:ok
create_shipment:FAILED
charge_card:rollback:ok
reserve_stock:rollback:ok
```

## Concepts Covered
- Saga Pattern
- Compensating transactions
- Sequential workflow execution
- Reverse-order rollback
- Exception handling
- Failure isolation during compensation
- Execution logging