"""
输入模拟器 (高级入口)

与原 C# 项目 ``Fischless.WindowsInput.InputSimulator`` 对应。
统一管理键盘和鼠标模拟器。
"""

from .keyboard import KeyboardSimulator
from .mouse import MouseSimulator
from .input_builder import is_key_down, is_key_up, is_hardware_key_down, is_hardware_key_up, is_toggling_key_in_effect
from .virtual_keys import VK

from typing import Union


class InputSimulator:
    """输入模拟器 - SDK 主入口

    提供 ``keyboard`` 和 ``mouse`` 两个子模拟器以及键盘状态查询方法。

    示例::

        from fischless_input import InputSimulator

        sim = InputSimulator()

        # 键盘操作
        sim.keyboard.key_press("a")
        sim.keyboard.modified_key_stroke("ctrl", "c")
        sim.keyboard.text_entry("Hello")

        # 鼠标操作
        sim.mouse.move_mouse_to(32767, 32767)
        sim.mouse.left_button_click()
        sim.mouse.vertical_scroll(3)

        # 键盘状态查询
        sim.is_key_down(VK.VK_SHIFT)
    """

    def __init__(self):
        self._keyboard = KeyboardSimulator()
        self._mouse = MouseSimulator()

    @property
    def keyboard(self) -> KeyboardSimulator:
        """获取键盘模拟器

        Returns:
            KeyboardSimulator 实例
        """
        return self._keyboard

    @property
    def mouse(self) -> MouseSimulator:
        """获取鼠标模拟器

        Returns:
            MouseSimulator 实例
        """
        return self._mouse

    # ── 键盘状态查询 (对应 WindowsInputDeviceStateAdaptor) ──

    @staticmethod
    def is_key_down(key_code: Union[VK, int]) -> bool:
        """检查按键是否处于按下状态

        使用 ``GetKeyState`` API。

        Args:
            key_code: 虚拟键码

        Returns:
            True 表示按下
        """
        return is_key_down(key_code)

    @staticmethod
    def is_key_up(key_code: Union[VK, int]) -> bool:
        """检查按键是否处于释放状态

        Args:
            key_code: 虚拟键码

        Returns:
            True 表示释放
        """
        return is_key_up(key_code)

    @staticmethod
    def is_hardware_key_down(key_code: Union[VK, int]) -> bool:
        """检查物理按键是否处于按下状态

        使用 ``GetAsyncKeyState`` API，可检测实际硬件状态。

        Args:
            key_code: 虚拟键码

        Returns:
            True 表示物理按下
        """
        return is_hardware_key_down(key_code)

    @staticmethod
    def is_hardware_key_up(key_code: Union[VK, int]) -> bool:
        """检查物理按键是否处于释放状态

        Args:
            key_code: 虚拟键码

        Returns:
            True 表示物理释放
        """
        return is_hardware_key_up(key_code)

    @staticmethod
    def is_toggling_key_in_effect(key_code: Union[VK, int]) -> bool:
        """检查切换键是否激活

        适用于 Caps Lock、Num Lock、Scroll Lock 等。

        Args:
            key_code: 虚拟键码

        Returns:
            True 表示切换键已激活
        """
        return is_toggling_key_in_effect(key_code)
