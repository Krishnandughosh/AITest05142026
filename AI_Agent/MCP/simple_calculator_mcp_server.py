# calculator_mcp_server.py
# MCP Calculator Server — AI SDET Project

from fastmcp import FastMCP

# ── Step 1: Initialize server ──────────────────────
mcpAgent = FastMCP(
    name="CalculatorMCP",
    instructions="A calculator that can add, subtract, multiply and divide."
)

# ── Step 2: Register tools ─────────────────────────
@mcpAgent.tool(name="add", description="Add two numbers")
def add(a:float,b:float)->str:
    
    """
    Adds two numbers:
    Args:
        a (float): The first number.
        b (float): The second number.
    Returns:
        str: The result of the addition.
    """
    return f"The result of adding {a} and {b} is: {a + b}"

@mcpAgent.tool(name="subtract", description="Subtract two numbers")
def subtract(a:float,b:float)->str:
    
    """
    Subtracts two numbers:
    Args:
        a (float): The first number.
        b (float): The second number.
    Returns:
        str: The result of the subtraction.
    """
    return f"The result of subtracting {b} from {a} is: {a - b}"

@mcpAgent.tool(name="multiply", description="Multiply two numbers")
def multiply(a:float,b:float)->str:
    
    """
    Multiplies two numbers:
    Args:
        a (float): The first number.
        b (float): The second number.
    Returns:
        str: The result of the multiplication.
    """
    return f"The result of multiplying {a} and {b} is: {a * b}"

@mcpAgent.tool(name="divide", description="Divide two numbers")
def divide(a:float,b:float)->str:
    
    """
    Divides two numbers:
    Args:
        a (float): The first number.
        b (float): The second number.
    Returns:
        str: The result of the division.
    """
    if b == 0:
        return "Error: Division by zero is not allowed."
    return f"The result of dividing {a} by {b} is: {a / b}"


# ── Step 3: Start the server ───────────────────────
if __name__ == "__main__":
    mcpAgent.run(transport="stdio")