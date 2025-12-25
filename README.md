# AccuKnox Django Trainee Assignment

This repository contains my submission for the Django Trainee assignment.
The assignment focuses on understanding Django signals through experimental proof
and implementing a custom iterable Python class.

---

## Tech Stack
- Python
- Django

---

## Part 1: Django Signals

### Q1: Are Django signals synchronous by default?

**Answer:** Yes, Django signals are synchronous by default.

**Proof:**
A `time.sleep()` call was added inside a `post_save` signal handler.
When saving a model instance, the caller execution pauses until the signal
finishes execution. This confirms synchronous behavior.

**Observation:**
The statement after `save()` executes only after the signal completes.

---

### Q2: Do Django signals run in the same thread as the caller?

**Answer:** Yes, Django signals run in the same thread as the caller.

**Proof:**
The thread ID (`threading.get_ident()`) was printed in both the caller
and the signal handler. Both values matched, proving that the signal
runs in the same thread.

---

### Q3: Do Django signals run in the same database transaction as the caller?

**Answer:** Yes, by default Django signals run in the same database transaction.

**Important Note on Autocommit:**
Django operates in autocommit mode by default. If an exception raised inside
a signal is caught outside, the transaction may still commit.

To conclusively prove transaction behavior, the save operation was wrapped
inside `transaction.atomic()`.

**Proof:**
An exception was raised inside a `post_save` signal while the model save
was executed within `transaction.atomic()`. The entire transaction was
rolled back, and the object was not persisted in the database.

This confirms that Django signals execute within the same database transaction
as the caller.

---

## Part 2: Custom Python Class – Rectangle

A `Rectangle` class was implemented with the following properties:

- Requires `length` and `width` during initialization
- Implements the iterator protocol
- Iteration yields:
  1. `{'length': value}`
  2. `{'width': value}`

### Example
```python
from rectangle.rectangle import Rectangle

rect = Rectangle(10, 5)

for item in rect:
    print(item)
Output:

{'length': 10}
{'width': 5}

---

## How to Run

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py shell
from core.models import TestModel
TestModel.objects.create(name="Test")

---

# ✅ Step 3: Push to GitHub (COMMANDS)

### 1️⃣ Create repo on :contentReference[oaicite:0]{index=0}  
Name it: accuknox-django-assignment
---

### 2️⃣ Open terminal inside project folder

```bash
git init
git add .
git commit -m "AccuKnox Django Signals and Python Assignment"
git branch -M main
git remote add origin https://github.com/Nydv01/accuknox-django-assignment.git
git push -u origin main

