"""Command codes for RetroTINK devices."""

from enum import IntEnum, unique

from infrared_protocols.commands import Command
from infrared_protocols.commands.nec import NECCommand

RETROTINK_ADDRESS = 0x49


@unique
class RetrotinkCode(IntEnum):
    """RetroTINK infrared command codes."""

    ADC = 0x23
    AUTO_GAIN = 0x2B
    AUTO_PHASE = 0x2D
    AUX_1 = 0x38
    AUX_2 = 0x39
    AUX_3 = 0x3A
    AUX_4 = 0x3B
    AUX_5 = 0x3C
    AUX_6 = 0x3D
    AUX_7 = 0x3E
    AUX_8 = 0x3F
    BACK = 0x42
    DIAG = 0x28
    DOWN = 0x10
    ENTER = 0x53
    INPUT = 0x11
    LEFT = 0x57
    MENU = 0x5C
    OUT = 0x20
    PLAY_PAUSE = 0x56
    POWER = 0x1A
    PROF = 0x24
    PROF_01 = 0x0B
    PROF_02 = 0x07
    PROF_03 = 0x03
    PROF_04 = 0x0A
    PROF_05 = 0x06
    PROF_06 = 0x02
    PROF_07 = 0x09
    PROF_08 = 0x05
    PROF_09 = 0x01
    PROF_10 = 0x25
    PROF_11 = 0x26
    PROF_12 = 0x27
    RES_01 = 0x34
    RES_02 = 0x35
    RES_03 = 0x36
    RES_04 = 0x37
    RES_1080P = 0x31
    RES_1440P = 0x32
    RES_480P = 0x33
    RES_4K = 0x30
    RIGHT = 0x4F
    SAFE = 0x2E
    SCL = 0x21
    SFX = 0x22
    STAT = 0x29
    SYNC_BUF = 0x2F
    SYNC_GEN = 0x2C
    UP = 0x18

    def to_command(self, repeat_count: int = 0) -> Command:
        """Build an NEC command for this RetroTINK code."""
        return NECCommand(
            address=RETROTINK_ADDRESS, command=self.value, repeat_count=repeat_count
        )
