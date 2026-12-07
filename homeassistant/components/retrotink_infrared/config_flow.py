"""Config flow for the RetroTINK Infrared integration."""

from typing import Any, override

import probatio

from homeassistant.components.infrared import InfraredConsumerConfigFlow
from homeassistant.core import callback

from .const import CONF_INFRARED_ENTITY_ID, DOMAIN


class ConfigFlow(InfraredConsumerConfigFlow, domain=DOMAIN):
    """Handle a config flow for RetroTINK Infrared."""

    INFRARED_EMITTER_KEY = CONF_INFRARED_ENTITY_ID

    @callback
    @override
    def _async_infrared_schema(self) -> probatio.Schema:
        return probatio.Schema({**self._async_infrared_entity_fields()})

    @override
    async def _async_infrared_entry_title(self, _: dict[str, Any]) -> str:
        return "RetroTINK"
