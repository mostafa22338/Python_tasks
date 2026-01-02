from typing import Dict, Any


DEFAULT_URL = "https://httpbin.org/get"


def fetch_status(url: str = DEFAULT_URL, params: Dict[str, Any] | None = None) -> Dict[str, Any]:
    """Make a GET request and return parsed JSON on success.

    Raises requests.HTTPError on bad status. If `requests` is not installed,
    raises ImportError with an actionable message.
    """
    try:
        import requests
    except Exception as exc:  # pragma: no cover - environment-dependent
        raise ImportError("requests is required for fetch_status; install with `pip install requests`") from exc

    resp = requests.get(url, params=params, timeout=5)
    resp.raise_for_status()
    return resp.json()
