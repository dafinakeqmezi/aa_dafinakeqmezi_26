# Week 6 - Task 2: Write (checks against the slides' expected results)

import itertools
import os
import random
import subprocess
import sys
import time

import dp
from dp import C, coinRowMemo, coinRow, changeMaking, countWays, coinCollecting

INFINITY = float("inf")


def check(call, real, expected):
    ok = "yes" if real == expected else "NO"
    if len(str(expected)) > 15:
        print(f"{call:<52}{ok}\n  expected {expected}\n  real     {real}")
    else:
        print(f"{call:<52}{str(expected):<16}{str(real):<16}{ok}")


def timed(f, *args):
    start = time.perf_counter()
    result = f(*args)
    return result, time.perf_counter() - start


def validPick(c, result):
    # picked: 0-based, ascending, no two neighbours, adding up to value
    p = result["picked"]
    apart = all(p[k + 1] - p[k] >= 2 for k in range(len(p) - 1))
    inside = all(0 <= i < len(c) for i in p)
    return apart and inside and sum(c[i] for i in p) == result["value"]


def bestValue(c):
    # independent check of the value: the same recurrence with two variables
    before, last = 0, 0  # F(i-2), F(i-1)
    for x in c:
        before, last = last, max(last, before + x)
    return last


def fewestCoins(D, n):
    # independent check of the count: coins in the outer loop instead of amounts
    best = [0] + [INFINITY] * n
    for d in D:
        for x in range(d, n + 1):
            if best[x - d] + 1 < best[x]:
                best[x] = best[x - d] + 1
    return best[n]


def waysByHand(D, n):
    # independent check: choose how many of each coin (only for small n)
    def count(k, rest):
        if k == len(D):
            return 1 if rest == 0 else 0
        return sum(count(k + 1, rest - j * D[k]) for j in range(rest // D[k] + 1))
    return count(0, n)


def countOrdered(D, n):
    # the loops the other way round: amounts outer, coins inner
    W = [1] + [0] * n
    for x in range(1, n + 1):
        for d in D:
            if d <= x:
                W[x] += W[x - d]
    return W[n]


def walk(board, path):
    # follow the path from the top-left square: the coins it collects,
    # or None if it leaves the board, enters # or does not end bottom-right
    rows, cols = len(board), len(board[0])
    if board[0][0] == "#":
        return None
    i = j = 0
    coins = int(board[0][0] == "o")
    for step in path:
        if step == "D":
            i += 1
        elif step == "R":
            j += 1
        else:
            return None
        if i >= rows or j >= cols or board[i][j] == "#":
            return None
        coins += int(board[i][j] == "o")
    return coins if (i, j) == (rows - 1, cols - 1) else None


def mostCoinsByHand(board):
    # independent check: try every path of D and R (only for small boards)
    rows, cols = len(board), len(board[0])
    steps = rows + cols - 2
    best = None
    for downs in itertools.combinations(range(steps), rows - 1):
        path = "".join("D" if k in downs else "R" for k in range(steps))
        coins = walk(board, path)
        if coins is not None and (best is None or coins > best):
            best = coins
    return best


def mostCoins(board):
    # independent check for big boards: the same recurrence, column by column
    rows, cols = len(board), len(board[0])
    NEG = float("-inf")
    G = [[NEG] * cols for _ in range(rows)]
    for j in range(cols):
        for i in range(rows):
            if board[i][j] == "#":
                continue
            coin = int(board[i][j] == "o")
            if i == 0 and j == 0:
                G[i][j] = coin
            else:
                G[i][j] = max(G[i - 1][j] if i else NEG, G[i][j - 1] if j else NEG) + coin
    return None if G[-1][-1] == NEG else G[-1][-1]


def validCollect(board, result, most):
    # path: rows + columns - 2 letters, a legal walk that collects max = the most possible
    if result is None:
        return most is None
    rows, cols = len(board), len(board[0])
    path = result["path"]
    return len(path) == rows + cols - 2 and walk(board, path) == result["max"] == most


def validChange(D, n, coins):
    # every coin from D, adding up to n, as few as possible (None when impossible)
    fewest = fewestCoins(D, n)
    if coins is None:
        return fewest == INFINITY
    return all(d in D for d in coins) and sum(coins) == n and len(coins) == fewest


if __name__ == "__main__":
    print(f"{'call':<52}{'expected':<16}{'real':<16}match")

    # coinRow (slide 6)
    before = list(C)
    check("coinRow(C)", coinRow(C), {"value": 17, "picked": [0, 3, 5]})
    check("coinRow([])", coinRow([]), {"value": 0, "picked": []})
    check("coinRow([7])", coinRow([7]), {"value": 7, "picked": [0]})
    check("C unchanged", C == before, True)

    random.seed(6)
    allValid = True
    for _ in range(500):
        c = [random.randint(0, 20) for _ in range(random.randint(0, 12))]
        r = coinRow(c)
        allValid = allValid and validPick(c, r) and r["value"] == coinRowMemo(c)
    check("500 random rows: valid pick, value = coinRowMemo", allValid, True)

    big = [random.randint(1, 100) for _ in range(1_000_000)]
    copy = list(big)
    r, seconds = timed(coinRow, big)
    check("1,000,000 coins: valid pick, right value", validPick(big, r) and r["value"] == bestValue(big), True)
    check("1,000,000 coins: under 2 seconds", seconds < 2, True)
    check("1,000,000 coins: array unchanged", big == copy, True)
    print(f"  coinRow on 1,000,000 coins took {seconds:.2f} s")
    print()

    # changeMaking (slide 7)
    british = [1, 3, 6, 12, 24, 30]
    copy = list(british)
    check("changeMaking([1, 3, 4], 6)", changeMaking([1, 3, 4], 6), [3, 3])
    check("changeMaking([1, 3, 6, 12, 24, 30], 48)", changeMaking(british, 48), [24, 24])
    check("changeMaking([5, 10], 3)", changeMaking([5, 10], 3), None)
    check("changeMaking([1, 3, 4], 0)", changeMaking([1, 3, 4], 0), [])
    check("D unchanged", british == copy, True)

    allValid = True
    for _ in range(500):
        D = random.sample(range(1, 15), random.randint(1, 4))
        n = random.randint(0, 40)
        allValid = allValid and validChange(D, n, changeMaking(D, n))
    check("500 random cases: fewest coins, sum = n, or None", allValid, True)

    coins, seconds = timed(changeMaking, british, 99_999)
    check("amount 99,999: fewest coins adding up to it", validChange(british, 99_999, coins), True)
    check("amount 99,999: under 2 seconds", seconds < 2, True)
    print(f"  changeMaking(british coins, 99,999) took {seconds:.2f} s, {len(coins)} coins")
    print()

    # countWays (slide 8)
    E = [1, 2, 5, 10, 20, 50, 100, 200]
    copy = list(E)
    check("countWays([1, 3, 4], 6)", countWays([1, 3, 4], 6), 4)
    check("countWays(E, 200)", countWays(E, 200), 73682)
    check("countWays([5, 10], 3)", countWays([5, 10], 3), 0)
    check("countWays(E, 0)", countWays(E, 0), 1)
    check("E unchanged", E == copy, True)

    allValid = True
    for _ in range(300):
        D = random.sample(range(1, 12), random.randint(1, 4))
        n = random.randint(0, 30)
        allValid = allValid and countWays(D, n) == waysByHand(D, n)
    check("300 random cases: same as counting by hand", allValid, True)
    check("loops swapped ([1, 3, 4], 6) counts orders too", countOrdered([1, 3, 4], 6), 9)

    ways, seconds = timed(countWays, E, 99_999)
    check("countWays(E, 99,999): under 2 seconds", seconds < 2, True)
    print(f"  countWays(E, 99,999) took {seconds:.2f} s, {len(str(ways))}-digit answer")
    print()

    # coinCollecting (slide 9)
    B = ['....o.',
         '.o.o..',
         '...o.o',
         '..o..o',
         'o...o.']
    B2 = ['....o.',
          '.o#o..',
          '..#o.o',
          '..o#.o',
          'o...o.']
    copy, copy2 = list(B), list(B2)
    r, r2 = coinCollecting(B), coinCollecting(B2)
    check("coinCollecting(B).max", r["max"], 5)
    check("coinCollecting(B2).max", r2["max"], 4)
    check("coinCollecting(['.#', '#.'])", coinCollecting(['.#', '#.']), None)
    check("B: path of 9 letters collects 5", validCollect(B, r, 5), True)
    check("B2: path of 9 letters collects 4, no #", validCollect(B2, r2, 4), True)
    check("B, B2 unchanged", B == copy and B2 == copy2, True)
    print(f"  path B:  {r['path']}\n  path B2: {r2['path']}")

    allValid = True
    for _ in range(500):
        rows, cols = random.randint(1, 5), random.randint(1, 5)
        board = ["".join(random.choices(".o#", weights=[5, 4, 2], k=cols)) for _ in range(rows)]
        allValid = allValid and validCollect(board, coinCollecting(board), mostCoinsByHand(board))
    check("500 random boards: same max as trying every path", allValid, True)

    squares = [random.choices(".o#", weights=[60, 35, 5], k=400) for _ in range(400)]
    squares[0][0] = squares[-1][-1] = "."
    big = ["".join(row) for row in squares]
    copy = list(big)
    r, seconds = timed(coinCollecting, big)
    check("400 x 400 board: valid path, most coins", validCollect(big, r, mostCoins(big)), True)
    check("400 x 400 board: under 2 seconds", seconds < 2, True)
    check("400 x 400 board: unchanged", big == copy, True)
    print(f"  coinCollecting(400 x 400) took {seconds:.2f} s, max {r['max']}")
    print()

    # file requirements (slide 5)
    check("len(__all__)", len(dp.__all__), 9)
    check("__all__ in the slide's order", dp.__all__, [
        "coinRowRec", "coinRowMemo", "coinRowMemo2", "coinRow", "changeMaking",
        "countWays", "coinCollecting", "resetCalls", "getCalls",
    ])
    here = os.path.dirname(os.path.abspath(__file__))
    run = subprocess.run([sys.executable, "dp.py"], cwd=here, capture_output=True, text=True)
    check("python dp.py prints nothing, no error", (run.stdout, run.stderr, run.returncode), ("", "", 0))
