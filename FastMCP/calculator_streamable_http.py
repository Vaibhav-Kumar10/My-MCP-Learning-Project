from mcp.server.fastmcp import FastMCP

mcp = FastMCP(name="Calculator")


@mcp.tool(
    name="add",
    description="Add two numbers.",
)
def add_numbers(num1: float, num2: float) -> float:
    return num1 + num2


@mcp.tool()
def multiply(num1: float, num2: float) -> float:
    """
    Multiply two numbers.

    args: num1 (float): The first number.
          num2 (float): The second number.

    returns: float: The product of num1 and num2.
    """
    return num1 * num2


@mcp.tool()
def subtract(num1: float, num2: float) -> float:
    """
    Subtract two numbers.

    args: num1 (float): The first number.
          num2 (float): The second number.

    returns: float: The difference of num1 and num2.
    """
    return num1 - num2


@mcp.tool()
def divide(num1: float, num2: float) -> float:
    """
    Divide two numbers.

    args: num1 (float): The first number.
          num2 (float): The second number.

    returns: float: The quotient of num1 and num2.
    """
    if num2 == 0:
        raise ValueError("Can't divide by zero")

    return num1 / num2


# The transport="stdio" arguement tells the mcp server to:
# Use the standard input/output (stdin and stdout) to receive and respond to tool function calls

if __name__ == "__main__":
    mcp.run(transport="streamable-http")  # http transport
