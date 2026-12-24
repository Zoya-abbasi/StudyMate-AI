
from mcp.server.fastmcp import FastMCP
import ast
import operator
import urllib.request
import urllib.parse
import json
import math

mcp = FastMCP("StudyMate MCP Server")


# 1. Safe Calculator
@mcp.tool()
def calculator(expression: str) -> str:
    """Safely calculate basic mathematical expressions."""

    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod
    }

    unary_operators = {
        ast.UAdd: operator.pos,
        ast.USub: operator.neg
    }

    def calculate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        elif isinstance(node, ast.BinOp) and type(node.op) in operators:
            left = calculate(node.left)
            right = calculate(node.right)

            if isinstance(node.op, ast.Pow) and abs(right) > 10:
                raise ValueError("Exponent is too large.")

            result = operators[type(node.op)](left, right)

            if not math.isfinite(result):
                raise ValueError("Result is too large or invalid.")

            return result

        elif isinstance(node, ast.UnaryOp) and type(node.op) in unary_operators:
            return unary_operators[type(node.op)](calculate(node.operand))

        else:
            raise ValueError("Unsupported mathematical expression.")

    try:
        if len(expression) > 100:
            return "Error: Expression is too long."

        tree = ast.parse(expression, mode="eval")
        result = calculate(tree.body)
        return f"Result: {result}"

    except Exception as e:
        return f"Calculation error: {str(e)}"


# 2. Wikipedia Search
@mcp.tool()
def wikipedia_search(query: str) -> str:
    """Search Wikipedia for educational background information."""

    try:
        encoded_query = urllib.parse.quote(query.replace(" ", "_"))
        url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{encoded_query}"

        request = urllib.request.Request(
            url,
            headers={"User-Agent": "StudyMateAI/1.0"}
        )

        with urllib.request.urlopen(request, timeout=15) as response:
            data = json.loads(response.read().decode("utf-8"))

        title = data.get("title", "Unknown")
        extract = data.get("extract", "No summary available.")

        return f"Wikipedia: {title}\n\n{extract}"

    except Exception:
        return f"Sorry, I could not find reliable Wikipedia information for '{query}'."


# 3. Study Planner
@mcp.tool()
def study_planner(
    subject: str,
    topic: str,
    days: int,
    daily_minutes: int
) -> str:
    """Create a study schedule based on subject, topic, days and daily study time."""

    if not 1 <= days <= 30:
        return "Error: Days must be between 1 and 30."

    if not 10 <= daily_minutes <= 600:
        return "Error: Daily study time must be between 10 and 600 minutes."

    plan = [
        f"Study Plan: {subject}",
        f"Topic: {topic}",
        f"Duration: {days} days",
        f"Daily Study Time: {daily_minutes} minutes",
        ""
    ]

    activities = [
        "Learn the concepts and understand the basics.",
        "Study important details and examples.",
        "Practice questions and solve exercises.",
        "Review difficult concepts and correct mistakes.",
        "Test your understanding with a self-assessment."
    ]

    for day in range(1, days + 1):
        activity = activities[(day - 1) % len(activities)]
        plan.append(f"Day {day}: {activity} ({daily_minutes} minutes)")

    return "\n".join(plan)


if __name__ == "__main__":
    mcp.run(transport="stdio")
