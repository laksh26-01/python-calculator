# Python calculator

A calculator that runs in the terminal. It adds, subtracts, multiplies and divides two numbers, and keeps going until you stop it.

## Run it

You need Python 3.

```
python calculator.py
```

## Example

```
Calculator
First number: 12
Operation (+, -, *, /): *
Second number: 4
Answer: 48.0
Another one? (y/n): n
Bye!
```

## How it works

- Each operation is its own function.
- `get_number` keeps asking until you type a real number, so a typo doesn't crash the program.
- Dividing by zero shows a message instead of an error.
