"""
Windows 虚拟键码定义

参考: https://learn.microsoft.com/en-us/windows/win32/inputdev/virtual-key-codes

与原 C# 项目 Vanara.PInvoke.User32.VK 对应。
"""

from enum import IntEnum


class VK(IntEnum):
    """Windows 虚拟键码 (Virtual-Key Codes)"""

    # ── 鼠标按键 ──
    VK_LBUTTON = 0x01   # 鼠标左键
    VK_RBUTTON = 0x02   # 鼠标右键
    VK_CANCEL = 0x03    # Ctrl+Break
    VK_MBUTTON = 0x04   # 鼠标中键
    VK_XBUTTON1 = 0x05  # 鼠标侧键1
    VK_XBUTTON2 = 0x06  # 鼠标侧键2

    # ── 控制键 ──
    VK_BACK = 0x08       # Backspace
    VK_TAB = 0x09        # Tab
    VK_CLEAR = 0x0C      # Clear
    VK_RETURN = 0x0D     # Enter
    VK_SHIFT = 0x10      # Shift
    VK_CONTROL = 0x11    # Ctrl
    VK_MENU = 0x12       # Alt
    VK_PAUSE = 0x13      # Pause
    VK_CAPITAL = 0x14    # Caps Lock
    VK_ESCAPE = 0x1B     # Esc
    VK_SPACE = 0x20      # 空格

    # ── 导航键 ──
    VK_PRIOR = 0x21      # Page Up
    VK_NEXT = 0x22       # Page Down
    VK_END = 0x23        # End
    VK_HOME = 0x24       # Home
    VK_LEFT = 0x25       # 左箭头
    VK_UP = 0x26         # 上箭头
    VK_RIGHT = 0x27      # 右箭头
    VK_DOWN = 0x28       # 下箭头
    VK_SELECT = 0x29     # Select
    VK_PRINT = 0x2A      # Print
    VK_EXECUTE = 0x2B    # Execute
    VK_SNAPSHOT = 0x2C   # Print Screen
    VK_INSERT = 0x2D     # Insert
    VK_DELETE = 0x2E     # Delete
    VK_HELP = 0x2F       # Help

    # ── 数字键 (主键盘) ──
    VK_0 = 0x30
    VK_1 = 0x31
    VK_2 = 0x32
    VK_3 = 0x33
    VK_4 = 0x34
    VK_5 = 0x35
    VK_6 = 0x36
    VK_7 = 0x37
    VK_8 = 0x38
    VK_9 = 0x39

    # ── 字母键 ──
    VK_A = 0x41
    VK_B = 0x42
    VK_C = 0x43
    VK_D = 0x44
    VK_E = 0x45
    VK_F = 0x46
    VK_G = 0x47
    VK_H = 0x48
    VK_I = 0x49
    VK_J = 0x4A
    VK_K = 0x4B
    VK_L = 0x4C
    VK_M = 0x4D
    VK_N = 0x4E
    VK_O = 0x4F
    VK_P = 0x50
    VK_Q = 0x51
    VK_R = 0x52
    VK_S = 0x53
    VK_T = 0x54
    VK_U = 0x55
    VK_V = 0x56
    VK_W = 0x57
    VK_X = 0x58
    VK_Y = 0x59
    VK_Z = 0x5A

    # ── Windows 键 ──
    VK_LWIN = 0x5B       # 左 Win 键
    VK_RWIN = 0x5C       # 右 Win 键
    VK_APPS = 0x5D       # 菜单键

    VK_SLEEP = 0x5F      # Sleep 键

    # ── 小键盘 ──
    VK_NUMPAD0 = 0x60
    VK_NUMPAD1 = 0x61
    VK_NUMPAD2 = 0x62
    VK_NUMPAD3 = 0x63
    VK_NUMPAD4 = 0x64
    VK_NUMPAD5 = 0x65
    VK_NUMPAD6 = 0x66
    VK_NUMPAD7 = 0x67
    VK_NUMPAD8 = 0x68
    VK_NUMPAD9 = 0x69
    VK_MULTIPLY = 0x6A   # 小键盘 *
    VK_ADD = 0x6B        # 小键盘 +
    VK_SEPARATOR = 0x6C  # 小键盘分隔符
    VK_SUBTRACT = 0x6D   # 小键盘 -
    VK_DECIMAL = 0x6E    # 小键盘 .
    VK_DIVIDE = 0x6F     # 小键盘 /

    # ── 功能键 ──
    VK_F1 = 0x70
    VK_F2 = 0x71
    VK_F3 = 0x72
    VK_F4 = 0x73
    VK_F5 = 0x74
    VK_F6 = 0x75
    VK_F7 = 0x76
    VK_F8 = 0x77
    VK_F9 = 0x78
    VK_F10 = 0x79
    VK_F11 = 0x7A
    VK_F12 = 0x7B
    VK_F13 = 0x7C
    VK_F14 = 0x7D
    VK_F15 = 0x7E
    VK_F16 = 0x7F
    VK_F17 = 0x80
    VK_F18 = 0x81
    VK_F19 = 0x82
    VK_F20 = 0x83
    VK_F21 = 0x84
    VK_F22 = 0x85
    VK_F23 = 0x86
    VK_F24 = 0x87

    # ── 锁定键 ──
    VK_NUMLOCK = 0x90    # Num Lock
    VK_SCROLL = 0x91     # Scroll Lock

    # ── 左/右区分键 ──
    VK_LSHIFT = 0xA0     # 左 Shift
    VK_RSHIFT = 0xA1     # 右 Shift
    VK_LCONTROL = 0xA2   # 左 Ctrl
    VK_RCONTROL = 0xA3   # 右 Ctrl
    VK_LMENU = 0xA4      # 左 Alt
    VK_RMENU = 0xA5      # 右 Alt

    # ── 浏览器键 ──
    VK_BROWSER_BACK = 0xA6
    VK_BROWSER_FORWARD = 0xA7
    VK_BROWSER_REFRESH = 0xA8
    VK_BROWSER_STOP = 0xA9
    VK_BROWSER_SEARCH = 0xAA
    VK_BROWSER_FAVORITES = 0xAB
    VK_BROWSER_HOME = 0xAC

    # ── 媒体键 ──
    VK_VOLUME_MUTE = 0xAD
    VK_VOLUME_DOWN = 0xAE
    VK_VOLUME_UP = 0xAF
    VK_MEDIA_NEXT_TRACK = 0xB0
    VK_MEDIA_PREV_TRACK = 0xB1
    VK_MEDIA_STOP = 0xB2
    VK_MEDIA_PLAY_PAUSE = 0xB3

    # ── OEM 键 ──
    VK_OEM_1 = 0xBA       # ;:
    VK_OEM_PLUS = 0xBB    # =+
    VK_OEM_COMMA = 0xBC   # ,<
    VK_OEM_MINUS = 0xBD   # -_
    VK_OEM_PERIOD = 0xBE  # .>
    VK_OEM_2 = 0xBF       # /?
    VK_OEM_3 = 0xC0       # `~
    VK_OEM_4 = 0xDB       # [{
    VK_OEM_5 = 0xDC       # \|
    VK_OEM_6 = 0xDD       # ]}
    VK_OEM_7 = 0xDE       # '"
    VK_OEM_8 = 0xDF

    # ── 特殊 ──
    VK_NUMPAD_ENTER = 0x0E  # 小键盘 Enter (自定义码, 与原始 C# 项目一致)


# 扩展键集合 (与原 C# InputBuilder.IsExtendedKey 一致)
EXTENDED_KEYS = frozenset({
    VK.VK_MENU,
    VK.VK_LMENU,
    VK.VK_RMENU,
    VK.VK_CONTROL,
    VK.VK_RCONTROL,
    VK.VK_INSERT,
    VK.VK_DELETE,
    VK.VK_HOME,
    VK.VK_END,
    VK.VK_PRIOR,
    VK.VK_NEXT,
    VK.VK_RIGHT,
    VK.VK_UP,
    VK.VK_LEFT,
    VK.VK_DOWN,
    VK.VK_NUMLOCK,
    VK.VK_CANCEL,
    VK.VK_SNAPSHOT,
    VK.VK_DIVIDE,
})


def parse_key(name: str) -> VK:
    """通过名称解析虚拟键码。

    支持的格式::

        "VK_A"       -> VK.VK_A
        "a"          -> VK.VK_A
        "A"          -> VK.VK_A
        "enter"      -> VK.VK_RETURN
        "space"      -> VK.VK_SPACE
        "ctrl"       -> VK.VK_CONTROL
        "alt"        -> VK.VK_MENU
        "shift"      -> VK.VK_SHIFT
        "tab"        -> VK.VK_TAB
        "escape"     -> VK.VK_ESCAPE
        "backspace"  -> VK.VK_BACK
        "delete"     -> VK.VK_DELETE
        "f1" ~ "f24" -> VK.VK_F1 ~ VK.VK_F24

    Args:
        name: 键名字符串

    Returns:
        对应的 VK 枚举值

    Raises:
        ValueError: 无法识别的键名
    """
    upper = name.upper().strip()

    # 别名映射
    aliases = {
        "ENTER": "VK_RETURN",
        "RETURN": "VK_RETURN",
        "SPACE": "VK_SPACE",
        "CTRL": "VK_CONTROL",
        "CONTROL": "VK_CONTROL",
        "ALT": "VK_MENU",
        "SHIFT": "VK_SHIFT",
        "TAB": "VK_TAB",
        "ESC": "VK_ESCAPE",
        "ESCAPE": "VK_ESCAPE",
        "BACKSPACE": "VK_BACK",
        "DELETE": "VK_DELETE",
        "DEL": "VK_DELETE",
        "INSERT": "VK_INSERT",
        "INS": "VK_INSERT",
        "HOME": "VK_HOME",
        "END": "VK_END",
        "PAGEUP": "VK_PRIOR",
        "PAGE_UP": "VK_PRIOR",
        "PAGEDOWN": "VK_NEXT",
        "PAGE_DOWN": "VK_NEXT",
        "UP": "VK_UP",
        "DOWN": "VK_DOWN",
        "LEFT": "VK_LEFT",
        "RIGHT": "VK_RIGHT",
        "CAPSLOCK": "VK_CAPITAL",
        "CAPS_LOCK": "VK_CAPITAL",
        "NUMLOCK": "VK_NUMLOCK",
        "NUM_LOCK": "VK_NUMLOCK",
        "SCROLLLOCK": "VK_SCROLL",
        "SCROLL_LOCK": "VK_SCROLL",
        "PRINTSCREEN": "VK_SNAPSHOT",
        "PRINT_SCREEN": "VK_SNAPSHOT",
        "PRTSC": "VK_SNAPSHOT",
        "PAUSE": "VK_PAUSE",
        "WIN": "VK_LWIN",
        "WINDOWS": "VK_LWIN",
        "APPS": "VK_APPS",
        "MENU": "VK_APPS",
    }

    # 直接匹配别名
    if upper in aliases:
        return VK[aliases[upper]]

    # 尝试 VK_前缀匹配
    if upper.startswith("VK_"):
        try:
            return VK[upper]
        except KeyError:
            pass

    # 尝试加 VK_ 前缀
    try:
        return VK[f"VK_{upper}"]
    except KeyError:
        pass

    # 单个字符
    if len(name) == 1:
        ch = name.upper()
        if 'A' <= ch <= 'Z':
            return VK(ord(ch))
        if '0' <= ch <= '9':
            return VK(ord(ch))

    # F键
    if upper.startswith("F") and upper[1:].isdigit():
        fn = int(upper[1:])
        if 1 <= fn <= 24:
            return VK[f"VK_F{fn}"]

    raise ValueError(f"无法识别的键名: '{name}'。请使用 VK 枚举或标准键名（如 'a', 'enter', 'f1'）")
