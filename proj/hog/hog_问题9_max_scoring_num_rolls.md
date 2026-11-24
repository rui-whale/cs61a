# Hog 项目 问题 9：`max_scoring_num_rolls`（2 分）

## 任务

实现 `max_scoring_num_rolls`：使用一个面数固定的骰子做实验，确定掷骰次数（1 到 10）中哪一个能获得**最大的平均回合得分**。

**你的实现应该使用 `make_averaged` 和 `roll_dice`。**

## 规则

- 如果两个掷骰数的平均分**打平**，返回**更小的**那个数字。
  - 例如：如果 3 和 6 都达到相同的最高平均分，返回 3。
- 在动手之前，先阅读本题和上一题（问题 8）的 doctest，并解锁测试。

## 重要提示

为了通过所有测试，请确保测试掷骰次数是**从 1 开始、逐步增加到 10**，而不是从 10 到 1。

（原因：用"严格大于"更新最优值时，从 1 往上试能保证平局保留更小的数字。）

## 函数签名与 doctest

```python
def max_scoring_num_rolls(dice=six_sided, iterations=1000):
    """Return the number of dice (1 to 10) that gives the maximum average score for a turn.
    Assume that the dice always return positive outcomes.

    >>> dice = make_test_dice(1, 6)
    >>> max_scoring_num_rolls(dice)
    1
    """
    "*** YOUR CODE HERE ***"
```

## 思路提示

1. 先用 `make_averaged` 造一个"平均版"的掷骰函数（只需造一次）：
   `averaged_roll_dice = make_averaged(roll_dice, iterations)`
2. 对 `num = 1, 2, ..., 10` 逐个调用 `averaged_roll_dice(num, dice)`，得到平均分。
3. 维护 `best_num`（当前最优骰子数）和 `best_avg`（当前最高平均分），发现 `avg > best_avg` 时才更新（严格大于 → 平局保留更小的数）。
4. 返回 `best_num`。

## 测试命令

```bash
python -m pytest -k q09
```
