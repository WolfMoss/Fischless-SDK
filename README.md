# FischlessSDK - Windows 键鼠模拟 Python SDK

> 基于 Windows `SendInput` API 的纯 Python 键盘鼠标模拟框架。  
> 移植自 [Fischless.WindowsInput](https://github.com/babalae/better-genshin-impact) C# 项目。

## 📋 特性

- **零依赖** - 纯 Python + ctypes，无需安装任何第三方库
- **完整覆盖** - 键盘按键、鼠标移动/点击/滚轮、组合键、Unicode 文本输入
- **链式调用** - 所有操作方法返回 self，支持流畅的链式 API
- **双层 API** - 面向对象的 `InputSimulator` + 函数式的便捷 API
- **键名解析** - 支持字符串键名（如 `"ctrl"`, `"enter"`, `"f1"`），无需记忆键码
- **键盘状态查询** - 检测按键按下/释放、切换键状态

## 🔧 安装

```bash
# 方式1: 直接安装
pip install -e D:\codes\FischlessSDK

# 方式2: 复制到项目中
# 将 fischless_input 文件夹复制到你的项目目录即可
```

## 🚀 快速开始

### 面向对象 API（推荐）

```python
from fischless_input import InputSimulator, VK

sim = InputSimulator()

# ── 键盘操作 ──
sim.keyboard.key_press("a")              # 按下并释放 A 键
sim.keyboard.key_press(VK.VK_RETURN)     # 按 Enter
sim.keyboard.text_entry("Hello, World!") # 输入文本
sim.keyboard.modified_key_stroke("ctrl", "c")  # Ctrl+C

# ── 鼠标操作 ──
sim.mouse.move_mouse_to(32767, 32767)    # 移动到屏幕中心
sim.mouse.left_button_click()            # 左键点击
sim.mouse.vertical_scroll(3)             # 向上滚动
```

### 函数式 API（更简洁）

```python
from fischless_input.api import *

move_to(960, 540)   # 移动鼠标到像素坐标
click()              # 左键点击
press("enter")       # 按 Enter
type_text("你好")    # 输入中文
hotkey("ctrl", "s")  # Ctrl+S
sleep(1000)          # 等待 1 秒
```

---

## 📖 完整 API 文档

### 1. InputSimulator - 主入口类

```python
from fischless_input import InputSimulator

sim = InputSimulator()
```

| 属性/方法 | 类型 | 说明 |
|-----------|------|------|
| `sim.keyboard` | `KeyboardSimulator` | 键盘模拟器 |
| `sim.mouse` | `MouseSimulator` | 鼠标模拟器 |
| `sim.is_key_down(key)` | `bool` | 检查按键是否按下 |
| `sim.is_key_up(key)` | `bool` | 检查按键是否释放 |
| `sim.is_hardware_key_down(key)` | `bool` | 检查物理按键是否按下 |
| `sim.is_hardware_key_up(key)` | `bool` | 检查物理按键是否释放 |
| `sim.is_toggling_key_in_effect(key)` | `bool` | 检查切换键是否激活 |

---

### 2. KeyboardSimulator - 键盘模拟器

所有方法返回 `self`，支持链式调用。  
`key` 参数类型为 `Union[VK, int, str]`，支持 VK 枚举、整数键码或字符串键名。

#### 2.1 基本按键

| 方法 | 说明 | 示例 |
|------|------|------|
| `key_press(key)` | 按下并释放按键 | `sim.keyboard.key_press("a")` |
| `key_down(key)` | 按下按键（不释放） | `sim.keyboard.key_down("shift")` |
| `key_up(key)` | 释放按键 | `sim.keyboard.key_up("shift")` |
| `key_press_multiple(*keys)` | 连续按下多个键 | `sim.keyboard.key_press_multiple("a", "b", "c")` |

#### 2.2 组合键

| 方法 | 说明 | 示例 |
|------|------|------|
| `modified_key_stroke(modifiers, keys)` | 带修饰键的组合键 | `sim.keyboard.modified_key_stroke("ctrl", "c")` |

```python
# 单个修饰键 + 单个键
sim.keyboard.modified_key_stroke("ctrl", "c")           # Ctrl+C

# 多个修饰键 + 单个键
sim.keyboard.modified_key_stroke(["ctrl", "shift"], "s") # Ctrl+Shift+S

# 单个修饰键 + 多个键
sim.keyboard.modified_key_stroke("alt", ["f4"])          # Alt+F4
```

#### 2.3 文本输入

| 方法 | 说明 | 示例 |
|------|------|------|
| `text_entry(text)` | 通过 Unicode 输入文本 | `sim.keyboard.text_entry("Hello 你好")` |
| `text_entry_char(char)` | 输入单个字符 | `sim.keyboard.text_entry_char("A")` |

#### 2.4 延时

| 方法 | 说明 | 示例 |
|------|------|------|
| `sleep(ms)` | 暂停指定毫秒 | `sim.keyboard.sleep(100)` |

#### 2.5 链式调用示例

```python
(sim.keyboard
    .key_press("a")
    .sleep(100)
    .key_press("b")
    .sleep(100)
    .modified_key_stroke("ctrl", "s")
    .sleep(500)
    .text_entry("保存完成"))
```

---

### 3. MouseSimulator - 鼠标模拟器

所有方法返回 `self`，支持链式调用。

#### 3.1 鼠标移动

| 方法 | 说明 |
|------|------|
| `move_mouse_to(abs_x, abs_y)` | 移动到绝对位置，坐标范围 0~65535 |
| `move_mouse_by(dx, dy)` | 相对移动，单位为像素 |
| `move_mouse_to_position_on_virtual_desktop(abs_x, abs_y)` | 多显示器绝对移动 |

```python
# 移动到屏幕中心 (归一化坐标)
sim.mouse.move_mouse_to(32767, 32767)

# 相对移动 100 像素
sim.mouse.move_mouse_by(100, 0)

# 如果你需要使用像素坐标，使用便捷 API:
from fischless_input.api import screen_to_absolute
ax, ay = screen_to_absolute(960, 540)
sim.mouse.move_mouse_to(ax, ay)
```

#### 3.2 左键操作

| 方法 | 说明 |
|------|------|
| `left_button_click()` | 左键单击 |
| `left_button_double_click()` | 左键双击 |
| `left_button_down()` | 左键按下 |
| `left_button_up()` | 左键释放 |

#### 3.3 右键操作

| 方法 | 说明 |
|------|------|
| `right_button_click()` | 右键单击 |
| `right_button_double_click()` | 右键双击 |
| `right_button_down()` | 右键按下 |
| `right_button_up()` | 右键释放 |

#### 3.4 中键操作

| 方法 | 说明 |
|------|------|
| `middle_button_click()` | 中键单击 |
| `middle_button_double_click()` | 中键双击 |
| `middle_button_down()` | 中键按下 |
| `middle_button_up()` | 中键释放 |

#### 3.5 扩展键操作

| 方法 | 说明 |
|------|------|
| `x_button_click(button_id)` | 扩展键单击 (button_id: 1 或 2) |
| `x_button_double_click(button_id)` | 扩展键双击 |
| `x_button_down(button_id)` | 扩展键按下 |
| `x_button_up(button_id)` | 扩展键释放 |

#### 3.6 滚轮操作

| 方法 | 说明 |
|------|------|
| `vertical_scroll(clicks)` | 垂直滚动（正值向上，负值向下） |
| `horizontal_scroll(clicks)` | 水平滚动（正值向右，负值向左） |

```python
sim.mouse.vertical_scroll(3)    # 向上滚动 3 档
sim.mouse.vertical_scroll(-5)   # 向下滚动 5 档
```

#### 3.7 延时

| 方法 | 说明 |
|------|------|
| `sleep(ms)` | 暂停指定毫秒 |

#### 3.8 链式调用示例

```python
(sim.mouse
    .move_mouse_to(32767, 16383)  # 移动到屏幕上方中间
    .sleep(200)
    .left_button_click()           # 点击
    .sleep(100)
    .move_mouse_by(0, 100)         # 向下移动
    .left_button_click()           # 再次点击
    .vertical_scroll(-3))          # 向下滚动
```

---

### 4. 便捷函数式 API

导入 `fischless_input.api` 模块获取全部便捷函数：

```python
from fischless_input.api import *
```

#### 4.1 鼠标函数

| 函数 | 说明 | 参数 |
|------|------|------|
| `move_to(x, y)` | 移动鼠标到像素坐标 | 屏幕像素坐标 |
| `move_by(dx, dy)` | 相对移动鼠标 | 像素偏移量 |
| `click()` | 左键单击 | - |
| `double_click()` | 左键双击 | - |
| `right_click()` | 右键单击 | - |
| `middle_click()` | 中键单击 | - |
| `left_down()` | 左键按下 | - |
| `left_up()` | 左键释放 | - |
| `right_down()` | 右键按下 | - |
| `right_up()` | 右键释放 | - |
| `scroll(amount)` | 垂直滚动 | 滚动档数 |

#### 4.2 键盘函数

| 函数 | 说明 | 参数 |
|------|------|------|
| `press(key)` | 按下并释放按键 | 键名或 VK |
| `key_down(key)` | 按下按键 | 键名或 VK |
| `key_up(key)` | 释放按键 | 键名或 VK |
| `type_text(text)` | 输入文本 | 文本字符串 |
| `hotkey(*keys)` | 执行组合键 | 修饰键 + 目标键 |

#### 4.3 工具函数

| 函数 | 说明 |
|------|------|
| `sleep(ms)` | 等待指定毫秒 |
| `get_screen_size()` | 获取屏幕分辨率 `(w, h)` |
| `screen_to_absolute(x, y)` | 像素坐标转归一化坐标 |

---

### 5. VK - 虚拟键码枚举

```python
from fischless_input import VK
```

#### 5.1 常用键码

| 键码 | 说明 | 键码 | 说明 |
|------|------|------|------|
| `VK.VK_A` ~ `VK.VK_Z` | 字母键 | `VK.VK_0` ~ `VK.VK_9` | 数字键 |
| `VK.VK_F1` ~ `VK.VK_F24` | 功能键 | `VK.VK_RETURN` | Enter |
| `VK.VK_SPACE` | 空格 | `VK.VK_ESCAPE` | Esc |
| `VK.VK_TAB` | Tab | `VK.VK_BACK` | Backspace |
| `VK.VK_SHIFT` | Shift | `VK.VK_CONTROL` | Ctrl |
| `VK.VK_MENU` | Alt | `VK.VK_LWIN` | Win |
| `VK.VK_DELETE` | Delete | `VK.VK_INSERT` | Insert |
| `VK.VK_HOME` | Home | `VK.VK_END` | End |
| `VK.VK_PRIOR` | Page Up | `VK.VK_NEXT` | Page Down |
| `VK.VK_UP` | 上箭头 | `VK.VK_DOWN` | 下箭头 |
| `VK.VK_LEFT` | 左箭头 | `VK.VK_RIGHT` | 右箭头 |

#### 5.2 字符串键名解析

`parse_key()` 函数支持多种键名格式：

```python
from fischless_input.virtual_keys import parse_key

parse_key("a")          # VK.VK_A
parse_key("enter")      # VK.VK_RETURN
parse_key("ctrl")       # VK.VK_CONTROL
parse_key("alt")        # VK.VK_MENU
parse_key("shift")      # VK.VK_SHIFT
parse_key("space")      # VK.VK_SPACE
parse_key("f1")         # VK.VK_F1
parse_key("escape")     # VK.VK_ESCAPE
parse_key("tab")        # VK.VK_TAB
parse_key("backspace")  # VK.VK_BACK
parse_key("VK_RETURN")  # VK.VK_RETURN (直接用枚举名)
```

---

## 💡 典型使用场景

### 场景1: 自动化表单填写

```python
from fischless_input.api import *

# 点击用户名输入框
move_to(500, 300)
click()
sleep(200)

# 输入用户名
type_text("admin")
sleep(100)

# Tab 到密码框
press("tab")
sleep(200)

# 输入密码
type_text("password123")
sleep(100)

# 回车提交
press("enter")
```

### 场景2: 游戏自动化

```python
from fischless_input import InputSimulator, VK

sim = InputSimulator()

# WASD 移动
sim.keyboard.key_down("w")       # 开始前进
sim.keyboard.sleep(1000)          # 走 1 秒
sim.keyboard.key_up("w")          # 停止

# 鼠标转向
sim.mouse.move_mouse_by(200, 0)   # 向右转

# 技能释放
sim.keyboard.key_press("e")       # 按 E 技能
sim.keyboard.sleep(500)
sim.mouse.left_button_click()     # 左键攻击
```

### 场景3: 键盘状态检测

```python
from fischless_input import InputSimulator, VK
import time

sim = InputSimulator()

# 等待用户按下 Caps Lock
print("请按 Caps Lock...")
while not sim.is_toggling_key_in_effect(VK.VK_CAPITAL):
    time.sleep(0.1)
print("Caps Lock 已激活！")

# 检测 Shift 是否按下
if sim.is_key_down(VK.VK_SHIFT):
    print("Shift 正在被按下")
```

### 场景4: 拖拽操作

```python
from fischless_input.api import *

# 从 (100, 100) 拖拽到 (500, 500)
move_to(100, 100)
sleep(100)
left_down()
sleep(50)

# 缓慢移动（模拟拖拽）
for i in range(20):
    move_by(20, 20)
    sleep(20)

left_up()
```

---

## ⚠️ 注意事项

1. **管理员权限** - 某些应用（如 UAC 弹窗、全屏游戏）可能需要以管理员身份运行 Python
2. **安全软件** - 360 等安全软件可能拦截 `SendInput` 调用，请添加信任
3. **仅限 Windows** - 本 SDK 使用 Windows API，仅支持 Windows 操作系统
4. **坐标系统** - `move_mouse_to` 使用归一化坐标 (0~65535)，便捷 API 的 `move_to` 使用像素坐标
5. **按键延时** - 在连续操作间建议添加 `sleep()` 延时，避免操作过快被目标程序忽略

## 📁 项目结构

```
FischlessSDK/
├── pyproject.toml              # 包构建配置
├── README.md                   # 本文档
└── fischless_input/            # 核心包
    ├── __init__.py             # 包入口
    ├── simulator.py            # InputSimulator 主入口类
    ├── keyboard.py             # KeyboardSimulator 键盘模拟器
    ├── mouse.py                # MouseSimulator 鼠标模拟器
    ├── input_builder.py        # InputBuilder 底层构建器 + Win32 API
    ├── virtual_keys.py         # VK 虚拟键码枚举 + 解析器
    ├── mouse_button.py         # MouseButton 鼠标按钮枚举
    └── api.py                  # 便捷函数式 API
```

## 🔗 架构映射 (C# → Python)

| C# 原始类 | Python 对应 | 说明 |
|-----------|------------|------|
| `InputSimulator` | `InputSimulator` | 主入口 |
| `KeyboardSimulator` | `KeyboardSimulator` | 键盘模拟 |
| `MouseSimulator` | `MouseSimulator` | 鼠标模拟 |
| `InputBuilder` | `InputBuilder` | 输入构建器 |
| `WindowsInputMessageDispatcher` | `dispatch_input()` | 输入分发 |
| `WindowsInputDeviceStateAdaptor` | `is_key_down()` 等 | 状态查询 |
| `User32.VK` | `VK` 枚举 | 虚拟键码 |
| `MouseButton` | `MouseButton` 枚举 | 鼠标按钮 |
| `ScriptApis.MouseApi` | `fischless_input.api` | 便捷鼠标 API |
| `ScriptApis.KeyboardApi` | `fischless_input.api` | 便捷键盘 API |

## 📄 License

MIT License
