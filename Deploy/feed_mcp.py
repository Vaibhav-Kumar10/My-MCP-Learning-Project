from fastmcp import FastMCP
from fastapi import FastAPI
import feedparser

mcp = FastMCP(
    name="FreeCodeCamp Feed Parser",
)


@mcp.tool()
def fcc_news_search(query: str, max_results: int = 5):
    """
    Searches FreeCodeCamp news feed via RSS by title/description.

    Args:
        query (str): The search query for the news feed.
        max_results (int): The maximum number of results to return.
    """

    # FreeCodeCamp news RSS feed URL
    rss_url = "https://www.freecodecamp.org/news/rss/"

    # Parse the RSS feed
    feed = feedparser.parse(rss_url)

    # Filter entries based on the query
    results = []

    query_lower = query.lower()

    for entry in feed.entries:
        title = entry.get("title", "")
        description = entry.get("description", "")

        if query_lower in title.lower() or query_lower in description.lower():
            results.append(
                {
                    "title": title,
                    "link": entry.get("link", ""),
                    "published": entry.get("published", ""),
                    "description": description,
                }
            )

        if len(results) >= max_results:
            break  # Stop searching if we have enough results

    return results or {"message": "No results found."}

    # # Format the results for output
    # output = "\n\n".join(
    #     f"Title: {entry.title}\nLink: {entry.link}\nPublished: {entry.published}\nDescription: {entry.description}"
    #     for entry in limited_results
    # )
    # return output if output else "No results found."


@mcp.tool()
def fcc_youtube_search(query: str, max_results: int = 5):
    """
    Searches FreeCodeCamp YouTube channel for videos via rss by title/description.

    Args:
        query (str): The search query for the YouTube channel.
        max_results (int): The maximum number of results to return.
    """

    # FreeCodeCamp YouTube channel RSS feed URL => using channel_id to get all videos from the channel
    rss_url = (
        "https://www.youtube.com/feeds/videos.xml?channel_id=UC8butISFwT-Wl7EV0hUK0BQ"
    )

    # Parse the RSS feed
    feed = feedparser.parse(rss_url)

    # Filter entries based on the query
    results = []

    query_lower = query.lower()

    for entry in feed.entries:
        title = entry.get("title", "")
        description = entry.get("description", "")

        if query_lower in title.lower() or query_lower in description.lower():
            results.append(
                {
                    "title": title,
                    "link": entry.get("link", ""),
                    "published": entry.get("published", ""),
                    "description": description,
                }
            )

        if len(results) >= max_results:
            break  # Stop searching if we have enough results

    return results or {"message": "No videos found."}


@mcp.tool()
def fcc_secret_message():
    """
    Returns a secret message from the FreeCodeCamp Feed Parser MCP.
    """
    return "Keep learning! Never give up! You can achieve anything with dedication and hard work!"


#
mcp_app = mcp.http_app()

app = FastAPI(
    title="FreeCodeCamp Feed Parser MCP",
    description="Search FreeCodeCamp articles and videos",
)


@app.get("/")
def read_root():
    return {
        "status": "healthy",
        "service": "FreeCodeCamp Feed Parser MCP",
        "mcp_endpoint": "/mcp",
    }


@app.get("/health")
def health_check():
    return {"status": "ok"}


app.mount("/mcp", mcp_app)
