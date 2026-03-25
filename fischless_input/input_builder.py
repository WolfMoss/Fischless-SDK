"""
Windows INPUT 结构体定义和输入构建器

底层使用 ctypes 直接调用 Windows SendInput API，
与原 C# 项目 InputBuilder / WindowsInputMessageDispatcher 对应。
"""

import ctypes
import ctypes.wintypes as wintypes
from typing import List, Optional, Union, Sequence

from .virtual_keys import VK, EXTENDED_KEYS
from .mouse_button import MouseButton


# ============================================================
# Win32 常量定义
# ============================================================

# INPUT.type
INPUT_MOUSE = 0
INPUT_KEYBOARD = 1
INPUT_HARDWARE = 2

# KEYBDINPUT.dwFlags
KEYEVENTF_EXTENDEDKEY = 0x0001
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_UNICODE = 0x0004
KEYEVENTF_SCANCODE = 0x0008

# MOUSEINPUT.dwFlags
MOUSEEVENTF_MOVE = 0x0001
MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004
MOUSEEVENTF_RIGHTDOWN = 0x0008
MOUSEEVENTF_RIGHTUP = 0x0010
MOUSEEVENTF_MIDDLEDOWN = 0x0020
MOUSEEVENTF_MIDDLEUP = 0x0040
MOUSEEVENTF_XDOWN = 0x0080
MOUSEEVENTF_XUP = 0x0100
MOUSEEVENTF_WHEEL = 0x0800
MOUSEEVENTF_HWHEEL = 0x1000
MOUSEEVENTF_MOVE_NOCOALESCE = 0x2000
MOUSEEVENTF_VIRTUALDESK = 0x4000
MOUSEEVENTF_ABSOLUTE = 0x8000


# ============================================================
# Win32 结构体定义 (ctypes)
# ============================================================

class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", ctypes.c_long),
        ("dy", ctypes.c_long),
        ("mouseData", ctypes.c_ulong),
        ("dwFlags", ctypes.c_ulong),
        ("time", ctypes.c_ulong),
        ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong)),
    ]


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", ctypes.c_ushort),
        ("wScan", ctypes.c_ushort),
        ("dwFlags", ctypes.c_ulong),
        ("time", ctypes.c_ulong),
        ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong)),
    ]


class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [
        ("uMsg", ctypes.c_ulong),
        ("wParamL", ctypes.c_ushort),
        ("wParamH", ctypes.c_ushort),
    ]


class _INPUT_UNION(ctypes.Union):
    _fields_ = [
        ("mi", MOUSEINPUT),
        ("ki", KEYBDINPUT),
        ("hi", HARDWAREINPUT),
    ]


class INPUT(ctypes.Structure):
    _fields_ = [
        ("type", ctypes.c_ulong),
        ("union", _INPUT_UNION),
    ]


# ============================================================
# Win32 API 函数声明
# ============================================================

user32 = ctypes.windll.user32

SendInput = user32.SendInput
SendInput.argtypes = [ctypes.c_uint, ctypes.POINTER(INPUT), ctypes.c_int]
SendInput.restype = ctypes.c_uint

MapVirtualKeyW = user32.MapVirtualKeyW
MapVirtualKeyW.argtypes = [ctypes.c_uint, ctypes.c_uint]
MapVirtualKeyW.restype = ctypes.c_uint

GetKeyState = user32.GetKeyState
GetKeyState.argtypes = [ctypes.c_int]
GetKeyState.restype = ctypes.c_short

GetAsyncKeyState = user32.GetAsyncKeyState
GetAsyncKeyState.argtypes = [ctypes.c_int]
GetAsyncKeyState.restype = ctypes.c_short


# ============================================================
# InputBuilder - 输入构建器
# ============================================================

class InputBuilder:
    """构建 INPUT 结构体数组。

    与原 C# 项目 ``Fischless.WindowsInput.InputBuilder`` 完全对应。
    支持链式调用。

    示例::

        inputs = (InputBuilder()
                    .add_key_down(VK.VK_A)
                    .add_key_up(VK.VK_A)
                    .to_array())
    """

    def __init__(self):
        self._input_list: List[INPUT] = []

    @staticmethod
    def is_extended_key(key_code: VK) -> bool:
        """判断是否为扩展键 (与原 C# IsExtendedKey 一致)"""
        return key_code in EXTENDED_KEYS

    def add_key_down(self, key_code: Union[VK, int], is_extended_key: Optional[bool] = None) -> "InputBuilder":
        """添加键盘按下事件"""
        key_code = VK(key_code)
        use_extended = is_extended_key if is_extended_key is not None else self.is_extended_key(key_code)

        # 处理小键盘 Enter
        if key_code == VK.VK_NUMPAD_ENTER:
            key_code = VK.VK_RETURN
            use_extended = True

        scan_code = MapVirtualKeyW(int(key_code), 0) & 0xFF
        flags = KEYEVENTF_EXTENDEDKEY if use_extended else 0

        inp = INPUT()
        inp.type = INPUT_KEYBOARD
        inp.union.ki.wVk = int(key_code)
        inp.union.ki.wScan = scan_code
        inp.union.ki.dwFlags = flags
        inp.union.ki.time = 0
        inp.union.ki.dwExtraInfo = None

        self._input_list.append(inp)
        return self

    def add_key_up(self, key_code: Union[VK, int], is_extended_key: Optional[bool] = None) -> "InputBuilder":
        """添加键盘释放事件"""
        key_code = VK(key_code)
        use_extended = is_extended_key if is_extended_key is not None else self.is_extended_key(key_code)

        if key_code == VK.VK_NUMPAD_ENTER:
            key_code = VK.VK_RETURN
            use_extended = True

        scan_code = MapVirtualKeyW(int(key_code), 0) & 0xFF
        flags = KEYEVENTF_KEYUP | (KEYEVENTF_EXTENDEDKEY if use_extended else 0)

        inp = INPUT()
        inp.type = INPUT_KEYBOARD
        inp.union.ki.wVk = int(key_code)
        inp.union.ki.wScan = scan_code
        inp.union.ki.dwFlags = flags
        inp.union.ki.time = 0
        inp.union.ki.dwExtraInfo = None

        self._input_list.append(inp)
        return self

    def add_key_press(self, key_code: Union[VK, int], is_extended_key: Optional[bool] = None) -> "InputBuilder":
        """添加键盘按下+释放事件 (完整按键)"""
        self.add_key_down(key_code, is_extended_key)
        self.add_key_up(key_code, is_extended_key)
        return self

    def add_character(self, character: str) -> "InputBuilder":
        """添加 Unicode 字符输入事件"""
        char_code = ord(character)

        inp_down = INPUT()
        inp_down.type = INPUT_KEYBOARD
        inp_down.union.ki.wVk = 0
        inp_down.union.ki.wScan = char_code
        inp_down.union.ki.dwFlags = KEYEVENTF_UNICODE
        inp_down.union.ki.time = 0
        inp_down.union.ki.dwExtraInfo = None

        inp_up = INPUT()
        inp_up.type = INPUT_KEYBOARD
        inp_up.union.ki.wVk = 0
        inp_up.union.ki.wScan = char_code
        inp_up.union.ki.dwFlags = KEYEVENTF_KEYUP | KEYEVENTF_UNICODE
        inp_up.union.ki.time = 0
        inp_up.union.ki.dwExtraInfo = None

        self._input_list.append(inp_down)
        self._input_list.append(inp_up)
        return self

    def add_characters(self, text: str) -> "InputBuilder":
        """添加一串 Unicode 字符输入事件"""
        for ch in text:
            self.add_character(ch)
        return self

    # ── 鼠标事件 ──

    def add_relative_mouse_movement(self, dx: int, dy: int) -> "InputBuilder":
        """添加鼠标相对移动事件"""
        inp = INPUT()
        inp.type = INPUT_MOUSE
        inp.union.mi.dx = dx
        inp.union.mi.dy = dy
        inp.union.mi.dwFlags = MOUSEEVENTF_MOVE
        self._input_list.append(inp)
        return self

    def add_absolute_mouse_movement(self, x: int, y: int) -> "InputBuilder":
        """添加鼠标绝对移动事件"""
        inp = INPUT()
        inp.type = INPUT_MOUSE
        inp.union.mi.dx = x
        inp.union.mi.dy = y
        inp.union.mi.dwFlags = MOUSEEVENTF_MOVE | MOUSEEVENTF_ABSOLUTE
        self._input_list.append(inp)
        return self

    def add_absolute_mouse_movement_on_virtual_desktop(self, x: int, y: int) -> "InputBuilder":
        """添加鼠标在虚拟桌面上的绝对移动事件 (多显示器)"""
        inp = INPUT()
        inp.type = INPUT_MOUSE
        inp.union.mi.dx = x
        inp.union.mi.dy = y
        inp.union.mi.dwFlags = MOUSEEVENTF_MOVE | MOUSEEVENTF_ABSOLUTE | MOUSEEVENTF_VIRTUALDESK
        self._input_list.append(inp)
        return self

    def add_mouse_button_down(self, button: MouseButton) -> "InputBuilder":
        """添加鼠标按键按下事件"""
        flag = self._to_mouse_button_down_flag(button)
        inp = INPUT()
        inp.type = INPUT_MOUSE
        inp.union.mi.dwFlags = flag
        self._input_list.append(inp)
        return self

    def add_mouse_button_up(self, button: MouseButton) -> "InputBuilder":
        """添加鼠标按键释放事件"""
        flag = self._to_mouse_button_up_flag(button)
        inp = INPUT()
        inp.type = INPUT_MOUSE
        inp.union.mi.dwFlags = flag
        self._input_list.append(inp)
        return self

    def add_mouse_button_click(self, button: MouseButton) -> "InputBuilder":
        """添加鼠标按键点击事件 (按下+释放)"""
        return self.add_mouse_button_down(button).add_mouse_button_up(button)

    def add_mouse_button_double_click(self, button: MouseButton) -> "InputBuilder":
        """添加鼠标按键双击事件"""
        return self.add_mouse_button_click(button).add_mouse_button_click(button)

    def add_mouse_x_button_down(self, button_id: int) -> "InputBuilder":
        """添加扩展鼠标键按下事件"""
        inp = INPUT()
        inp.type = INPUT_MOUSE
        inp.union.mi.dwFlags = MOUSEEVENTF_XDOWN
        inp.union.mi.mouseData = button_id
        self._input_list.append(inp)
        return self

    def add_mouse_x_button_up(self, button_id: int) -> "InputBuilder":
        """添加扩展鼠标键释放事件"""
        inp = INPUT()
        inp.type = INPUT_MOUSE
        inp.union.mi.dwFlags = MOUSEEVENTF_XUP
        inp.union.mi.mouseData = button_id
        self._input_list.append(inp)
        return self

    def add_mouse_x_button_click(self, button_id: int) -> "InputBuilder":
        """添加扩展鼠标键点击事件"""
        return self.add_mouse_x_button_down(button_id).add_mouse_x_button_up(button_id)

    def add_mouse_x_button_double_click(self, button_id: int) -> "InputBuilder":
        """添加扩展鼠标键双击事件"""
        return self.add_mouse_x_button_click(button_id).add_mouse_x_button_click(button_id)

    def add_mouse_vertical_wheel_scroll(self, scroll_amount: int) -> "InputBuilder":
        """添加鼠标垂直滚轮事件"""
        inp = INPUT()
        inp.type = INPUT_MOUSE
        inp.union.mi.dwFlags = MOUSEEVENTF_WHEEL
        inp.union.mi.mouseData = scroll_amount
        self._input_list.append(inp)
        return self

    def add_mouse_horizontal_wheel_scroll(self, scroll_amount: int) -> "InputBuilder":
        """添加鼠标水平滚轮事件"""
        inp = INPUT()
        inp.type = INPUT_MOUSE
        inp.union.mi.dwFlags = MOUSEEVENTF_HWHEEL
        inp.union.mi.mouseData = scroll_amount
        self._input_list.append(inp)
        return self

    def to_array(self):
        """将构建的输入列表转为 ctypes 数组"""
        arr = (INPUT * len(self._input_list))(*self._input_list)
        return arr

    def __len__(self):
        return len(self._input_list)

    # ── 辅助方法 ──

    @staticmethod
    def _to_mouse_button_down_flag(button: MouseButton) -> int:
        """将 MouseButton 转换为按下标志位"""
        mapping = {
            MouseButton.LeftButton: MOUSEEVENTF_LEFTDOWN,
            MouseButton.MiddleButton: MOUSEEVENTF_MIDDLEDOWN,
            MouseButton.RightButton: MOUSEEVENTF_RIGHTDOWN,
        }
        return mapping.get(button, MOUSEEVENTF_LEFTDOWN)

    @staticmethod
    def _to_mouse_button_up_flag(button: MouseButton) -> int:
        """将 MouseButton 转换为释放标志位"""
        mapping = {
            MouseButton.LeftButton: MOUSEEVENTF_LEFTUP,
            MouseButton.MiddleButton: MOUSEEVENTF_MIDDLEUP,
            MouseButton.RightButton: MOUSEEVENTF_RIGHTUP,
        }
        return mapping.get(button, MOUSEEVENTF_LEFTUP)


# ============================================================
# 输入分发器
# ============================================================

def dispatch_input(inputs) -> int:
    """发送模拟输入。

    与原 C# ``WindowsInputMessageDispatcher.DispatchInput`` 对应。

    Args:
        inputs: ctypes INPUT 数组

    Returns:
        成功发送的事件数量

    Raises:
        ValueError: 输入数组为空
        RuntimeError: SendInput 调用失败
    """
    count = len(inputs)
    if count == 0:
        raise ValueError("输入数组为空")

    result = SendInput(count, inputs, ctypes.sizeof(INPUT))
    if result != count:
        raise RuntimeError(
            f"模拟键鼠消息发送失败 (发送 {count}, 成功 {result})！"
            "常见原因：1. 未以管理员权限运行程序；2. 存在安全软件拦截"
        )
    return result


# ============================================================
# 键盘状态查询
# ============================================================

def is_key_down(key_code: Union[VK, int]) -> bool:
    """检查按键是否按下 (使用 GetKeyState)"""
    return GetKeyState(int(key_code)) < 0


def is_key_up(key_code: Union[VK, int]) -> bool:
    """检查按键是否释放"""
    return not is_key_down(key_code)


def is_hardware_key_down(key_code: Union[VK, int]) -> bool:
    """检查物理按键是否按下 (使用 GetAsyncKeyState)"""
    return GetAsyncKeyState(int(key_code)) < 0


def is_hardware_key_up(key_code: Union[VK, int]) -> bool:
    """检查物理按键是否释放"""
    return not is_hardware_key_down(key_code)


def is_toggling_key_in_effect(key_code: Union[VK, int]) -> bool:
    """检查切换键是否激活 (如 Caps Lock、Num Lock)"""
    return (GetKeyState(int(key_code)) & 1) == 1
