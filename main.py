from fastapi import FastAPI

from Deploy.calculator import app as calculator_app
from Deploy.feed_mcp import app as feed_app

# print(type(calculator_app))
# print(type(feed_app))


app = FastAPI(title="My MCP Learning Project")

app.mount("/calculator", calculator_app)
app.mount("/feed", feed_app)


@app.get("/")
def root():
    return {
        "project": "My MCP Learning Project",
        "services": {
            "calculator_api": "/calculator",
            "freecodecamp_feed_mcp": "/feed",
        },
    }
