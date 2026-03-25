"""
鼠标模拟器

与原 C# 项目 ``Fischless.WindowsInput.MouseSimulator`` 完全对应。
提供鼠标移动、点击、滚轮等功能，支持链式调用。
"""

import time
from typing import Optional

from .mouse_button import MouseButton
from .input_builder import InputBuilder, dispatch_input


class MouseSimulator:
    """鼠标模拟器

    支持鼠标移动、点击、双击、滚轮等操作。
    所有方法返回 self 以支持链式调用。

    示例::

        from fischless_input import InputSimulator

        sim = InputSimulator()

        # 移动鼠标到屏幕坐标（使用归一化坐标 0~65535）
        sim.mouse.move_mouse_to(32767, 32767)  # 屏幕中心

        # 左键点击
        sim.mouse.left_button_click()

        # 右键双击
        sim.mouse.right_button_double_click()

        # 链式调用
        (sim.mouse
            .move_mouse_to(100, 200)
            .left_button_click()
            .sleep(500)
            .move_mouse_by(50, 0)
            .left_button_click())
    """

    def __init__(self):
        pass

    # ── 鼠标移动 ──

    def move_mouse_by(self, pixel_delta_x: int, pixel_delta_y: int) -> "MouseSimulator":
        """相对移动鼠标

        以像素为单位，相对于当前位置移动，正值为向右/向下。

        Args:
            pixel_delta_x: X 轴位移量（像素）
            pixel_delta_y: Y 轴位移量（像素）

        Returns:
            self

        示例::

            sim.mouse.move_mouse_by(100, 0)   # 向右移动 100 像素
            sim.mouse.move_mouse_by(0, -50)   # 向上移动 50 像素
        """
        inputs = InputBuilder().add_relative_mouse_movement(pixel_delta_x, pixel_delta_y).to_array()
        dispatch_input(inputs)
        return self

    def move_mouse_to(self, absolute_x: float, absolute_y: float) -> "MouseSimulator":
        """移动鼠标到绝对坐标

        使用归一化坐标系 (0~65535)：
        - (0, 0) 为屏幕左上角
        - (65535, 65535) 为屏幕右下角

        Args:
            absolute_x: X 坐标 (0~65535)
            absolute_y: Y 坐标 (0~65535)

        Returns:
            self

        示例::

            # 移动到屏幕中心
            sim.mouse.move_mouse_to(32767, 32767)

            # 移动到左上角
            sim.mouse.move_mouse_to(0, 0)
        """
        inputs = InputBuilder().add_absolute_mouse_movement(
            int(absolute_x), int(absolute_y)
        ).to_array()
        dispatch_input(inputs)
        return self

    def move_mouse_to_position_on_virtual_desktop(
        self, absolute_x: float, absolute_y: float
    ) -> "MouseSimulator":
        """移动鼠标到虚拟桌面上的绝对坐标（多显示器）

        适用于多显示器场景，坐标映射到整个虚拟桌面。

        Args:
            absolute_x: X 坐标 (0~65535)
            absolute_y: Y 坐标 (0~65535)

        Returns:
            self
        """
        inputs = InputBuilder().add_absolute_mouse_movement_on_virtual_desktop(
            int(absolute_x), int(absolute_y)
        ).to_array()
        dispatch_input(inputs)
        return self

    # ── 左键 ──

    def left_button_down(self) -> "MouseSimulator":
        """按下鼠标左键（不释放）

        Returns:
            self
        """
        inputs = InputBuilder().add_mouse_button_down(MouseButton.LeftButton).to_array()
        dispatch_input(inputs)
        return self

    def left_button_up(self) -> "MouseSimulator":
        """释放鼠标左键

        Returns:
            self
        """
        inputs = InputBuilder().add_mouse_button_up(MouseButton.LeftButton).to_array()
        dispatch_input(inputs)
        return self

    def left_button_click(self) -> "MouseSimulator":
        """鼠标左键单击

        Returns:
            self

        示例::

            sim.mouse.left_button_click()
        """
        inputs = InputBuilder().add_mouse_button_click(MouseButton.LeftButton).to_array()
        dispatch_input(inputs)
        return self

    def left_button_double_click(self) -> "MouseSimulator":
        """鼠标左键双击

        Returns:
            self
        """
        inputs = InputBuilder().add_mouse_button_double_click(MouseButton.LeftButton).to_array()
        dispatch_input(inputs)
        return self

    # ── 中键 ──

    def middle_button_down(self) -> "MouseSimulator":
        """按下鼠标中键"""
        inputs = InputBuilder().add_mouse_button_down(MouseButton.MiddleButton).to_array()
        dispatch_input(inputs)
        return self

    def middle_button_up(self) -> "MouseSimulator":
        """释放鼠标中键"""
        inputs = InputBuilder().add_mouse_button_up(MouseButton.MiddleButton).to_array()
        dispatch_input(inputs)
        return self

    def middle_button_click(self) -> "MouseSimulator":
        """鼠标中键单击"""
        inputs = InputBuilder().add_mouse_button_click(MouseButton.MiddleButton).to_array()
        dispatch_input(inputs)
        return self

    def middle_button_double_click(self) -> "MouseSimulator":
        """鼠标中键双击"""
        inputs = InputBuilder().add_mouse_button_double_click(MouseButton.MiddleButton).to_array()
        dispatch_input(inputs)
        return self

    # ── 右键 ──

    def right_button_down(self) -> "MouseSimulator":
        """按下鼠标右键"""
        inputs = InputBuilder().add_mouse_button_down(MouseButton.RightButton).to_array()
        dispatch_input(inputs)
        return self

    def right_button_up(self) -> "MouseSimulator":
        """释放鼠标右键"""
        inputs = InputBuilder().add_mouse_button_up(MouseButton.RightButton).to_array()
        dispatch_input(inputs)
        return self

    def right_button_click(self) -> "MouseSimulator":
        """鼠标右键单击

        示例::

            sim.mouse.right_button_click()
        """
        inputs = InputBuilder().add_mouse_button_click(MouseButton.RightButton).to_array()
        dispatch_input(inputs)
        return self

    def right_button_double_click(self) -> "MouseSimulator":
        """鼠标右键双击"""
        inputs = InputBuilder().add_mouse_button_double_click(MouseButton.RightButton).to_array()
        dispatch_input(inputs)
        return self

    # ── 扩展键 (X 按钮) ──

    def x_button_down(self, button_id: int) -> "MouseSimulator":
        """按下鼠标扩展按键

        Args:
            button_id: 按钮 ID (1 或 2)
        """
        inputs = InputBuilder().add_mouse_x_button_down(button_id).to_array()
        dispatch_input(inputs)
        return self

    def x_button_up(self, button_id: int) -> "MouseSimulator":
        """释放鼠标扩展按键

        Args:
            button_id: 按钮 ID (1 或 2)
        """
        inputs = InputBuilder().add_mouse_x_button_up(button_id).to_array()
        dispatch_input(inputs)
        return self

    def x_button_click(self, button_id: int) -> "MouseSimulator":
        """鼠标扩展按键单击

        Args:
            button_id: 按钮 ID (1 或 2)
        """
        inputs = InputBuilder().add_mouse_x_button_click(button_id).to_array()
        dispatch_input(inputs)
        return self

    def x_button_double_click(self, button_id: int) -> "MouseSimulator":
        """鼠标扩展按键双击

        Args:
            button_id: 按钮 ID (1 或 2)
        """
        inputs = InputBuilder().add_mouse_x_button_double_click(button_id).to_array()
        dispatch_input(inputs)
        return self

    # ── 滚轮 ──

    def vertical_scroll(self, scroll_amount_in_clicks: int) -> "MouseSimulator":
        """垂直滚轮滚动

        Args:
            scroll_amount_in_clicks: 滚动量 (正值向上, 负值向下), 1 = 一档滚轮

        Returns:
            self

        示例::

            sim.mouse.vertical_scroll(3)   # 向上滚动3档
            sim.mouse.vertical_scroll(-3)  # 向下滚动3档
        """
        inputs = InputBuilder().add_mouse_vertical_wheel_scroll(
            scroll_amount_in_clicks * 120
        ).to_array()
        dispatch_input(inputs)
        return self

    def horizontal_scroll(self, scroll_amount_in_clicks: int) -> "MouseSimulator":
        """水平滚轮滚动

        Args:
            scroll_amount_in_clicks: 滚动量 (正值向右, 负值向左)

        Returns:
            self
        """
        inputs = InputBuilder().add_mouse_horizontal_wheel_scroll(
            scroll_amount_in_clicks * 120
        ).to_array()
        dispatch_input(inputs)
        return self

    # ── 延时 ──

    def sleep(self, milliseconds: int) -> "MouseSimulator":
        """暂停指定毫秒数

        Args:
            milliseconds: 等待时间（毫秒）

        Returns:
            self
        """
        time.sleep(milliseconds / 1000.0)
        return self
