# http
from fastapi import FastAPI
from fastapi_mcp import FastApiMCP
from fastapi.middleware.cors import CORSMiddleware

# 1. Let's first create an FastAPI app (means API)
app = FastAPI(
    title="Calculator API", description="A simple calculator API using FastMCP"
)

# Add CORS middleware to allow cross-origin requests (useful for testing with tools like Postman or from a frontend application)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root():
    return {
        "message": "Welcome to the Calculator API!",
        "service": "Calculator MCP Server",
        "status": "healthy",
        "version": "1.0.0",
        "docs": "/docs",
        "mcp_endpoint": "/mcp",
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/add")
def add(num1: float, num2: float):
    """
    Add two numbers.

    args: num1 (float): The first number.
          num2 (float): The second number.
    """
    result = num1 + num2
    return {"result": result}


@app.post("/multiply")
def multiply(num1: float, num2: float):
    """
    Multiply two numbers.

    args: num1 (float): The first number.
          num2 (float): The second number.
    """

    result = num1 * num2
    return {"result": result}


@app.post("/subtract")
def subtract(num1: float, num2: float):
    """
    Subtract two numbers.

    args: num1 (float): The first number.
          num2 (float): The second number.
    """
    result = num1 - num2
    return {"result": result}


@app.post("/divide")
def divide(num1: float, num2: float):
    """
    Divide two numbers.

    args: num1 (float): The first number.
          num2 (float): The second number.

    """
    if num2 == 0:
        return {"error": "Can't divide by zero"}

    result = num1 / num2
    return {"result": result}


# 2. Connect the FastAPI app to FastMCP (means MCP server)
mcp = FastApiMCP(app, name="Calculator MCP Server")

# Mount the FastAPI app to the MCP server
mcp.mount_http()


if __name__ == "__main__":
    import uvicorn

    # for route in app.routes:
    #     print(route.path, route.methods)

    uvicorn.run(app, host="0.0.0.0", port=8080)


# npx @modelcontextprotocol/inspector --url http://localhost:8080/mcp
