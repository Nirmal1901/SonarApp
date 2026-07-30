"""
Miscellaneous helper functions shared across the codebase.
"""


# BUG 9 (Sonar: S5644 - Mutable default arguments, common Python pitfall)
# The default list is created once and shared across all calls that don't
# pass their own `items`, causing state to leak between invocations.
def add_item(item, items=[]):
    items.append(item)
    return items


# BUG 10 (Sonar: S1523 - Dynamic code execution, CWE-95)
# eval() executes arbitrary strings as Python code; using it on
# user-supplied `expression` allows arbitrary code execution.
def calculate(expression):
    return eval(expression)


def format_currency(amount, currency="INR"):
    return f"{currency} {amount:,.2f}"
