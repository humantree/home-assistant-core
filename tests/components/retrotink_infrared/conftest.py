"""Common fixtures for the RetroTINK Infrared tests."""

from collections.abc import Generator
from unittest.mock import AsyncMock, patch

import pytest


@pytest.fixture
def mock_setup_entry() -> Generator[AsyncMock]:
    """Override async_setup_entry."""
    with patch(
        "homeassistant.components.retrotink_infrared.async_setup_entry",
        return_value=None,
    ) as mock_setup_entry:
        yield mock_setup_entry
