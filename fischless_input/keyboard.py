"""
键盘模拟器

与原 C# 项目 ``Fischless.WindowsInput.KeyboardSimulator`` 完全对应。
提供键盘按键模拟功能，支持链式调用。
"""

import time
from typing import List, Optional, Sequence, Union

from .virtual_keys import VK, parse_key
from .input_builder import InputBuilder, dispatch_input


class KeyboardSimulator:
    """键盘模拟器

    支持按键按下、释放、按压、组合键、文本输入等操作。
    所有方法返回 self 以支持链式调用。

    示例::

        from fischless_input import InputSimulator

        sim = InputSimulator()

        # 按下并释放 A 键
        sim.keyboard.key_press(VK.VK_A)

        # 使用字符串形式
        sim.keyboard.key_press("a")

        # 组合键 Ctrl+C
        sim.keyboard.modified_key_stroke("ctrl", "c")

        # 输入文本
        sim.keyboard.text_entry("Hello, World!")

        # 链式调用
        (sim.keyboard
            .key_press("a")
            .sleep(100)
            .key_press("b"))
    """

    def __init__(self):
        pass

    def _resolve_key(self, key: Union[VK, int, str]) -> VK:
        """将键名/键码解析为 VK"""
        if isinstance(key, str):
            return parse_key(key)
        return VK(key)

    def _resolve_keys(self, keys: Sequence[Union[VK, int, str]]) -> List[VK]:
        """将多个键名/键码解析为 VK 列表"""
        return [self._resolve_key(k) for k in keys]

    def key_down(self, key: Union[VK, int, str], is_extended_key: Optional[bool] = None) -> "KeyboardSimulator":
        """按下按键（不释放）

        Args:
            key: 虚拟键码（VK 枚举、整数或字符串）
            is_extended_key: 是否为扩展键；None 表示自动判断

        Returns:
            self（支持链式调用）

        示例::

            sim.keyboard.key_down("shift")
            sim.keyboard.key_down(VK.VK_A)
        """
        vk = self._resolve_key(key)
        inputs = InputBuilder().add_key_down(vk, is_extended_key).to_array()
        dispatch_input(inputs)
        return self

    def key_up(self, key: Union[VK, int, str], is_extended_key: Optional[bool] = None) -> "KeyboardSimulator":
        """释放按键

        Args:
            key: 虚拟键码
            is_extended_key: 是否为扩展键

        Returns:
            self

        示例::

            sim.keyboard.key_up("shift")
        """
        vk = self._resolve_key(key)
        inputs = InputBuilder().add_key_up(vk, is_extended_key).to_array()
        dispatch_input(inputs)
        return self

    def key_press(self, key: Union[VK, int, str], is_extended_key: Optional[bool] = None) -> "KeyboardSimulator":
        """按下并释放按键

        Args:
            key: 虚拟键码
            is_extended_key: 是否为扩展键

        Returns:
            self

        示例::

            sim.keyboard.key_press("enter")
            sim.keyboard.key_press(VK.VK_ESCAPE)
        """
        vk = self._resolve_key(key)
        inputs = InputBuilder().add_key_press(vk, is_extended_key).to_array()
        dispatch_input(inputs)
        return self

    def key_press_multiple(self, *keys: Union[VK, int, str],
                           is_extended_key: Optional[bool] = None) -> "KeyboardSimulator":
        """连续按下并释放多个按键

        Args:
            *keys: 多个虚拟键码
            is_extended_key: 是否为扩展键

        Returns:
            self

        示例::

            sim.keyboard.key_press_multiple("a", "b", "c")
        """
        builder = InputBuilder()
        for key in keys:
            vk = self._resolve_key(key)
            builder.add_key_press(vk, is_extended_key)
        dispatch_input(builder.to_array())
        return self

    def modified_key_stroke(
        self,
        modifier_keys: Union[VK, int, str, Sequence[Union[VK, int, str]]],
        keys: Union[VK, int, str, Sequence[Union[VK, int, str]]],
    ) -> "KeyboardSimulator":
        """执行带修饰键的组合键操作

        先按下所有修饰键，然后按下并释放目标键，最后释放所有修饰键。

        Args:
            modifier_keys: 修饰键（Ctrl、Shift、Alt 等），可以是单个键或列表
            keys: 目标键，可以是单个键或列表

        Returns:
            self

        示例::

            # Ctrl+C
            sim.keyboard.modified_key_stroke("ctrl", "c")

            # Ctrl+Shift+S
            sim.keyboard.modified_key_stroke(["ctrl", "shift"], "s")

            # Alt+F4
            sim.keyboard.modified_key_stroke("alt", "f4")
        """
        # 归一化为列表
        if isinstance(modifier_keys, (VK, int, str)):
            modifier_keys = [modifier_keys]
        if isinstance(keys, (VK, int, str)):
            keys = [keys]

        mod_vks = self._resolve_keys(modifier_keys)
        key_vks = self._resolve_keys(keys)

        builder = InputBuilder()

        # 按下修饰键
        for mk in mod_vks:
            builder.add_key_down(mk)

        # 按下+释放目标键
        for k in key_vks:
            builder.add_key_press(k)

        # 释放修饰键（逆序）
        for mk in reversed(mod_vks):
            builder.add_key_up(mk)

        dispatch_input(builder.to_array())
        return self

    def text_entry(self, text: str) -> "KeyboardSimulator":
        """通过 Unicode 方式输入文本

        不依赖键盘布局，可以输入任意 Unicode 字符，包括中文。

        Args:
            text: 要输入的文本

        Returns:
            self

        示例::

            sim.keyboard.text_entry("Hello, World!")
            sim.keyboard.text_entry("你好世界")
        """
        inputs = InputBuilder().add_characters(text).to_array()
        dispatch_input(inputs)
        return self

    def text_entry_char(self, character: str) -> "KeyboardSimulator":
        """输入单个 Unicode 字符

        Args:
            character: 单个字符

        Returns:
            self
        """
        if len(character) != 1:
            raise ValueError(f"需要单个字符，实际: '{character}'")
        inputs = InputBuilder().add_character(character).to_array()
        dispatch_input(inputs)
        return self

    def sleep(self, milliseconds: int) -> "KeyboardSimulator":
        """暂停指定毫秒数

        Args:
            milliseconds: 等待时间（毫秒）

        Returns:
            self

        示例::

            sim.keyboard.key_press("a").sleep(100).key_press("b")
        """
        time.sleep(milliseconds / 1000.0)
        return self
