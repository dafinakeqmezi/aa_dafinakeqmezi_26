# Week 6 - Dynamic programming (Task 1: trace, Task 2: write)
# F(n) = max(c[n] + F(n-2), F(n-1)),  F(0) = 0,  F(1) = c[1]

C = [5, 1, 2, 10, 6, 2]

calls = 0


def resetCalls():
    global calls
    calls = 0


def getCalls():
    return calls


def coinRowRec(c, n=None):
    global calls
    if n is None:  # n = c.length
        n = len(c)
    calls += 1
    if n == 0:
        return 0
    if n == 1:
        return c[0]
    return max(c[n - 1] + coinRowRec(c, n - 2),
               coinRowRec(c, n - 1))


def coinRowMemo(c):
    memo = {}  # new Map(): a new memo for each call of coinRowMemo

    def F(n):
        global calls
        calls += 1
        if n in memo:
            return memo[n]
        if n == 0:
            v = 0
        elif n == 1:
            v = c[0]
        else:
            v = max(c[n - 1] + F(n - 2), F(n - 1))
        memo[n] = v
        return v

    return F(len(c))


memo = {}  # new Map() created once, when the file is loaded: shared by every call of coinRowMemo2


def coinRowMemo2(c):
    def F(n):
        global calls
        calls += 1
        if n in memo:
            return memo[n]
        if n == 0:
            v = 0
        elif n == 1:
            v = c[0]
        else:
            v = max(c[n - 1] + F(n - 2), F(n - 1))
        memo[n] = v
        return v

    return F(len(c))


# ---------- Task 2: bottom-up, every function fills a table with loops, no recursion ----------

def coinRow(c):
    n = len(c)
    F = [0] * (n + 1)
    if n >= 1:
        F[1] = c[0]
    for i in range(2, n + 1):
        F[i] = max(c[i - 1] + F[i - 2], F[i - 1])

    # walk back: coin i was taken exactly when F[i] differs from F[i - 1]
    picked = []
    i = n
    while i >= 1:
        if F[i] != F[i - 1]:
            picked.append(i - 1)
            i -= 2
        else:
            i -= 1
    picked.reverse()
    return {"value": F[n], "picked": picked}


def changeMaking(D, n):
    INFINITY = float("inf")
    F = [INFINITY] * (n + 1)
    F[0] = 0
    last = [0] * (n + 1)
    for x in range(1, n + 1):
        for d in D:
            if d <= x and F[x - d] + 1 < F[x]:
                F[x] = F[x - d] + 1
                last[x] = d
    if F[n] == INFINITY:
        return None  # null: n cannot be paid

    # follow last from n down to 0
    coins = []
    x = n
    while x > 0:
        coins.append(last[x])
        x -= last[x]
    return coins


def countWays(D, n):
    W = [0] * (n + 1)
    W[0] = 1
    # coins outer, amounts inner: each way is counted once, whatever the order of its coins
    for d in D:
        for x in range(d, n + 1):
            W[x] += W[x - d]
    return W[n]


def coinCollecting(board):
    rows, cols = len(board), len(board[0])
    MINUS_INFINITY = float("-inf")
    F = [[MINUS_INFINITY] * cols for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            square = board[i][j]
            if square == "#":
                continue
            coin = 1 if square == "o" else 0
            if i == 0 and j == 0:
                F[i][j] = coin  # the start square is just coin
            else:
                up = F[i - 1][j] if i > 0 else MINUS_INFINITY
                left = F[i][j - 1] if j > 0 else MINUS_INFINITY
                F[i][j] = max(up, left) + coin
    if F[rows - 1][cols - 1] == MINUS_INFINITY:
        return None  # null: bottom-right cannot be reached

    # walk back from bottom-right to the start: come from the better of above and left
    path = ""
    i, j = rows - 1, cols - 1
    while i > 0 or j > 0:
        if j == 0 or (i > 0 and F[i - 1][j] >= F[i][j - 1]):
            path = "D" + path
            i -= 1
        else:
            path = "R" + path
            j -= 1
    return {"max": F[rows - 1][cols - 1], "path": path}


__all__ = [
    "coinRowRec", "coinRowMemo", "coinRowMemo2", "coinRow", "changeMaking",
    "countWays", "coinCollecting", "resetCalls", "getCalls",
]
