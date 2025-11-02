import requests
from typing import Dict, Any, List, Optional

BASE_URL = "https://www.gemrate.com/api/v1/pop_reports/sets/{slug}"

def fetch_set(slug: str, timeout: int = 20) -> Optional[Dict[str, Any]]:
    """Fetch a set JSON payload from GemRate. Returns None on network/structure errors."""
    url = BASE_URL.format(slug=slug)
    try:
        r = requests.get(url, timeout=timeout)
        r.raise_for_status()
        data = r.json()
        # Basic shape check
        if not isinstance(data, dict) or "cards" not in data:
            return None
        return data
    except Exception:
        return None
