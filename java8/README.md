# Week 6: Dynamic Programming

`dp.py` is the Python version of `dp.js` from the slides and the only file to hand in. It contains the Task 1 code (slides 2–4), the four Task 2 functions (slides 6–9) and, at the end, the export line (slide 5).

```
python task1_trace.py                           # Task 1: the table's six calls, predicted vs real
python task2_check.py                           # Task 2: slide checks, edge cases, large inputs
python dp.py                                    # prints nothing, no error
python -c "import dp; print(len(dp.__all__))"   # 9
```

| File | Content |
|---|---|
| `dp.py` | the hand-in file |
| `task1_trace.py` | runs the table's calls in order, each after `resetCalls()`, in one run, and prints them next to the predictions |
| `task2_check.py` | 37 checks for Task 2 |

## Task 1: Trace

F(n) = max(cₙ + F(n−2), F(n−1)), F(0) = 0, F(1) = c₁. For `C = [5, 1, 2, 10, 6, 2]`:

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| cₙ | | 5 | 1 | 2 | 10 | 6 | 2 |
| F(n) | 0 | 5 | 5 | 7 | 15 | 15 | 17 |

The predicted columns were filled from the code on slides 2–4 before anything was run. All six match.

| Call | Predicted value | Predicted calls | Real value | Real calls |
|---|---|---|---|---|
| `coinRowRec(C)` | 17 | 25 | 17 | 25 |
| `coinRowRec(Array(20).fill(1))` | 10 | 21891 | 10 | 21891 |
| `coinRowMemo(C)` | 17 | 11 | 17 | 11 |
| `coinRowMemo2(C)` | 17 | — | 17 | — |
| `coinRowMemo2([1, 2, 3])` | 7 | — | 7 | — |
| `coinRowMemo([1, 2, 3])` | 4 | 5 | 4 | 5 |

- **`coinRowRec`**: every call with n ≥ 2 makes two more calls, so T(n) = 1 + T(n−1) + T(n−2) with T(0) = T(1) = 1. The number of calls depends only on n: 1, 1, 3, 5, 9, 15, **25** (n = 6), 41, 67, 109, 177, 287, 465, 753, 1219, 1973, 3193, 5167, 8361, 13529, **21891** (n = 20). This is 2·Fib(n+1) − 1, so it grows exponentially. For 20 ones the best is every other coin: **10**.
- **`coinRowMemo`**: each F(k), k = 2 … n, is computed once and makes 2 calls. Every other call returns the stored value. That gives 1 + 2(n−1) calls: **11** for n = 6, **5** for n = 3.
- **`coinRowMemo2(C)`**: this is the first call of `coinRowMemo2` in the run, so the shared memo is empty and the answer is right: **17**. Afterwards the memo holds F(0 … 6) of C: `{0: 0, 1: 5, 2: 5, 3: 7, 4: 15, 5: 15, 6: 17}`.
- **`coinRowMemo2([1, 2, 3])`**: F(3) is already in the shared memo, so the call returns **7**, which is F(3) of C, without looking at [1, 2, 3]. The right answer is 4.
- **`coinRowMemo([1, 2, 3])`**: a new memo is made for this call, so the answer is right: **4** (coins 1 and 3), in **5** calls.

A memo is valid only for the input it was built from. Python has a trap that causes the same bug: `def coinRowMemo(c, memo={})` would behave like `coinRowMemo2`, because Python creates a default value once, when `def` runs. JavaScript evaluates a default parameter again at every call.

## Task 2: Write

All four functions are bottom-up: they fill a table with loops and use no recursion. They only read `c`, `D` and `board` and build new tables, so the inputs are never changed.

### `coinRow(c)`

- `F[i]` is the largest value from the first i coins: `F[0] = 0`, `F[1] = c[0]`, `F[i] = max(c[i-1] + F[i-2], F[i-1])`.
- Walk back from i = n. Coin i was taken when `F[i] != F[i-1]`, because if it is not taken, F[i] is just F[i−1]. If it was taken, record `i - 1` and go to `i - 2`; otherwise go to `i - 1`. The indices come out from the end, so the list is reversed at the end.
- O(n) time and memory. 1,000,000 coins take about 0.2 s.

```python
coinRow(C)     # {'value': 17, 'picked': [0, 3, 5]}   coins 5, 10 and 2
coinRow([])    # {'value': 0, 'picked': []}
coinRow([7])   # {'value': 7, 'picked': [0]}
```

### `changeMaking(D, n)`

- `F[x]` is the fewest coins that pay x, or `Infinity` if x cannot be paid. `last[x]` is the coin that gave that minimum.
- For x = 1 … n and every d ≤ x in D: if `F[x-d] + 1 < F[x]`, store it and set `last[x] = d`.
- If `F[n]` is `Infinity`, return `None`. Otherwise follow `last` from n down to 0 (x → x − last[x]) and collect the coins.
- Taking the largest coin first is not always best: it would give 4 + 1 + 1 and 30 + 12 + 6, one coin more each time.
- O(n · |D|) time, O(n) memory. Amount 99,999 with the British coins takes about 0.06 s and gives 3335 coins.

```python
changeMaking([1, 3, 4], 6)                 # [3, 3]
changeMaking([1, 3, 6, 12, 24, 30], 48)    # [24, 24]   British coins in pence before 1971
changeMaking([5, 10], 3)                   # None
changeMaking([1, 3, 4], 0)                 # []
```

### `countWays(D, n)`

- `W[x]` is the number of ways to pay x with the coins used so far. `W[0] = 1`, because paying 0 with no coins is one way.
- Coins in the outer loop, amounts in the inner loop: `W[x] += W[x - d]` for x = d … n.
- The loop order matters. The coins are added one value at a time, so every way is built in only one order and counted once. With the loops swapped, 1 + 1 + 4, 1 + 4 + 1 and 4 + 1 + 1 would be three different ways, and `countWays([1, 3, 4], 6)` would give 9 instead of 4.
- O(n · |D|) time. `countWays(E, 99999)` takes about 0.06 s. Its answer has 23 digits and is exact, because Python integers have no size limit. A JavaScript number loses precision above 2⁵³ ≈ 9·10¹⁵.

```python
E = [1, 2, 5, 10, 20, 50, 100, 200]
countWays([1, 3, 4], 6)    # 4: 1+1+1+1+1+1, 1+1+1+3, 1+1+4, 3+3
countWays(E, 200)          # 73682: every way to make 2 euro from euro coins
countWays([5, 10], 3)      # 0
countWays(E, 0)            # 1
```

### `coinCollecting(board)`

- `F[i][j]` is the most coins on a path from the top-left to square (i, j). It stays `-Infinity` for `#` and for squares that cannot be reached.
- Row by row, left to right, skipping `#`: `F[i][j] = max(F[i-1][j], F[i][j-1]) + coin`. The start square is just `coin`.
- If the bottom-right is `-Infinity`, return `None`.
- Walk back from the bottom-right. If j = 0, or the square above has at least as many coins as the square on the left, the robot came down (`D`); otherwise it came from the left (`R`). Each letter goes in front of `path`, which ends with rows + columns − 2 letters.
- O(rows · columns). A 400 × 400 board takes about 0.04 s.

```python
B  = ['....o.', '.o.o..', '...o.o', '..o..o', 'o...o.']
B2 = ['....o.', '.o#o..', '..#o.o', '..o#.o', 'o...o.']
coinCollecting(B)               # {'max': 5, 'path': 'RDRRDRRDD'}
coinCollecting(B2)              # {'max': 4, 'path': 'RRRDDRRDD'}   never enters #
coinCollecting(['.#', '#.'])    # None
```

## From JavaScript to Python

| `dp.js` | `dp.py` | Note |
|---|---|---|
| `module.exports = { ... }` | `__all__ = [ ... ]` | the same 9 names, in the slide's order |
| `function coinRowRec(c, n = c.length)` | `def coinRowRec(c, n=None)`, then `if n is None: n = len(c)` | a Python default cannot use another parameter |
| `calls++` | `global calls`, then `calls += 1` | a function must say `global` to change a module-level variable |
| `new Map()`, `has`, `get`, `set` | `{}`, `in`, `memo[n]`, `memo[n] = v` | a dict is Python's hash table |
| `{ value, picked }`, `{ max, path }` | `{"value": ..., "picked": ...}`, `{"max": ..., "path": ...}` | returned as a dict |
| `Math.max`, `null`, `Infinity`, `-Infinity` | `max`, `None`, `float("inf")`, `float("-inf")` | |

## Checks

Besides the data of each slide, `task2_check.py` compares every function with an independent solution on random inputs:

| Function | Random inputs | Compared with |
|---|---|---|
| `coinRow` | 500 rows | `coinRowMemo`. `picked` must be ascending, without neighbours, and add up to `value` |
| `changeMaking` | 500 cases | the fewest coins, computed with the two loops swapped. The coins must come from D and add up to n |
| `countWays` | 300 cases | a brute force that tries how many of each coin |
| `coinCollecting` | 500 boards up to 5 × 5 | trying every path of D and R |

It also checks that no input is changed, that the large inputs (1,000,000 coins, amount 99,999, a 400 × 400 board) finish in under 2 seconds, that `__all__` has the 9 names in the slide's order, and that `python dp.py` prints nothing. All 37 checks pass.
