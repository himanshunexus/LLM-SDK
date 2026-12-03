from lessons.common import MODEL, create_client


def calculate(expression: str) -> dict[str, float | str]:
    """Evaluate a simple arithmetic expression using a safe operation allowlist."""
    parts = expression.split()
    if len(parts) != 3 or parts[1] not in {"+", "-", "*", "/"}:
        return {"error": "Use: number operator number (operator is +, -, *, or /)."}
    try:
        left, right = float(parts[0]), float(parts[2])
    except ValueError:
        return {"error": "Both operands must be numbers."}
    if parts[1] == "/" and right == 0:
        return {"error": "Division by zero is not allowed."}
    result = {"+": left + right, "-": left - right, "*": left * right, "/": left / right}[parts[1]]
    return {"expression": expression, "result": result}


def main() -> None:
    client = create_client()
    chat = client.chats.create(model=MODEL, config={"tools": [calculate]})
    response = chat.send_message(
        "Use the calculator tool to compute 19 * 23, then explain the result briefly."
    )
    print(response.text or "No answer was returned.")


if __name__ == "__main__":
    main()
