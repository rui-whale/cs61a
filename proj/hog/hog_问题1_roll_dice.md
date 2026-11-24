# Hog 项目 问题 1：`roll_dice`（2 分）

## 任务

在 `hog.py` 中实现 `roll_dice` 函数。

**参数：**

- `num_rolls`：一个正整数，表示掷骰子的次数。
- `dice`：一个函数，用于模拟掷一次骰子。

**返回值：** 本回合掷骰子所得分数，规则见下。

## 规则：Sow Sad（播种悲伤）

掷 `num_rolls` 次骰子：

- 如果**任何一次**掷出 1，则当前玩家本回合得分为 **1**（无论其他骰子点数是多少）。
- 否则，得分为所有掷出点数的**总和**。

## 示例

- **示例 1**：当前玩家掷 7 个骰子，其中有 5 个是 1 → 本回合得 **1** 分。
- **示例 2**：当前玩家掷 4 个骰子，全部是 3 → 没有发生 Sow Sad，本回合得 **12** 分。

## 实现要求

- 要获得单次掷骰结果，请调用 `dice()`。
- **即使中途发生了 Sow Sad，也必须在 `roll_dice` 的函数体内恰好调用 `dice()` 共 `num_rolls` 次。**
  这样才能正确模拟"一次性掷出所有骰子"（UI 和测试才能正常工作）。
- **不要使用列表、字符串或方括号。**

## 函数签名与默认参数

```python
def roll_dice(num_rolls, dice=six_sided):
    """Simulate rolling the DICE exactly NUM_ROLLS > 0 times. Return the sum of
    the outcomes unless any of the outcomes is 1. In that case, return 1.

    num_rolls:  The number of dice rolls that will be made.
    dice:       A function that simulates a single dice roll outcome.
    """
    "*** YOUR CODE HERE ***"
```

说明：

- `dice=six_sided` 表示该参数是**可选**的：如果调用时不给 `dice` 传值，就默认使用 `six_sided`（六面骰）。
- 如果想掷不同的骰子（比如测试用的骰子），必须显式把它传进去。

## 测试

在 `hog` 目录下运行：

```bash
python ok -q 01
```
