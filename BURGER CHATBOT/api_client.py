import logging
import requests
from config import config

logger = logging.getLogger(__name__)

def _get(path: str) -> dict:
    url = f"{config.BASE_API_URL}{path}"
    try:
        r = requests.get(url, timeout=config.API_TIMEOUT)
        r.raise_for_status()
        return r.json()
    except requests.exceptions.Timeout:
        return {"error": "Request timed out"}
    except requests.exceptions.HTTPError as e:
        return {"error": str(e)}
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}

def _post(path: str, payload: dict) -> dict:
    url = f"{config.BASE_API_URL}{path}"
    try:
        r = requests.post(url, json=payload, timeout=config.API_TIMEOUT)
        r.raise_for_status()
        return r.json()
    except requests.exceptions.Timeout:
        return {"error": "Request timed out"}
    except requests.exceptions.HTTPError as e:
        return {"error": str(e)}
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}

def fetch_order_status(order_id: str) -> dict:
    return _get(f"/orders/{order_id}")

def fetch_user_info(user_id: str) -> dict:
    return _get(f"/users/{user_id}")

def submit_refund_request(order_id: str, reason: str) -> dict:
    return _post("/refund", {"order_id": order_id, "reason": reason})
