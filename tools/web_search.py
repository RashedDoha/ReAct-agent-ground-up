from tavily import InvalidAPIKeyError, MissingAPIKeyError, TavilyClient

from logger import Logger


class WebSearchClient:
    """A client for performing web searches using the Tavily API."""

    def __init__(self, api_key: str):
        self.logger = Logger()
        try:
            self.client = TavilyClient(api_key=api_key)
        except MissingAPIKeyError as e:
            self.logger.log_error(
                f"API key is missing. Please provide a valid API key: {str(e)}"
            )
            raise ValueError(
                "API key is missing. Please provide a valid API key."
            ) from e

    def search(self, query: str) -> list:
        """Performs a web search and returns the results as a dictionary."""

        # return {"error": "Web search functionality is currently unavailable."}]
        try:
            response = self.client.search(query, max_results=2)
            results = []
            for result in response["results"]:
                results.append(
                    {
                        "title": result.get("title", "No title available"),
                        "url": result.get("url", "No URL available"),
                        "snippet": result.get(
                            "snippet", "No snippet available"
                        ),
                    }
                )
            return results
        except InvalidAPIKeyError as e:
            self.logger.log_error(f"Invalid API key provided: {str(e)}")
            return [
                {
                    "error": "An error occurred during web search: Invalid API key."
                }
            ]
