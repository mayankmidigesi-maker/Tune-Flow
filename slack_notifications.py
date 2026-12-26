"""Slack notifications for Tune-Flow team events.

Configure SLACK_WEBHOOK_URL in the deployment environment. Never commit the
webhook URL or expose it to browser JavaScript.
"""
import logging
import os

import requests

logger = logging.getLogger(__name__)


def send_slack_notification(message: str) -> bool:
    """Send a plain-text notification to the configured Slack channel.

    Returns False when Slack is not configured or the request fails. Slack
    outages must not break the Tune-Flow application.
    """
    webhook_url = os.environ.get("SLACK_WEBHOOK_URL", "").strip()
    if not webhook_url:
        logger.info("Slack notifications disabled: SLACK_WEBHOOK_URL is unset.")
        return False

    try:
        response = requests.post(
            webhook_url,
            json={"text": message},
            timeout=5,
        )
        response.raise_for_status()
        return True
    except requests.RequestException:
        logger.exception("Unable to deliver Tune-Flow Slack notification.")
        return False
