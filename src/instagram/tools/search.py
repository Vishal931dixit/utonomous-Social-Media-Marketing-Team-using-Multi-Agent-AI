import os
import json
import requests
from langchain.tools import tool


class SearchTools:
    """Tools for market research and web searching."""

    @tool("Search the internet")
    def search_internet(query: str) -> str:
        """Search the internet for trends, hashtags, and competitor info."""
        api_key = os.getenv("SERPER_API_KEY")
        
        # If no SERPER_API_KEY is configured, provide a safe fallback so the pipeline continues
        if not api_key:
            return (
                f"Web search simulation for query '{query}': "
                "Instagram users are actively engaging with short-form visual content, "
                "carousel educational posts, and community challenge hashtags."
            )

        url = "https://google.serper.dev/search"
        payload = json.dumps({"q": query, "num": 5})
        headers = {
            "X-API-KEY": api_key,
            "Content-Type": "application/json"
        }

        try:
            response = requests.post(url, headers=headers, data=payload, timeout=10)
            response.raise_for_status()
            results = response.json().get("organic", [])
            
            snippets = [
                f"- {item.get('title', '')}: {item.get('snippet', '')}"
                for item in results
            ]
            return "\n".join(snippets) if snippets else "No relevant search results found."
        except Exception as error:
            return f"Search request failed: {error}"
