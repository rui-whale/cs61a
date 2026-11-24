# Hog 项目 问题 8：`make_averaged`（2 分）

## 任务

实现 `make_averaged`，这是一个高阶函数，接受 `func_to_average` 作为参数。

`make_averaged` 的返回值是一个**函数**，它接受与 `func_to_average` **相同的参数**。当传入具体参数调用它时，它会用这些相同的参数反复调用 `func_to_average` 共 `iterations` 次，并返回结果的平均值。

## 函数签名与 doctest

```python
def make_averaged(func_to_average, iterations=1000):
    """Return a function that returns the average value of func_to_average
    called iterations times.

    To implement this function, you will have to use *args syntax.

    >>> dice = make_test_dice(4, 2, 5, 1)
    >>> averaged_dice = make_averaged(roll_dice, 40)
    >>> averaged_dice(1, dice)  # The avg of 10 4's, 10 2's, 10 5's, and 10 1's
    3.0
    """

    "*** YOUR CODE HERE ***"
```

## Doctest 解读

- `averaged_dice = make_averaged(roll_dice, 40)`：把 `roll_dice` 平均化，采样 40 次。
- `averaged_dice(1, dice)`：注意这里的参数 `(1, dice)` 和 `roll_dice(1, dice)` 的参数完全相同——`make_averaged` 返回的函数接收与 `func_to_average` 相同的参数（想想为什么！）。
- 这些参数**不是**直接传给 `make_averaged`，而是传给**它返回的那个函数**。
- 本例中：掷一颗骰子视为一个样本（`roll_dice(1, dice)`）；`iterations` 设为 40，因此该采样重复 40 次，然后计算这 40 次调用的平均结果。
- `make_test_dice(4, 2, 5, 1)` 会循环返回 4, 2, 5, 1；40 次正好各出现 10 次，平均值 = (4+2+5+1)/4 = **3.0**。

## 重要提示：`*args` 语法

要实现这个函数，你需要使用一段新的 Python 语法：写一个接受**任意数量参数**的函数，然后用这些参数调用另一个函数。

- 定义函数时，可以不列出形式参数，而写成 `*args`，它代表所有传入该函数的参数。
- 调用另一个函数时，用 `f(*args)` 把这些参数传进去。

例如：

```python
>>> def printed(f):
...     def print_and_return(*args):
...         result = f(*args)
...         print('Result:', result)
...         return result
...     return print_and_return
>>> printed_pow = printed(pow)
>>> printed_pow(2, 8)  # *args represents the arguments (2, 8)
Result: 256
256
>>> printed_abs = printed(abs)
>>> printed_abs(-10)  # *args represents one argument (-10)
Result: 10
10
```

这里，`print_and_return` 可以通过 `*args` 接收任意数量的参数，并在函数内部用同样的参数调用另一个函数。

## 测试命令

```bash
python -m pytest -k q08
```
