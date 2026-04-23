import json
import logging
from langchain_core.tools import tool
from api_client import fetch_order_status, fetch_user_info, submit_refund_request

logger = logging.getLogger(__name__)

@tool
def get_order_status(order_id: str) -> str:
    """Retrieve the current status of a customer order.
    Use this when a customer asks about their order, shipment, or delivery."""
    order_id = order_id.strip()
    if not order_id:
        return json.dumps({"error": "order_id cannot be empty"})
    logger.info("[TOOL] get_order_status | order_id=%s", order_id)
    return json.dumps(fetch_order_status(order_id))

@tool
def get_user_info(user_id: str) -> str:
    """Fetch profile and account information for a customer.
    Use this when asked about account details, profile, or subscription."""
    user_id = user_id.strip()
    if not user_id:
        return json.dumps({"error": "user_id cannot be empty"})
    logger.info("[TOOL] get_user_info | user_id=%s", user_id)
    return json.dumps(fetch_user_info(user_id))

@tool
def create_refund_request(order_id: str, reason: str) -> str:
    """Submit a refund request for a customer order.
    Use this when a customer explicitly asks for a refund or return."""
    order_id = order_id.strip()
    reason   = reason.strip()
    if not order_id:
        return json.dumps({"error": "order_id cannot be empty"})
    if not reason:
        return json.dumps({"error": "reason cannot be empty"})
    logger.info("[TOOL] create_refund_request | order_id=%s", order_id)
    return json.dumps(submit_refund_request(order_id, reason))

ALL_TOOLS = [get_order_status, get_user_info, create_refund_request]
