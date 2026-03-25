"""
FischlessSDK - Windows 键盘鼠标模拟 Python SDK

基于 Windows SendInput API 的键鼠模拟框架，
移植自 Fischless.WindowsInput (C#) 项目。

使用方法:
    from fischless_input import InputSimulator

    sim = InputSimulator()
    sim.keyboard.key_press("VK_A")
    sim.mouse.left_button_click()
"""

from fischless_input.simulator import InputSimulator
from fischless_input.keyboard import KeyboardSimulator
from fischless_input.mouse import MouseSimulator
from fischless_input.virtual_keys import VK
from fischless_input.mouse_button import MouseButton

__version__ = "1.0.0"
__author__ = "FischlessSDK"

__all__ = [
    "InputSimulator",
    "KeyboardSimulator",
    "MouseSimulator",
    "VK",
    "MouseButton",
]
