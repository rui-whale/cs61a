# CS61A Cats 项目笔记（fa26）

> 位置：`cs61a/proj/cats`
> 来源：https://cs61a.org/fa26/projects/cats/
> 用途：题目梳理、规则说明、易错点与参考写法

## 项目概览

- 名称：Computer Aided Typing Software（打字速度测量 + 自动更正 + 多人对战）
- 总分：20 分（19 分正确性 + 1 分 checkpoint 按时提交）；按期提前交还有 1 分 bonus
- **只能修改 `cats.py`**，其他文件一律不要动
- 提交：VS Code 命令面板运行 **Provenance: Prepare Submission Bundle**，把生成的 zip 交到 Gradescope；有搭档的话每人交自己打的那一份
- Checkpoint（Phase 1 & 2 做完）：`python -m pytest --score`
- 全部完成后：`python -m pytest` / `python -m pytest --score`
- 每题测试：先 `python -m pytest -k qNN --unlock` 解锁，再 `python -m pytest -k qNN`

题目分布：

| 题号 | 函数 | 分值 | 阶段 |
|---|---|---|---|
| 1 | `pick` | 1 | Phase 1 打字 |
| 2 | `about` | 1 | Phase 1 |
| 3 | `accuracy` | 2 | Phase 1 |
| 4 | `wpm` | 1 | Phase 1 |
| 5 | `autocorrect` | 2 | Phase 2 自动更正 |
| 6 | `furry_fixes` | 3 | Phase 2 |
| 7 | `minimum_mewtations` | 3 | Phase 2 |
| 8 | `report_progress` | 2 | Phase 3 多人 |
| 9 | `time_per_word` | 1 | Phase 3 |
| 10 | `fastest_words` | 3 | Phase 3 |
| EC | `memo_diff` | 0（可选挑战） | Phase 4 效率 |

---

## 问题 1（1 分）：pick

### 题目

实现 `pick(passages, select, k)`：从候选段落中选出用户要打的那一段。

- `passages`：候选段落列表（字符串）；
- `select`：判断函数，接收一个段落，符合条件返回 `True`，否则 `False`；
- `k`：非负整数，表示"第 k 个符合条件的段落"（从 0 开始）。

返回 `passages` 中**第 k 个**让 `select` 返回 `True` 的段落。如果符合条件的段落不足 k+1 个，返回空字符串 `''`。

### 规则

1. 只数 `select` 返回 `True` 的段落，其他的跳过；
2. `k` 从 0 开始：`k=0` 表示第一个符合条件的；
3. 符合条件的数量不够时返回 `''`（不是报错）。

### 测试

```bash
python -m pytest -k q01 --unlock
python -m pytest -k q01
```

### Doctest 用例与预期

```python
>>> from cats import pick
>>> ps = ['short', 'really long', 'tiny']
>>> s = lambda p: len(p) <= 5
>>> pick(ps, s, 0) # 记得给字符串加引号！
'short'
>>> pick(ps, s, 1)
'tiny'
>>> pick(ps, s, 2)
''
```

| 调用 | 预期 | 原因 |
|---|---|---|
| `pick(ps, s, 0)` | `'short'` | 第一个长度 ≤ 5 的段落 |
| `pick(ps, s, 1)` | `'tiny'` | 第二个符合的（'really long' 被跳过） |
| `pick(ps, s, 2)` | `''` | 符合的只有 2 个，凑不到第 3 个 |

### 参考写法

```python
def pick(passages, select, k):
    count = 0
    for p in passages:
        if select(p):
            if count == k:
                return p
            count += 1
    return ''
```

### 易错点

- 用 `return` 而不是 `print`（测试检查返回值）。
- 数到第 k 个就返回，不要数完再回头找。

---

## 问题 2（1 分）：about

### 题目

实现函数 `about(keywords)`：

- 参数：`keywords`，一个关键词（单词）列表。
- 返回：**一个函数**。该函数接收一段 `passage`（文章片段），检查 `passage` 中是否包含 `keywords` 里的任意单词。
- 返回值：找到任意一个关键词返回 `True`，否则返回 `False`。

```python
def about(keywords):
    def checker(passage):
        ...
    return checker
```

### 用途

返回的函数可以传给 `select` / `pick` 作为参数，用来按"文章是否包含指定关键词"筛选文章。后续开发打字测试时会用到。

### 比较规则（3 条）

1. **忽略大小写**：大写和小写字母视为等价（`DOGS` = `dogs`）。
2. **忽略标点**：比较前先去掉文章中的标点符号。
3. **完全匹配，不做子串匹配**：文章里的 `dogs` 不能匹配关键词 `dog`；`AdogsPassage` 也不含 `dogs`。

### 提示

使用 `split`、`lower`，以及 `utils.py` 里的 `remove_punctuation`。

### 测试

```bash
python -m pytest -k q02 --unlock
```

### Doctest 用例与预期

```python
>>> from cats import about
>>> from cats import pick
>>> dogs = about(['dogs', 'hounds'])

>>> dogs('A passage about cats.')
False
>>> dogs('A passage about dogs.')
True
>>> dogs('Release the Hounds!')
True
>>> dogs('"DOGS" stands for Department Of Geophysical Science.')
True
>>> dogs('Do gs and ho unds don\'t count')
False
>>> dogs("AdogsPassage")
False
```

| 调用 | 预期 | 原因 |
|---|---|---|
| `'A passage about cats.'` | `False` | 没有 dogs / hounds |
| `'A passage about dogs.'` | `True` | 独立单词 dogs |
| `'Release the Hounds!'` | `True` | 去标点 + 小写后得到 hounds |
| `'"DOGS" stands for ...'` | `True` | 引号去掉，DOGS → dogs |
| `'Do gs and ho unds don't count'` | `False` | gs / unds 都不是完整单词匹配 |
| `'AdogsPassage'` | `False` | 单个单词，不检查子串 |

### 解法思路

1. 把 `passage` 用 `remove_punctuation` 去掉标点；
2. 用 `lower()` 统一转小写；
3. 用 `split()` 切成单词列表；
4. 判断 `keywords` 里是否有任意一个词出现在这个列表里。

### 参考写法

```python
def about(keywords):
    assert all([lower(x) == x for x in keywords]), "keywords should be lowercase."

    def helper(passage):
        words = remove_punctuation(passage).lower().split()
        return any(word in words for word in keywords)
    return helper
```

### 易错点

- **不要手动维护下标**：`while x != keywords[length]: length += 1` 会下标越界（`IndexError`）。判断"在不在列表里"直接用 `x in keywords`。
- **不要保存会变化的共享状态**：把 `length` 之类的变量定义在 `helper` 外面，多次调用会互相污染。
- **`pick` 要用 `return` 而不是 `print`**：测试检查的是返回值，`print` 完函数返回的仍是 `None`。

### pick 的参考写法（与 about 配合使用）

```python
def pick(passages, select, k):
    count = 0
    for p in passages:
        if select(p):
            if count == k:
                return p
            count += 1
    return ''
```

---

## 问题 3（2 分）：accuracy

### 通俗描述

把你打的（`typed`）和目标段落（`source`）都按空格切成一个个词，从第一个词开始一对一"点名"，返回打对了的词占已输入词的百分比。

### 规则

1. **什么算一个词**：只按空白分隔，标点粘在词上不拆开——`dog;` 是一个词，`Dog!` 和 `Dog.` 是两个不同的词；大小写也敏感（`cute` ≠ `Cute`）。
2. **什么算对**：必须同一位置对应——typed 第 1 个词只能和 source 第 1 个词比，第 2 个和第 2 个比……
3. **百分比**：打对的词数 ÷ **typed 的词数** × 100。分母是 typed 的词数，所以多打的词会拉低分数。
4. **特殊情况**：
   - typed 比 source 短，但打的每个词都对应 → `100.0`；
   - typed 比 source 长：多打的词全是错的；
   - typed 和 source 都为空 → `100.0`；
   - 只有一方为空 → `0.0`。

### 测试

```bash
python -m pytest -k q03 --unlock
```

### 例子对照

| typed | source | 逐位比较 | 结果 |
|---|---|---|---|
| `Cute Dog!` | `Cute Dog.` | Cute ✓，Dog! ✗（标点不同） | 1/2 = `50.0` |
| `A Cute Dog!` | `Cute Dog.` | A ✗，Cute ✗（位置错了） | 0/3 = `0.0` |
| `cute Dog.` | `Cute Dog.` | cute ✗（大小写），Dog. ✓ | 1/2 = `50.0` |
| `Cute Dog. I say!` | `Cute Dog.` | 前两个对上，多打的 `I say!` 全错 | 2/4 = `50.0` |
| `Cute` | `Cute Dog.` | 打了一个且对，短不要紧 | 1/1 = `100.0` |
| `''` | `Cute Dog.` | 啥都没打 | `0.0` |
| `''` | `''` | 都空 | `100.0` |

### 易错点

- `A Cute Dog!` 里的 `Cute` 虽然也出现在 source 里，但它在 typed 里是第 2 个词、在 source 里是第 1 个词，位置对不上就不算——**"出现过"不等于"对"**。
- 两个空串的边界情况要单独处理，否则会除以 0。

---

## 问题 4（1 分）：wpm

### 题目

实现 `wpm(typed, elapsed)`：给定打出的字符串 `typed` 和用时 `elapsed`（秒），计算每分钟字数（words per minute，打字速度的度量）。

注意：名字虽然叫"每分钟字数"，但**不是**按输入了多少个单词算，而是按**每 5 个字符算 1 个"词"**，这样打字测试不会被单词长短影响。

公式：

1. 把 `typed` 的总字符数（含空格）除以 5，得到"词数"；
2. 再用经过的时间（换算成分钟）计算每分钟词数。

### 例子

`"I am glad!"` 共 10 个字符（引号不算），10 / 5 = 2 个词。若用 30 秒（0.5 分钟）打完，速度 = 2 / 0.5 = **4 词/分钟**。

### 测试

```bash
python -m pytest -k q04 --unlock   # 第一次要带 --unlock
python -m pytest -k q04            # 之后直接跑
```

### Doctest 用例与预期

```python
>>> wpm('hello friend hello buddy hell

```bash
python cats.py -t cats kittens
```

### 玩一玩：图形界面

```bash
python cats_gui.py
```

关闭浏览器标签页后，可能需要在终端按 `Ctrl+C`（macOS 是 `Cmd+C`）才能退出 GUI。

---

## 问题 5（2 分）：autocorrect

### 背景

网页 GUI 里有一个"启用自动更正"选项，但目前没有作用。自动更正的行为是：用户按空格键时，如果刚打的最后一个词不在字典里、但和某个字典词很接近，就用那个相似词替换用户打的内容。

### 题目

实现 `autocorrect(typed_word, word_list, diff_function, limit)`：

- `typed_word`：用户打出的词（可能有拼写错误）；
- `word_list`：字典（候选词列表）；
- `diff_function`：差异函数，判断两个词有多接近；
- `limit`：允许自动纠正的最大差异阈值。

目标：返回 `word_list` 中最接近 `typed_word` 的词（接近程度由 `diff_function` 决定）。

### 规则

1. 如果 `typed_word` **本身就在** `word_list` 里，直接返回它。
2. 否则，返回 `diff_function` 算出的**差异最小**的那个词。
3. 如果最小差异 **大于 `limit`**（错得太离谱），就返回 `typed_word` 原词，不纠正。
4. 如果多个词并列差异最小，返回**在 `word_list` 中下标最小**（最早出现）的那个。
5. 假设 `typed_word` 和 `word_list` 里的词都是小写、不含标点。

### diff_function 的约定

三个参数：`(typed_word, 候选词, limit)`；返回一个数字，越小表示越接近。

```python
>>> def length_diff(w1, w2, limit):
...     return min(limit + 1, abs(len(w2) - len(w1)))
>>> length_diff('mellow', 'cello', 10)
1
>>> length_diff('hippo', 'hippopotamus', 5)
6
```

注：有些测试用三元运算符写 lambda，例如 `first_diff = lambda w1, w2, limit: 1 if w1[0] != w2[0] else 0`（首字母不同返回 1，相同返回 0）。

### 实现提示

可选用带 `key` 参数的 `max` / `min` 写出一行解法：`key` 接收一个单参数函数。例如 `max([-7, 2, -1], key=abs)` 返回 `-7`，因为 `abs(-7)` 最大。

### 测试

```bash
python -m pytest -k q05 --unlock   # 第一次要带 --unlock
python -m pytest -k q05            # 之后直接跑
```

### Doctest 用例与预期

```python
>>> ten_diff = lambda w1, w2, limit: 10 # Always returns 10
>>> autocorrect("hwllo", ["butter", "hello", "potato"], ten_diff, 20)
'butter'
>>> first_diff = lambda w1, w2, limit: (1 if w1[0] != w2[0] else 0) # Checks for matching first char
>>> autocorrect("tosting", ["testing", "asking", "fasting"], first_diff, 10)
'testing'
```

| 调用 | 预期 | 原因 |
|---|---|---|
| `autocorrect("hwllo", ["butter", "hello", "potato"], ten_diff, 20)` | `'butter'` | `ten_diff` 对所有词都返回 10，并列最小 → 取最早的 `butter`；10 ≤ 20 所以纠正 |
| `autocorrect("tosting", ["testing", "asking", "fasting"], first_diff, 10)` | `'testing'` | testing 首字母相同（差异 0）最小；0 ≤ 10 所以纠正 |

### 易错点

- **先检查原词**：`typed_word` 已经在字典里时直接返回，不要再走后面的比较流程。
- **并列取最早**：循环手写比较时要用严格小于（`<`）才更新最优词，用 `<=` 会把并列时更早的词覆盖掉；用 `min(..., key=...)` 则天然返回第一个最小的。
- **`limit` 是传给 `diff_function` 的第三个参数**，不能漏传（有些差异函数靠它剪枝）。
- 阈值判断用的是**最小差异**和 `limit` 比，不是随便某个词的差异。

---

## 问题 6（3 分）：furry_fixes

### 题目

实现 `furry_fixes(typed, source, limit)`：一个给 `autocorrect` 用的差异函数。

- 先数出把 `typed` 变成 `source` 需要**替换**多少个字母（逐位比较前 `min(len(typed), len(source))` 个字符，位置不同就记一处）；
- 再加上两者的**长度差**；
- 返回"替换数 + 长度差"。

### 参数

- `typed`：起始词（用户打的）；
- `source`：目标词（字典里的）；
- `limit`：允许的变化字符数上界（用于提前停止递归）。

### 规则

1. 差异 = 逐位不同的字符数 + 长度差。
2. 一旦差异**超过 `limit`**，立即停止递归，返回一个大于 `limit` 的数（常见做法是返回 `limit + 1`）。
3. **不能用 `while` / `for` / 列表推导**（解锁测试会检查），只能用递归。
4. 测试还会检查递归调用次数：达到 `limit` 后不能继续无谓递归（例如 `limit=3` 时调用帧数要少于 12）。

### 测试

```bash
python -m pytest -k q06 --unlock   # 第一次要带 --unlock
python -m pytest -k q06            # 之后直接跑
```

### Doctest 用例与预期

```python
>>> big_limit = 10
>>> furry_fixes("nice", "rice", big_limit)    # Substitute: n -> r
1
>>> furry_fixes("range", "rungs", big_limit)  # Substitute: a -> u, e -> s
2
>>> furry_fixes("pill", "pillage", big_limit) # 不用替换，只差长度 3
3
>>> furry_fixes("roses", "arose", big_limit)  # 5 处替换
5
>>> furry_fixes("rose", "hello", big_limit)   # 4 处替换 + 长度差 1
5
>>> furry_fixes("baste", "bastion", 0) > 0
True
>>> furry_fixes("awesome", "awesome", 0)
0
```

| 调用 | 预期 | 原因 |
|---|---|---|
| `furry_fixes("nice", "rice", 10)` | `1` | 只有 n→r 一处不同 |
| `furry_fixes("range", "rungs", 10)` | `2` | a→u、e→s 两处 |
| `furry_fixes("pill", "pillage", 10)` | `3` | 前 4 位全同，长度差 3 |
| `furry_fixes("roses", "arose", 10)` | `5` | 每一位都不同 |
| `furry_fixes("rose", "hello", 10)` | `5` | 4 处替换 + 长度差 1 |
| `furry_fixes("goodbye", "good", 10)` | `3` | 0 处替换 + 长度差 3 |
| `furry_fixes("worry", "word", 10)` | `2` | r→d 一处 + 长度差 1 |
| `furry_fixes("baste", "bastion", 0)` | `> 0`（True） | 真实差异 3 超过 limit 0，提前返回大于 0 的数 |
| `furry_fixes("awesome", "awesome", 0)` | `0` | 完全相同 |

### 和 autocorrect 配合（解锁测试里的例子）

```python
>>> small_words_list = ["spell", "nest", "test", "pest", "best", "bird", "wired",
...                     "abstraction", "abstract", "peeling", "gestate", "west",
...                     "spelling", "bastion"]
>>> autocorrect("speling", small_words_list, furry_fixes, 10)
'peeling'
>>> autocorrect("abstrction", small_words_list, furry_fixes, 10)
'abstract'
>>> autocorrect("wird", small_words_list, furry_fixes, 10)
'bird'
>>> autocorrect("gest", small_words_list, furry_fixes, 10)
'nest'
```

注意 `'gest'` 那个：`nest` 和 `test` 的差异并列最小（都是 1），按规则返回出现更早的 `nest`。

### 易错点

- **长度差也要算进总数**，不是只数替换。
- **超限要提前停**：递归时把"已累计的差异"往下传，一旦超过 `limit` 就直接返回 `limit + 1`（或任意大于 `limit` 的值），不要再往下算。
- **禁止循环和列表推导**，只能用递归。
- 逐位比较的长度是 `min(len(typed), len(source))`，多出来的部分体现在长度差里。

---

## 问题 7（3 分）：minimum_mewtations

### 题目

实现 `minimum_mewtations(typed, source, limit)`：返回把 `typed` 变成 `source` 所需的**最少编辑次数**（编辑距离）。

三种编辑操作，每次使差异 +1：

1. **加**一个字母：`"itten"` → `"kitten"`（加 k）；
2. **删**一个字母：`"scat"` → `"cat"`（删 s）；
3. **替换**一个字母：`"zaguar"` → `"jaguar"`（z→j）。

`cats.py` 里给了模板，可以改也可以删。

### 规则

1. 每次编辑差异 +1，要求**最少**总次数。
2. 差异**大于 `limit`** 时，返回任意大于 `limit` 的数（如 `limit + 1`），并**立即停止递归**（测试会数函数调用次数，超限还继续算会挂）。
3. **不许使用任何辅助函数**（否则解锁测试可能失败）。
4. 记得删掉模板里的 `assert False, 'Remove this line'`。
5. 提示：有一个递归分支与 `furry_fixes` 类似，但"加 / 删 / 替换"三种情况要各写分支再取最小。

### 测试

```bash
python -m pytest -k q07 --unlock
python -m pytest -k q07
```

### Doctest 用例与预期

```python
>>> big_limit = 10
>>> minimum_mewtations("cats", "scat", big_limit)       # cats -> scats -> scat
2
>>> minimum_mewtations("purng", "purring", big_limit)   # purng -> purrng -> purring
2
>>> minimum_mewtations("ckiteus", "kittens", big_limit) # ckiteus -> kiteus -> kitteus -> kittens
3
```

解锁示例（已填答案）：

```python
>>> minimum_mewtations("wind", "wind", big_limit)
0
>>> minimum_mewtations("wird", "wiry", big_limit)
1
>>> minimum_mewtations("wird", "bird", big_limit)
1
>>> minimum_mewtations("wird", "wires", big_limit)
2esting
2
>>> minimum_mewtations("rlogcul", "logical", big_limit) # rlogcul -> logcul -> logicul -> logical
3
>>> minimum_mewtations("", "", big_limit)
0
>>> minimum_mewtations("wird", "bwird", big_limit)
1
>>> minimum_mewtations("speling", "spellings", big_limit)
2
>>> minimum_mewtations("hash", "ash", big_limit)
1
>>> minimum_mewtations("ash", "hash", big_limit)
1
>>> minimum_mewtations("roses", "arose", big_limit)     # roses -> aroses -> arose
2
>>> minimum_mewtations("tesng", "testing", big_limit)   # tesng -> testng -> t
```

| typed | source | 预期 | 最少编辑的过程 |
|---|---|---|---|
| `wind` | `wind` | `0` | 完全相同 |
| `wird` | `wiry` | `1` | d→y |
| `wird` | `bird` | `1` | w→b |
| `wird` | `wires` | `2` | 补一个字母 + d→s |
| `wird` | `bwird` | `1` | 开头加 b |
| `speling` | `spellings` | `2` | 加 l、末尾加 s |
| `hash` | `ash` | `1` | 删开头的 h |
| `ash` | `hash` | `1` | 开头加 h |
| `roses` | `arose` | `2` | 前加 a、删末尾 s |
| `tesng` | `testing` | `2` | 补 t、补 i |
| `rlogcul` | `logical` | `3` | 删 r、补 i、u→a |
| `''` | `''` | `0` | 空对空不用改 |

### 易错点

- **三种操作都要考虑**（加、删、替换），漏一种就会算出偏大的值。
- 超限立即返回 `limit + 1`，不要再往下递归。
- 不许写辅助函数，全部逻辑都在 `minimum_mewtations` 里。
- base case 要写全（空串、超限、首字符相同等）。
- 想拿 EC 的话 base case 要**足够紧致**，能一眼判断"不可能 ≤ limit"就提前返回。

---

## 问题 8（2 分）：report_progress

### 题目

实现 `report_progress(typed, source, user_id, upload)`：用户每打完一个词都会调用它，负责把进度上传到多人服务器。

- `typed`：到目前为止打出的词列表；
- `source`：源文本的词列表；
- `user_id`：用户 id；
- `upload`：上传函数，接收一个字典。

`typed` 的词数永远不会多于 `source`。

进度 = **从头开始连续打对的词数**（一遇到错的词就停）÷ `source` 的总词数。

### 要做的事

1. 调用 `upload({'id': user_id, 'progress': 进度})`；
2. 返回这个进度。

### 测试

```bash
python -m pytest -k q08 --unlock
python -m pytest -k q08
```

### Doctest 用例与预期

```python
>>> from cats import report_progress
>>> print_progress = lambda d: print('ID:', d['id'], 'Progress:', d['progress'])
>>> typed = ['I', 'have', 'begun']
>>> source = ['I', 'have', 'begun', 'to', 'type']
>>> print_progress({'id': 1, 'progress': 0.6})
ID: 1 Progress: 0.6
>>> report_progress(typed, source, 1, print_progress) # upload 会打印一行
ID: 1 Progress: 0.6
0.6
>>> report_progress(['I', 'begun'], source, 2, print_progress)
ID: 2 Progress: 0.2
0.2
>>> report_progress(['I', 'hve', 'begun', 'to', 'type'], source, 3, print_progress)
ID: 3 Progress: 0.2
0.2
```

| typed | 连续对上的前缀 | 进度 |
|---|---|---|
| `['I', 'have', 'begun']` | 3 个全对（后面还没打） | 3/5 = 0.6 |
| `['I', 'begun']` | 只有 `'I'`（第 2 个就错） | 1/5 = 0.2 |
| `['I', 'hve', 'begun', 'to', 'type']` | 只有 `'I'`（`'hve'` 错，后面一律不算） | 1/5 = 0.2 |

### 易错点

- 遇到第一个不匹配的词就**停止计数**，后面即使打对也不算。
- 分母是 `len(source)`，不是 `len(typed)`。
- 别忘了调用 `upload`，也别忘记 `return` 进度。

---

## 问题 9（1 分）：time_per_word

### 题目

实现 `time_per_word(words, player_timestamps)`，返回：

```python
{'words': words, 'times': times}
```

`player_timestamps` 里每个玩家的时间戳列表是**累计**的：第一个数是开始时间，之后依次是打完每个词的时间。`times[i][j]` 表示玩家 i 打 `words[j]` 用了多久，即**相邻时间戳之差**。时间戳一定递增。

### 例子
0
`player_timestamps = [[1, 3, 5], [2, 5, 6]]` → `times = [[2, 2], [3, 1]]`。
玩家 0：3-1、5-3；玩家 1：5-2、6-5。

### 测试

```bash
python -m pytest -k q09 --unlock
python -m pytest -k q09
```

### Doctest 用例与预期

```python
>>> from cats import time_per_word
>>> p = [[1, 4, 6, 7], [0, 4, 6, 9]]
>>> words_and_times = time_per_word(['This', 'is', 'fun'], p)
>>> words_and_times['words']
['This', 'is', 'fun']
>>> words_and_times['times']
[[3, 2, 1], [4, 2, 3]]
>>> p = [[0, 2, 3], [2, 4, 7]]
>>> words_and_times = time_per_word(['hello', 'world'], p)
>>> words_and_times['words']
['hello', 'world']
>>> words_and_times['times']
[[2, 1], [2, 3]]
>>> words_and_times['times'][0][1]
1
```

| 玩家时间戳 | 每个词的用时 |
|---|---|
| `[1, 4, 6, 7]` | `[3, 2, 1]`（4-1、6-4、7-6） |
| `[0, 4, 6, 9]` | `[4, 2, 3]` |
| `[0, 2, 3]` | `[2, 1]` |
| `[2, 4, 7]` | `[2, 3]` |

### 易错点

- 每个词的用时是**相邻两个时间戳的差**，不是从开始到现在的总时长。
- 玩家数量不固定，别写死成两个。

---

## 问题 10（3 分）：fastest_words

### 题目

实现 `fastest_words(words_and_times)`：比赛结束后，找出每个词是谁打得最快的。

- 输入：`time_per_word` 返回的字典；
- 返回：一个列表的列表，第 i 个内层列表是玩家 i 打得比所有人都快的词；
- **并列时下标最小的玩家算最快**；
- 用提供的 `get_time(times, player_num, word_index)` 取时间；
- **不要修改**输入的玩家时间列表；玩家数量不固定。

### 测试

```bash
python -m pytest -k q10 --unlock
python -m pytest -k q10
```

### Doctest 用例与预期

```python
>>> from cats import fastest_words, get_time
>>> p0 = [2, 2, 3]
>>> p1 = [6, 1, 2]
>>> get_time([p0, p1], 0, 1)
2
>>> fastest_words({'words': ['What', 'great', 'luck'], 'times': [p0, p1]})
[['What'], ['great', 'luck']]
>>> p0 = [2, 2, 3]
>>> p1 = [6, 1, 3]
>>> fastest_words({'words': ['What', 'great', 'luck'], 'times': [p0, p1]}) # 平局选下标小的
[['What', 'luck'], ['great']]
>>> p2 = [4, 3, 1]
>>> fastest_words({'words': ['What', 'great', 'luck'], 'times': [p0, p1, p2]})
[['What'], ['great'], ['luck']]
```

| 词 | 各玩家用时 | 最快 |
|---|---|---|
| `'What'` | p0=2，p1=6 | p0 |
| `'great'` | p0=2，p1=1 | p1 |
| `'luck'` | p0=3，p1=2 | p1（并列时看下标） |

### 易错点

- 平局判给**下标小**的玩家。
- 不要 `sort()` 或改写输入列表——有测试专门检查 `p0`、`p1` 没被改动。
- 结果按玩家分组：第 i 个内层列表只放玩家 i 赢的词，词的顺序保持原样。

---

## 可选：Final Diff 扩展（0 分）

可以自己设计更聪明的差异函数 `final_diff`（写好后删掉函数里的 `assert False`）：

- 考虑哪些增删更常见（比如连续两个相同字母漏掉一个）；
- 相邻字母调换位置算 1 次而不是 2 次；
- 考虑常见拼写错误；
- 键盘上相近的字母更容易互相打错。

在 `cats.py` 里改 `FINAL_DIFF_LIMIT` 设置阈值，用 `python score.py` 看在你提供的数据集上的成功率。

---

## 可选：问题 EC（0 分）：memo_diff 记忆化

### 目标

`memo`（已提供）是通用记忆化装饰器。实现 `memo_diff(diff_function)`，返回 `memoized(typed, source, limit)`：

- 第一次见到 `(typed, source)`：用 `diff_function` 算出差异，缓存成 `(value, limit)` 元组；
- 再次见到同一对：如果传入的 `limit` **小于等于**缓存时的 limit，直接返回缓存值；否则重算、重新缓存并返回。

最后：

1. 用 `@memo` 装饰 `autocorrect`；
2. 用 `@memo_diff` 装饰 `minimum_mewtations`。

### 为什么 limit 要这样处理

limit 越大信息越全：高 limit 算出的值可信，低 limit 算出的只是近似值（超过就返回 limit+1）。所以"高 limit 的缓存能回答低 limit 的调用，反之不行"。

### 解锁示例

```python
>>> def my_decorator(func):
...   def wrapper():
...       print("Say Hello")
...       func()
...       print("Say Goodbye")
...   return wrapper
>>> @my_decorator
... def say_hello():
...     print("Hello World")
>>> say_hello()
Say Hello
Hello World
Say Goodbye
>>> def magic_decorator(func):
...   def wrapper(x):
...     return func(x * 2)
...   return wrapper
>>> @magic_decorator
... def myfunc(x):
...   return x * 3
>>> print(myfunc(4))
24
```

### 测试

```bash
python -m pytest -k qEC --unlock
python -m pytest -k qEC
```

### 易错点

- 缓存键用**元组** `(typed, source)`（不可变），不要用列表。
- 只有 `limit <= 缓存的 limit` 才能用缓存值。
- 如果 EC 的调用次数测试失败，多半是问题 7 的 base case 不够紧致，需要提前剪枝。
- EC 是可选题，先保证前面所有题全过再碰它。
