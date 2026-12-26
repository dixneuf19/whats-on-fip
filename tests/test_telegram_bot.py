import logging

import httpx

from whats_on_fip.telegram import bot  # noqa: F401  (configures logging on import)


def test_request_urls_are_not_logged(caplog):
    caplog.set_level(logging.INFO)
    transport = httpx.MockTransport(lambda request: httpx.Response(200))

    with httpx.Client(transport=transport) as client:
        client.get("https://api.telegram.org/bot-placeholder/getUpdates")

    assert "api.telegram.org" not in caplog.text
