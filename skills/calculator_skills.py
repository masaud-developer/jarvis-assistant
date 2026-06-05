import ast
import operator
import re


ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
}


def clean_command(text):
    text = text.lower().strip()

    filler_words = [
        "please",
        "can you",
        "could you",
        "would you",
        "tell me",
        "answer",
        "the answer of",
        "the answer for",
        "calculate",
        "calculated",
        "calculation",
        "what is",
        "what's",
        "how much is",
        "how much",
    ]

    for word in filler_words:
        text = text.replace(word, "")

    return text.strip()


def words_to_symbols(text):
    text = clean_command(text)

    replacements = {
        "to the power of": "**",
        "raised to": "**",
        "power": "**",

        "multiplied by": "*",
        "multiply by": "*",
        "times": "*",
        "into": "*",
        "x": "*",

        "divided by": "/",
        "divide by": "/",
        "over": "/",

        "plus": "+",
        "add": "+",

        "minus": "-",
        "subtract": "-",

        "mod": "%",
        "remainder": "%",
    }

    for word, symbol in replacements.items():
        text = text.replace(word, symbol)

    # Keep only numbers, operators, dots, spaces, and brackets
    text = re.sub(r"[^0-9+\-*/().% ]", "", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text


def safe_eval(node):
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Only numbers are allowed.")

    if isinstance(node, ast.BinOp):
        left = safe_eval(node.left)
        right = safe_eval(node.right)
        operator_type = type(node.op)

        if operator_type in ALLOWED_OPERATORS:
            return ALLOWED_OPERATORS[operator_type](left, right)

        raise ValueError("Operator is not allowed.")

    if isinstance(node, ast.UnaryOp):
        operand = safe_eval(node.operand)
        operator_type = type(node.op)

        if operator_type in ALLOWED_OPERATORS:
            return ALLOWED_OPERATORS[operator_type](operand)

        raise ValueError("Operator is not allowed.")

    raise ValueError("Invalid calculation.")


def calculate_expression(command):
    expression = words_to_symbols(command)

    if not expression:
        return None

    try:
        tree = ast.parse(expression, mode="eval")
        result = safe_eval(tree.body)

        if isinstance(result, float) and result.is_integer():
            result = int(result)

        return result

    except Exception:
        return None