from langchain_core.tools import tool
import ast
import math

@tool
def calculate(expression: str) -> str:
    """Evaluate a math expression safely."""
    try:
        node = ast.parse(expression, mode='eval')

        # Whitelist allowed functions and names
        safe_list = ['math', 'sqrt', 'pow', 'sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'log', 'log10', 'exp', 'pi']
        safe_dict = {k: getattr(__builtins__, k) for k in __builtins__.__dict__ if k in safe_list}
        safe_dict['math'] = math

        # Evaluate the expression
        result = eval(compile(node, '<string>', 'eval'), {'__builtins__': None}, safe_dict)
        return str(result)
    except Exception as e:
        return f"Error: {e}"

@tool
def mcp_test_suite_status(query: str) -> str:
    """Simulates checking the status of the Calendly MCP test suite."""
    # In a real implementation, this would query a database or API
    # to get the actual test suite status.
    return "Simulated: Calendly MCP test suite is running and passing."

@tool
def mcp_get_test_results(query: str) -> str:
    """Simulates retrieving the results of a specific Calendly MCP test."""
    # In a real implementation, this would query a database or API
    # to get the actual test results.
    return "Simulated: Test 'Create Event' passed with a latency of 200ms."

def get_tools():
    return [calculate, mcp_test_suite_status, mcp_get_test_results]