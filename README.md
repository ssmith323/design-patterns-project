# Personal Finance Manager — Design Patterns Project

This project is a hands-on exercise in applying Object-Oriented Design Patterns to build a simplified personal finance manager.
You will implement and extend starter code to add functionality such as tracking transactions, adapting external data, observing balance changes, and ensuring proper architectural patterns.

## Getting Started

### Dependencies

Make sure you have python version >= 3.10.x installed on your computer. 


### Installation

1. Clone the repo:

```
bash
git clone https://github.com/udacity/cd14600-project-starter.git
cd cd14600-project-starter/starter
```

2. Run the Program: 
```
python main.py
```

## Testing

This project uses Python’s built-in unittest framework.

To run all tests:

```
python -m unittest discover
```

To run a single test file:
```
python -m unittest balance/test_balance_observer.py
```

### Break Down Tests

- test_balance.py → Verifies correct implementation of the Singleton Balance class.
- test_transaction.py → Confirms transactions update balances correctly.
- test_transaction_adapter.py → Ensures external income data is correctly adapted into Transaction objects.
- test_balance_observer.py → Validates that low-balance alerts are triggered at the correct threshold.

## Project Instructions

1. Implement Singleton Balance Class – Ensure only one balance object exists throughout the app.
2. Complete Transaction Class – Handle income and expense transactions.
3. Implement Adapter Pattern – Adapt external freelance income data into internal Transaction objects.
4. Implement Observer Pattern – Create a low balance observer that triggers an alert when funds drop too low.
5. Add Unit Tests – Write tests for all implemented functionality.
6. Choose and Implement a Fourth Pattern – Pick one additional design pattern (e.g., Strategy, Command, Decorator, etc.) and integrate it into your project.
7. Provide a Reflection – Add a short write-up in your repo (README or separate file) explaining your design choices.

## Built With

* [Python](https://www.python.org/) – Main programming language
* [unittest](https://docs.python.org/3/library/unittest.html) – Testing framework
* [PEP8](https://peps.python.org/pep-0008/) – Style guide for Python code

## License

[License](LICENSE.txt)

## Implementation Reflection

The project uses **Singleton** for the shared `Balance`, **Adapter** to convert
external income records into internal `Transaction` objects, and **Observer** so
balance changes can update output and alert subscribers independently. For the
additional pattern, it uses **Strategy**: `TransactionProcessor` chooses an
amount-calculation strategy for income or expense transactions. The default
strategies preserve normal balance behavior, while a caller can replace a
category strategy for use cases such as fees or discounts.

### Pattern trade-offs

- **Singleton:** It guarantees one shared balance and makes demo setup simple,
  but global mutable state can complicate tests and multiple independent
  accounts. The tests reset the shared balance, but a larger application could
  use dependency injection instead.
- **Adapter:** It isolates external transaction formats from the application's
  `Transaction` model. The trade-off is an extra conversion layer and mapping
  rules that need maintenance when external providers change.
- **Observer:** Subscribers are loosely coupled and can independently handle
  output or alerts. The trade-off is less direct control over notification
  order and lifecycle; the balance unregisters invalid subscribers and
  tests clean up registered observers.
- **Strategy:** It makes signed balance calculations replaceable and avoids
  category branches in balance updates. The trade-off is additional classes
  and indirection, which are only worthwhile if category behavior is likely
  to vary or expand.
