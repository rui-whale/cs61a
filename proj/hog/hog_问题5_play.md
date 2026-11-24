# Hog 项目 问题 5：`play`（4 分）

## 任务

实现 `play` 函数，它模拟一整局《Hog》游戏。两名玩家轮流掷骰，直到其中一名玩家达到目标分数（`goal`）。函数返回两位玩家的最终得分。

## 函数签名与参数

```python
def play(strategy0, strategy1, update,
         score0=0, score1=0, dice=six_sided, goal=GOAL):
    """Simulate a game and return the final scores of both players, with
    Player 0's score first and Player 1's score second.

    E.g., play(always_roll_5, always_roll_5, sus_update) simulates a game in
    which both players always choose to roll 5 dice on every turn and the Sus
    Fuss rule is in effect.

    A strategy function, such as always_roll(5), takes the current player's
    score and the opponent's score, and returns the number of dice the current
    player chooses to roll.

    An update function, such as sus_update or simple_update, takes the number
    of dice to roll, the current player's score, the opponent's score, and the
    dice function used to simulate rolling dice. It returns the updated score
    of the current player after they take their turn.

    strategy0: The strategy for player0.
    strategy1: The strategy for player1.
    update:    The update function (used for both players).
    score0:    Starting score for Player 0
    score1:    Starting score for Player 1
    dice:      A function of zero arguments that simulates a dice roll.
    goal:      The game ends and someone wins when this score is reached.
    """
    who = 0  # Who is about to take a turn, 0 (first) or 1 (second)
    "*** YOUR CODE HERE ***"
```

## 实现要求

1. **决定掷骰数量**：调用当前玩家的策略函数（玩家 0 用 `strategy0`，玩家 1 用 `strategy1`）。策略函数接收"当前玩家得分"和"对手得分"，返回本回合要掷的骰子数。
   - 示例策略：`always_roll_5`
2. **更新分数**：调用 `update` 函数。它接收：掷骰数量、当前玩家得分、对手得分、骰子函数，返回当前玩家**更新后的总分**（不是得分增量）。
   - 示例更新函数：`simple_update`、`sus_update`
3. **游戏结束条件**：当某玩家在其回合中（应用完所有适用规则后）达到或超过 `goal` 时游戏结束。
4. **返回值**：`play` 返回两位玩家的最终总分，**玩家 0 的分数在前，玩家 1 的分数在后**。

## 重要提示

为了让用户界面正常工作，策略函数每回合**只能调用一次**：
- 只有轮到玩家 0 时才调用 `strategy0`
- 只有轮到玩家 1 时才调用 `strategy1`

## 示例调用

```python
play(always_roll_5, always_roll_5, simple_update)
# 双方每回合总是掷 5 个骰子，只用 Sow Sad 和 Boar Brawl 规则

play(always_roll_5, always_roll_5, sus_update)
# 双方每回合总是掷 5 个骰子，加上 Sus Fuss 规则（即所有规则）
```

## 提示

- 如果当前玩家是 `who`，则下一位玩家是 `1 - who`。
- 可在终端运行 `python3 hog_ui.py` 观察每回合发生的情况；也可以调用 `play(always_roll_5, always_roll_5, sus_update)` 打印过程。

## 测试命令

```bash
python -m pytest -k q05
```
