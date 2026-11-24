# Hog 项目 问题 3：`take_turn`（2 分）

## 任务

实现 `take_turn` 函数，返回当前玩家本回合掷骰所得的分数。

**你的实现应该调用 `roll_dice` 和 `boar_brawl` 函数，而不是重复它们的实现。**

## 函数签名与参数

```python
def take_turn(num_rolls, player_score, opponent_score, dice=six_sided):
    """Simulate a turn rolling NUM_ROLLS dice, which may be 0 if the player is
    choosing to roll no dice. The turn ends immediately if the current player
    rolls a 1. Return the points scored for the turn by the current player.

    num_rolls:       The number of dice rolls that will be made.
    player_score:    The total score of the current player.
    opponent_score:  The total score of the other player.
    dice:            A function that simulates a single dice roll outcome.
    """
    "*** YOUR CODE HERE ***"
```

参数说明：

- `num_rolls`：本回合掷骰子的次数（可以为 0，表示选择不掷骰子）。
- `player_score`：当前玩家的总分。
- `opponent_score`：对手的总分。
- `dice`：模拟单次掷骰的函数，默认使用 `six_sided`（六面骰）。

## 测试用例（填空）

```python
>>> from hog import *
>>> take_turn(2, 7, 27, make_test_dice(4, 5, 1))
______


>>> take_turn(3, 15, 9, make_test_dice(4, 6, 1))
______


>>> take_turn(0, 12, 41)  # what happens when you roll 0 dice?
______
```

## 测试命令

```bash
python -m pytest -k q03 --unlock
```
