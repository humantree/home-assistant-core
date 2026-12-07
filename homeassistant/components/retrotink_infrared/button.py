"""Button platform for RetroTINK infrared integration."""

from dataclasses import dataclass
from typing import override

from homeassistant.components.button import ButtonEntity, ButtonEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .entity import RetrotinkIrEntity
from .retrotink import RetrotinkCode

PARALLEL_UPDATES = 1


@dataclass(frozen=True, kw_only=True)
class RetrotinkIrButtonEntityDescription(ButtonEntityDescription):
    """Describes RetroTINK infrared button entity."""

    command_code: RetrotinkCode


BUTTON_DESCRIPTIONS: tuple[RetrotinkIrButtonEntityDescription, ...] = (
    RetrotinkIrButtonEntityDescription(
        key="adc", translation_key="adc", command_code=RetrotinkCode.ADC
    ),
    RetrotinkIrButtonEntityDescription(
        key="auto_gain",
        translation_key="auto_gain",
        command_code=RetrotinkCode.AUTO_GAIN,
    ),
    RetrotinkIrButtonEntityDescription(
        key="auto_phase",
        translation_key="auto_phase",
        command_code=RetrotinkCode.AUTO_PHASE,
    ),
    RetrotinkIrButtonEntityDescription(
        key="aux_1", translation_key="aux_1", command_code=RetrotinkCode.AUX_1
    ),
    RetrotinkIrButtonEntityDescription(
        key="aux_2", translation_key="aux_2", command_code=RetrotinkCode.AUX_2
    ),
    RetrotinkIrButtonEntityDescription(
        key="aux_3", translation_key="aux_3", command_code=RetrotinkCode.AUX_3
    ),
    RetrotinkIrButtonEntityDescription(
        key="aux_4", translation_key="aux_4", command_code=RetrotinkCode.AUX_4
    ),
    RetrotinkIrButtonEntityDescription(
        key="aux_5", translation_key="aux_5", command_code=RetrotinkCode.AUX_5
    ),
    RetrotinkIrButtonEntityDescription(
        key="aux_6", translation_key="aux_6", command_code=RetrotinkCode.AUX_6
    ),
    RetrotinkIrButtonEntityDescription(
        key="aux_7", translation_key="aux_7", command_code=RetrotinkCode.AUX_7
    ),
    RetrotinkIrButtonEntityDescription(
        key="aux_8", translation_key="aux_8", command_code=RetrotinkCode.AUX_8
    ),
    RetrotinkIrButtonEntityDescription(
        key="back", translation_key="back", command_code=RetrotinkCode.BACK
    ),
    RetrotinkIrButtonEntityDescription(
        key="diag", translation_key="diag", command_code=RetrotinkCode.DIAG
    ),
    RetrotinkIrButtonEntityDescription(
        key="down", translation_key="down", command_code=RetrotinkCode.DOWN
    ),
    RetrotinkIrButtonEntityDescription(
        key="enter", translation_key="enter", command_code=RetrotinkCode.ENTER
    ),
    RetrotinkIrButtonEntityDescription(
        key="input", translation_key="input", command_code=RetrotinkCode.INPUT
    ),
    RetrotinkIrButtonEntityDescription(
        key="left", translation_key="left", command_code=RetrotinkCode.LEFT
    ),
    RetrotinkIrButtonEntityDescription(
        key="menu", translation_key="menu", command_code=RetrotinkCode.MENU
    ),
    RetrotinkIrButtonEntityDescription(
        key="out", translation_key="out", command_code=RetrotinkCode.OUT
    ),
    RetrotinkIrButtonEntityDescription(
        key="play_pause",
        translation_key="play_pause",
        command_code=RetrotinkCode.PLAY_PAUSE,
    ),
    RetrotinkIrButtonEntityDescription(
        key="power", translation_key="power", command_code=RetrotinkCode.POWER
    ),
    RetrotinkIrButtonEntityDescription(
        key="prof", translation_key="prof", command_code=RetrotinkCode.PROF
    ),
    RetrotinkIrButtonEntityDescription(
        key="prof_01", translation_key="prof_01", command_code=RetrotinkCode.PROF_01
    ),
    RetrotinkIrButtonEntityDescription(
        key="prof_02", translation_key="prof_02", command_code=RetrotinkCode.PROF_02
    ),
    RetrotinkIrButtonEntityDescription(
        key="prof_03", translation_key="prof_03", command_code=RetrotinkCode.PROF_03
    ),
    RetrotinkIrButtonEntityDescription(
        key="prof_04", translation_key="prof_04", command_code=RetrotinkCode.PROF_04
    ),
    RetrotinkIrButtonEntityDescription(
        key="prof_05", translation_key="prof_05", command_code=RetrotinkCode.PROF_05
    ),
    RetrotinkIrButtonEntityDescription(
        key="prof_06", translation_key="prof_06", command_code=RetrotinkCode.PROF_06
    ),
    RetrotinkIrButtonEntityDescription(
        key="prof_07", translation_key="prof_07", command_code=RetrotinkCode.PROF_07
    ),
    RetrotinkIrButtonEntityDescription(
        key="prof_08", translation_key="prof_08", command_code=RetrotinkCode.PROF_08
    ),
    RetrotinkIrButtonEntityDescription(
        key="prof_09", translation_key="prof_09", command_code=RetrotinkCode.PROF_09
    ),
    RetrotinkIrButtonEntityDescription(
        key="prof_10", translation_key="prof_10", command_code=RetrotinkCode.PROF_10
    ),
    RetrotinkIrButtonEntityDescription(
        key="prof_11", translation_key="prof_11", command_code=RetrotinkCode.PROF_11
    ),
    RetrotinkIrButtonEntityDescription(
        key="prof_12", translation_key="prof_12", command_code=RetrotinkCode.PROF_12
    ),
    RetrotinkIrButtonEntityDescription(
        key="res_01", translation_key="res_01", command_code=RetrotinkCode.RES_01
    ),
    RetrotinkIrButtonEntityDescription(
        key="res_02", translation_key="res_02", command_code=RetrotinkCode.RES_02
    ),
    RetrotinkIrButtonEntityDescription(
        key="res_03", translation_key="res_03", command_code=RetrotinkCode.RES_03
    ),
    RetrotinkIrButtonEntityDescription(
        key="res_04", translation_key="res_04", command_code=RetrotinkCode.RES_04
    ),
    RetrotinkIrButtonEntityDescription(
        key="res_1080p",
        translation_key="res_1080p",
        command_code=RetrotinkCode.RES_1080P,
    ),
    RetrotinkIrButtonEntityDescription(
        key="res_1440p",
        translation_key="res_1440p",
        command_code=RetrotinkCode.RES_1440P,
    ),
    RetrotinkIrButtonEntityDescription(
        key="res_480p", translation_key="res_480p", command_code=RetrotinkCode.RES_480P
    ),
    RetrotinkIrButtonEntityDescription(
        key="res_4k", translation_key="res_4k", command_code=RetrotinkCode.RES_4K
    ),
    RetrotinkIrButtonEntityDescription(
        key="right", translation_key="right", command_code=RetrotinkCode.RIGHT
    ),
    RetrotinkIrButtonEntityDescription(
        key="safe", translation_key="safe", command_code=RetrotinkCode.SAFE
    ),
    RetrotinkIrButtonEntityDescription(
        key="scl", translation_key="scl", command_code=RetrotinkCode.SCL
    ),
    RetrotinkIrButtonEntityDescription(
        key="sfx", translation_key="sfx", command_code=RetrotinkCode.SFX
    ),
    RetrotinkIrButtonEntityDescription(
        key="stat", translation_key="stat", command_code=RetrotinkCode.STAT
    ),
    RetrotinkIrButtonEntityDescription(
        key="sync_buf", translation_key="sync_buf", command_code=RetrotinkCode.SYNC_BUF
    ),
    RetrotinkIrButtonEntityDescription(
        key="sync_gen", translation_key="sync_gen", command_code=RetrotinkCode.SYNC_GEN
    ),
    RetrotinkIrButtonEntityDescription(
        key="up", translation_key="up", command_code=RetrotinkCode.UP
    ),
)


async def async_setup_entry(
    _: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up RetroTINK infrared buttons from a config entry."""
    async_add_entities(
        RetrotinkIrButton(entry, description) for description in BUTTON_DESCRIPTIONS
    )


class RetrotinkIrButton(RetrotinkIrEntity, ButtonEntity):
    """RetroTINK infrared button entity."""

    entity_description: RetrotinkIrButtonEntityDescription

    def __init__(
        self, entry: ConfigEntry, description: RetrotinkIrButtonEntityDescription
    ) -> None:
        """Initialize RetroTINK infrared button."""
        super().__init__(entry, unique_id_suffix=description.key)
        self.entity_description = description

    @override
    async def async_press(self) -> None:
        """Press the button."""
        await self._send_command(self.entity_description.command_code.to_command())
