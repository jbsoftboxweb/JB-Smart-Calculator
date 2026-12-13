
import ast
import operator

OPERATIONS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _evaluate(node):

    if isinstance(node, ast.Constant):
        if type(node.value) not in (int, float):
            raise ValueError("Invalid number")
        return node.value

    if isinstance(node, ast.BinOp):
        op = OPERATIONS.get(type(node.op))

        if op is None:
            raise ValueError("Invalid operation")

        left = _evaluate(node.left)
        right = _evaluate(node.right)

        if isinstance(node.op, ast.Pow):
            if abs(right) > 100 or abs(left) > 1e10:
                raise ValueError("Power too large")

        result = op(left, right)

        if isinstance(result, complex):
            raise ValueError("Complex results not supported")

        if abs(result) > 1e100:
            raise ValueError("Result too large")

        return result

    if isinstance(node, ast.UnaryOp):
        op = OPERATIONS.get(type(node.op))

        if op is None:
            raise ValueError("Invalid operation")

        return op(_evaluate(node.operand))

    raise ValueError("Invalid expression")


def calculate(expression):

    if not expression or len(expression) > 200:
        raise ValueError("Enter a valid calculation")

    try:
        tree = ast.parse(expression, mode="eval")
        return _evaluate(tree.body)

    except ZeroDivisionError:
        raise ValueError("Cannot divide by zero")

    except (SyntaxError, OverflowError):
        raise ValueError("Invalid calculation")


def format_result(result):

    if isinstance(result, float) and result.is_integer():
        return str(int(result))

    return f"{result:.12g}"
