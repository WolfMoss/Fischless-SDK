"""
鼠标按钮枚举

与原 C# 项目 Fischless.WindowsInput.MouseButton 对应。
"""

from enum import IntEnum


class MouseButton(IntEnum):
    """鼠标按钮"""
    LeftButton = 0
    MiddleButton = 1
    RightButton = 2
