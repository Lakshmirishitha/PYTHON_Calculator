"""Simple CLI Calculator
- Functions for each operation
- Menu-driven with loop
- Supports operation history and an 'expression' mode (safe eval using ast)
- Use: python calculator.py
"""
import ast
import operator as op

HISTORY_LIMIT = 50

def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y):
    if y == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return x / y

# supported operators for safe eval
_operators = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Pow: op.pow,
    ast.USub: op.neg,
    ast.Mod: op.mod,
}

def safe_eval(expr: str):
    """Safely evaluate a math expression using ast (no names, no function calls)."""
    def _eval(node):
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Num):  # < Py3.8
            return node.n
        if hasattr(ast, 'Constant') and isinstance(node, ast.Constant):  # Py3.8+
            if isinstance(node.value, (int, float)):
                return node.value
            raise ValueError('Only numeric constants allowed.')
        if isinstance(node, ast.BinOp):
            l = _eval(node.left)
            r = _eval(node.right)
            op_type = type(node.op)
            if op_type in _operators:
                return _operators[op_type](l, r)
            raise ValueError(f'Unsupported binary operator: {op_type}')
        if isinstance(node, ast.UnaryOp):
            operand = _eval(node.operand)
            op_type = type(node.op)
            if op_type in _operators:
                return _operators[op_type](operand)
            raise ValueError(f'Unsupported unary operator: {op_type}')
        raise ValueError(f'Unsupported expression: {type(node)}')

    parsed = ast.parse(expr, mode='eval')
    return _eval(parsed)

def get_number(prompt):
    while True:
        s = input(prompt).strip()
        if s.lower() == 'exit':
            return None
        try:
            if '.' in s:
                return float(s)
            else:
                return int(s)
        except ValueError:
            print("Invalid number, try again or type 'exit' to cancel.")

def choose_operation():
    print("\nChoose operation:")
    print("  1) Add (+)")
    print("  2) Subtract (-)")
    print("  3) Multiply (*)")
    print("  4) Divide (/)")
    print("  5) Expression mode (like: 2+3*4)")
    print("  6) Show history")
    print("  7) Exit")
    while True:
        choice = input("Enter choice (1-7): ").strip()
        if choice in {str(i) for i in range(1,8)}:
            return choice
        print("Invalid choice. Please enter a number from 1 to 7.")

def format_result(x):
    if isinstance(x, float) and x.is_integer():
        return str(int(x))
    return str(x)

def main():
    history = []
    print("Simple CLI Calculator (with history and expression mode)")
    print("Type 'exit' where prompted for a number to cancel the current calculation.")

    while True:
        op = choose_operation()
        if op == '7':
            print("Goodbye!")
            break
        if op == '6':
            if not history:
                print("No history yet.")
            else:
                for i, item in enumerate(history[-HISTORY_LIMIT:], start=1):
                    print(f"{i}: {item}")
            continue
        if op == '5':
            expr = input('Enter expression (or type exit): ').strip()
            if expr.lower() == 'exit':
                continue
            try:
                res = safe_eval(expr)
                print(f"{expr} = {format_result(res)}")
                history.append(f"{expr} = {format_result(res)}")
            except Exception as e:
                print('Error evaluating expression:', e)
            continue

        a = get_number("Enter first number: ")
        if a is None:
            print("Cancelled. Returning to main menu.")
            continue
        b = get_number("Enter second number: ")
        if b is None:
            print("Cancelled. Returning to main menu.")
            continue

        try:
            if op == '1':
                res = add(a, b); sym = '+'
            elif op == '2':
                res = subtract(a, b); sym = '-'
            elif op == '3':
                res = multiply(a, b); sym = '*'
            elif op == '4':
                res = divide(a, b); sym = '/'
            else:
                print("Unknown operation. This should not happen.")
                continue

            expr = f"{format_result(a)} {sym} {format_result(b)} = {format_result(res)}"
            print('\nResult:', expr, '\n')
            history.append(expr)
            if len(history) > HISTORY_LIMIT:
                history.pop(0)

        except ZeroDivisionError as e:
            print("Error:", e)
        except Exception as e:
            print("An unexpected error occurred:", e)

if __name__ == '__main__':
    main()
