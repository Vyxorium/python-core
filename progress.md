# Python Core Learning Progress

**Project:** AI-powered Telegram bots for Indian businesses  
**Phase:** 1 — Python Core  
**Week:** 1  
**Status:** In Progress  
**Project folder:** `~/Documents/my-roadmap/python-core/`

---

## 1. Development Environment Setup

### What I completed

- Checked Python version.
- Created a virtual environment.
- Activated the virtual environment.
- Created and executed `main.py`.
- Installed the `httpx` package.

### Commands used

```bash
cd ~/Documents/my-roadmap/python-core

python3 --version

python3 -m venv venv

source venv/bin/activate

pip install httpx

pip show httpx
```

### Initial main.py

```python
def main() -> None:
    print("AI Telegram Bot Developer")
    print("Phase 1: Python Core Started")


if __name__ == "__main__":
    main()
```

**Learned:** A virtual environment isolates project dependencies from system Python.

---

## 2. Importing External Packages

Created `test_http.py`.

```python
import httpx


def main() -> None:
    print(f"HTTPX version: {httpx.__version__}")


if __name__ == "__main__":
    main()
```

Run:

```bash
python test_http.py
```

**Learned:**

- `import` loads an external package.
- `httpx.__version__` retrieves its version.
- Packages must be installed in the active environment.

Installed version: `0.29.0`.

---

## 3. Functions and Type Hints

### What I learned

Type hints describe the expected data types of function parameters and return values.

```python
def calculate_total(price: float, quantity: int) -> float:
    return price * quantity
```

| Syntax          | Meaning                       |
| --------------- | ----------------------------- |
| `price: float`  | Price should be a float       |
| `quantity: int` | Quantity should be an integer |
| `-> float`      | Function returns a float      |
| `-> None`       | Function returns no value     |

### Practice: Calculate total

```python
def calculate_total(price: float, quantity: int) -> float:
    return price * quantity


def main() -> None:
    total = calculate_total(25, 4)
    print(f"Total amount: ${total:.2f}")


if __name__ == "__main__":
    main()
```

Output:

```text
Total amount: $100.00
```

### Practice: Calculate discount

Implemented a discount calculator.

Example:

```text
Original price: $100
Discount: 10%
Final price: $90.00
```

**Learned:** Functions accept parameters, perform operations and return results.

---

## 4. Python Dictionaries

### What I learned

A dictionary stores data using key-value pairs.

```python
customer = {
    "name": "John",
    "phone": "(555) 123-4567",
    "business": "Brightway Market"
}
```

Access values:

```python
print(customer["name"])
print(customer["phone"])
```

Update an existing value:

```python
customer["business"] = "John's Retail Store"
```

Add a new key:

```python
customer["city"] = "Austin"
```

**Learned:** Dictionaries are useful for storing structured information about individual customers.

---

## 5. Python Lists

### What I learned

A list stores multiple values.

```python
customers: list[str] = [
    "john",
    "emily",
    "michael"
]
```

### Loop through a list

```python
for customer in customers:
    print(customer)
```

### Add an item

```python
customers.append("sarah")
```

### Remove an item

```python
customers.remove("emily")
```

### Add multiple items

```python
customers += ["david", "james"]
```

**Learned:**

- `list[str]` indicates a list of strings.
- `append()` adds an item.
- `remove()` removes an item.
- `for` iterates through the list.
- `+=` extends the list.

---

## 6. Conditional Statements and Searching

### What I learned

Using `if`, `else` and `in` to search for a customer.

```python
def main() -> None:
    customers: list[str] = ["john", "emily", "michael"]

    name = input("Enter customer name: ").lower()

    if name in customers:
        print("Customer found!")
    else:
        print("Customer not found!")


if __name__ == "__main__":
    main()
```

### Case-insensitive search

Problem: Python treats `john`, `John` and `JOHN` as different strings.

Solution:

```python
name = input("Enter customer name: ").lower()
```

**Learned:**

- `if/else` makes decisions.
- `in` checks whether an item exists.
- `.lower()` converts text to lowercase.

---

## 7. Combining Lists and Dictionaries

### What I learned

A list can contain multiple dictionaries.

Type hint:

```python
customers: list[dict[str, str]]
```

This means:

- `customers` is a list.
- Each item is a dictionary.
- Dictionary keys are strings.
- Dictionary values are strings.

### Customer data

```python
customers: list[dict[str, str]] = [
    {
        "name": "john",
        "phone": "(555) 123-4567",
        "business": "Brightway Market"
    },
    {
        "name": "emily",
        "phone": "(555) 234-5678",
        "business": "Northstar Electronics"
    }
]
```

### Add a new customer

```python
customers.append({
    "name": "michael",
    "phone": "(555) 345-6789",
    "business": "Evergreen Supplies"
})
```

### Add multiple customers

```python
customers += [
    {
        "name": "sarah",
        "phone": "(555) 456-7890",
        "business": "Sunrise Clothing"
    }
]
```

### Display customers

```python
for customer in customers:
    print(f"Name: {customer['name']}")
    print(f"Phone: {customer['phone']}")
    print(f"Business: {customer['business']}")
```

**Important distinction:**

- `customers` represents the entire list.
- `customer` represents one dictionary inside the loop.
- `customer["name"]` accesses an individual customer's name.

Incorrect:

```python
customers["name"]
```

Correct:

```python
customer["name"]
```

---

## 8. Updating Customer Data Using Functions

Practised passing a list of dictionaries into a function.

```python
def change_name(
    customers: list[dict[str, str]],
    name: str
) -> None:

    for customer in customers:
        if customer["name"] == name:
            customer["phone"] = "(555) 999-0000"
```

Function call:

```python
change_name(customers, "john")
```

### Mistakes corrected

Initially used:

```python
def changName(a: str, nam: str) -> str:
```

Problems:

1. `a` is a list of dictionaries, not a string.
2. The function does not return a string.
3. `-> None` is the correct return annotation.
4. Python convention uses `snake_case`.

Better function name:

```python
def change_name():
    pass
```

**Learned:** Functions can receive and modify mutable data structures such as lists and dictionaries.

---

## 9. Concepts Completed

| Concept                | Main syntax                  |
| ---------------------- | ---------------------------- |
| Virtual environment    | `python3 -m venv venv`       |
| Package installation   | `pip install httpx`          |
| Import                 | `import httpx`               |
| Functions              | `def main():`                |
| Type hints             | `price: float`               |
| Return types           | `-> None`, `-> float`        |
| Dictionaries           | `{"name": "john"}`           |
| Lists                  | `["john", "emily"]`          |
| Loops                  | `for customer in customers:` |
| Add items              | `.append()`                  |
| Remove items           | `.remove()`                  |
| Extend lists           | `+=`                         |
| Conditions             | `if/else`                    |
| Membership             | `in`                         |
| String conversion      | `.lower()`                   |
| Dictionary updates     | `customer["phone"] = "..."`  |
| Nested data structures | `list[dict[str, str]]`       |

---

## 10. Current Progress

**Phase:** 1 — Python Core  
**Week:** 1  
**Last completed:** Lists of dictionaries and functions.

### Next exercise

Create two separate functions:

**1. update_customer_phone()**

- Accept customer data.
- Find a customer by name.
- Update their phone number.

**2. search_customer()**

- Accept customer data.
- Search by customer name.
- Print the matching customer's details.
- Handle a customer who does not exist.

Requirements:

- Use type hints.
- Use a list of dictionaries.
- Do not build a menu yet.
- Write the functions independently.

---

## 11. Remaining Phase 1 Topics

These are not completed yet:

- More function practice.
- Error handling.
- Python asynchronous programming.
- HTTP requests using httpx.
- SQLite database.
- Git and version control.

Do not skip these topics.

---

## 12. Overall Goal

The purpose of learning Python is to independently build AI-powered Telegram bots for Indian businesses.

The customer management exercises are preparation for:

- Lead capture bots.
- AI customer support bots.
- Business automation bots.

**Learning approach:** One concept, one exercise and one deliverable at a time.

Build working code and understand it before moving forward.
