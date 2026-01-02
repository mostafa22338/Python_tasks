from python_scripts.api_client import fetch_status


def test_fetch_status_default():
    data = fetch_status()
    assert "url" in data
    assert data["url"].startswith("https://")
