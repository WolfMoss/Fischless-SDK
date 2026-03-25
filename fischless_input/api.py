"""
便捷高级 API

与原 C# 项目 ``GameAutoFramework.Core.Script.Api.ScriptApis`` 中的
MouseApi / KeyboardApi 对应。

提供函数式调用风格，无需实例化 InputSimulator。
"""

import time
import ctypes
from typing import Union, Optional

from .simulator import InputSimulator
from .virtual_keys import VK, parse_key

# 全局单例
_sim = InputSimulator()


# ============================================================
# 屏幕信息工具
# ============================================================

def get_screen_size() -> tuple:
    """获取主屏幕分辨率

    Returns:
        (width, height) 元组

    示例::

        w, h = get_screen_size()
        print(f"屏幕分辨率: {w}x{h}")
    """
    user32 = ctypes.windll.user32
    user32.SetProcessDPIAware()
    return user32.GetSystemMetrics(0), user32.GetSystemMetrics(1)


def screen_to_absolute(x: int, y: int) -> tuple:
    """将屏幕像素坐标转换为 SendInput 绝对坐标 (0~65535)

    Args:
        x: 屏幕 X 像素坐标
        y: 屏幕 Y 像素坐标

    Returns:
        (abs_x, abs_y) 归一化坐标元组

    示例::

        ax, ay = screen_to_absolute(960, 540)
        sim.mouse.move_mouse_to(ax, ay)
    """
    w, h = get_screen_size()
    return int(x * 65535 / w), int(y * 65535 / h)


# ============================================================
# 鼠标便捷函数 (对应 C# MouseApi)
# ============================================================

def move_to(x: int, y: int):
    """移动鼠标到屏幕像素坐标

    自动将像素坐标转换为归一化坐标。

    Args:
        x: 屏幕 X 像素坐标
        y: 屏幕 Y 像素坐标

    示例::

        from fischless_input.api import move_to, click
        move_to(960, 540)
        click()
    """
    ax, ay = screen_to_absolute(x, y)
    _sim.mouse.move_mouse_to(ax, ay)


def move_by(dx: int, dy: int):
    """相对移动鼠标

    Args:
        dx: X 轴位移（像素）
        dy: Y 轴位移（像素）
    """
    _sim.mouse.move_mouse_by(dx, dy)


def click():
    """鼠标左键单击"""
    _sim.mouse.left_button_click()


def left_down():
    """鼠标左键按下"""
    _sim.mouse.left_button_down()


def left_up():
    """鼠标左键释放"""
    _sim.mouse.left_button_up()


def right_click():
    """鼠标右键单击"""
    _sim.mouse.right_button_click()


def right_down():
    """鼠标右键按下"""
    _sim.mouse.right_button_down()


def right_up():
    """鼠标右键释放"""
    _sim.mouse.right_button_up()


def middle_click():
    """鼠标中键单击"""
    _sim.mouse.middle_button_click()


def scroll(amount: int):
    """鼠标滚轮滚动

    Args:
        amount: 滚动量 (正值向上, 负值向下)
    """
    _sim.mouse.vertical_scroll(amount)


def double_click():
    """鼠标左键双击"""
    _sim.mouse.left_button_double_click()


# ============================================================
# 键盘便捷函数 (对应 C# KeyboardApi)
# ============================================================

def press(key: Union[str, VK, int]):
    """按下并释放按键

    Args:
        key: 键名字符串或 VK 枚举

    示例::

        from fischless_input.api import press
        press("enter")
        press("a")
        press("f1")
    """
    _sim.keyboard.key_press(key)


def key_down(key: Union[str, VK, int]):
    """按下按键（不释放）

    Args:
        key: 键名字符串或 VK 枚举
    """
    _sim.keyboard.key_down(key)


def key_up(key: Union[str, VK, int]):
    """释放按键

    Args:
        key: 键名字符串或 VK 枚举
    """
    _sim.keyboard.key_up(key)


def type_text(text: str):
    """输入文本（支持中文等 Unicode 字符）

    Args:
        text: 要输入的文本

    示例::

        from fischless_input.api import type_text
        type_text("Hello 你好")
    """
    _sim.keyboard.text_entry(text)


def hotkey(*keys: Union[str, VK, int]):
    """执行组合键

    最后一个参数为目标键，前面的参数为修饰键。

    Args:
        *keys: 按键列表，至少 2 个

    示例::

        from fischless_input.api import hotkey
        hotkey("ctrl", "c")      # 复制
        hotkey("ctrl", "v")      # 粘贴
        hotkey("alt", "f4")      # 关闭窗口
        hotkey("ctrl", "shift", "s")  # Ctrl+Shift+S
    """
    if len(keys) < 2:
        raise ValueError("hotkey 至少需要 2 个键（修饰键 + 目标键）")
    modifier_keys = list(keys[:-1])
    target_key = keys[-1]
    _sim.keyboard.modified_key_stroke(modifier_keys, target_key)


def sleep(ms: int):
    """等待指定毫秒

    Args:
        ms: 等待时间（毫秒）
    """
    time.sleep(ms / 1000.0)
