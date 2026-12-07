I have an exercise from Advanced Algorithms (Week 6, Task 1 – Trace) on dynamic programming. The lecture's code is in JavaScript, but implement everything in Python. Please do the following:

1. Define the lecture's coin row C = [5, 1, 2, 10, 6, 2]. The recurrence is F(n) = max(c[n] + F(n - 2), F(n - 1)), with F(0) = 0 and F(1) = c[1]. The slides count coins from 1, so c[n] is c[n - 1] in Python.

2. Add a global counter calls, with resetCalls() setting it to 0 and getCalls() returning it. Every function below does calls += 1 each time it (or its inner F) is entered, also when the answer is already in the memo.

3. Implement these functions in Python, exactly as the lecture's versions work, keeping the same names. Don't optimize or "fix" them, since the goal is to trace the lecture's code:
   - coinRowRec(c, n = c.length): plain recursion with the recurrence above, no memo.
   - coinRowMemo(c): an inner function F(n) with a memo dict that is created new at every call of coinRowMemo (new Map() inside the function). F looks in the memo first and stores every value it computes. Return F(len(c)).
   - coinRowMemo2(c): the same, except that the memo dict is created only once, at the top of the file (new Map() outside the function), so every call of coinRowMemo2 shares it. Keep it exactly like this, even though it is wrong.

4. In a separate file, run the calls in the slide's table order, in one file run, each after resetCalls():
   - coinRowRec(C)
   - coinRowRec(Array(20).fill(1)), which is [1] * 20 in Python
   - coinRowMemo(C)
   - coinRowMemo2(C)
   - coinRowMemo2([1, 2, 3])
   - coinRowMemo([1, 2, 3])
   For each call, record the returned value and the number of calls. The calls of coinRowMemo2 are not asked on the slide, so write "-" for them.

5. I predicted the results on paper before running. Put my predictions in the file as a predicted dict (value, calls):
   - coinRowRec(C) → 17, 25
   - coinRowRec(Array(20).fill(1)) → 10, 21891
   - coinRowMemo(C) → 17, 11
   - coinRowMemo2(C) → 17, -
   - coinRowMemo2([1, 2, 3]) → 7, -
   - coinRowMemo([1, 2, 3]) → 4, 5
   Then print a table with the columns call, predicted value, predicted calls, real value, real calls and match (yes / NO). At the end, also print the shared memo of coinRowMemo2.

6. Run it with python, show me the full output, then briefly explain:
   - the values F(0) … F(6) for C, and which coins give the answer 17,
   - why coinRowRec makes T(n) = 1 + T(n - 1) + T(n - 2) calls, with T(0) = T(1) = 1 (25 for C, 21891 for twenty 1s), and why this grows exponentially,
   - why coinRowMemo makes only 1 + 2(n - 1) calls,
   - why coinRowMemo2([1, 2, 3]) returns 7 instead of the right answer 4, and what exactly the bug in coinRowMemo2 is.

---

I have the next exercise from Advanced Algorithms (Week 6, Task 2 – Write). The slides ask for JavaScript, but implement everything in Python and continue in the same file. Please do the following:

1. Keep everything in the same file as Task 1, and keep the Task 1 functions (coinRowRec, coinRowMemo, coinRowMemo2, resetCalls, getCalls) in it.

2. Rules for the new functions:
   - Every function is bottom-up: it fills a table with loops, with no recursion.
   - Never change the arrays or boards that are passed in.
   - Use float("inf") for Infinity and None for null.
   - Running the file on its own must print nothing and give no error.
   - The file must end with this export, in this order:
     __all__ = [
         "coinRowRec", "coinRowMemo", "coinRowMemo2", "coinRow", "changeMaking",
         "countWays", "coinCollecting", "resetCalls", "getCalls",
     ]

3. Implement these functions in Python, keeping the lecture's names and following its steps exactly:
   - coinRow(c): a table F[0 … n] with F[0] = 0, F[1] = c[0] and F[i] = max(c[i - 1] + F[i - 2], F[i - 1]). Then walk back from n to find which coins were taken: coin i was taken exactly when F[i] differs from F[i - 1], and then the walk jumps two places back, otherwise one. Return {"value": F[n], "picked": [...]}, where picked holds the 0-based indexes in ascending order. An empty row gives {"value": 0, "picked": []}.
   - changeMaking(D, n): F[x] is the fewest coins that pay the amount x, with F[0] = 0 and every other F[x] = Infinity at the start. For every x from 1 to n and every coin d ≤ x, take F[x - d] + 1 if it is smaller. Remember the last coin used for every amount and follow it back from n to 0 to get the coins. Return the list of coins, [] for n = 0, and None if n cannot be paid.
   - countWays(D, n): the number of ways to pay n, where the order of the coins does not matter. W[0] = 1, the coins are in the outer loop and the amounts in the inner loop, and W[x] += W[x - d]. Explain why swapping the two loops would count different orders of the same coins as different ways.
   - coinCollecting(board): the board is a list of strings, where "." is an empty square, "o" is a coin and "#" is a square that cannot be entered. The robot starts top-left, moves only right (R) or down (D) and must end bottom-right. F[i][j] = max(F from above, F from the left) + the coin on the square, with -Infinity for blocked and unreachable squares. Walk back from bottom-right to the start, always coming from the better of above and left. Return {"max": ..., "path": "RDR…"}, where path has rows + columns - 2 letters, or None if bottom-right cannot be reached.

4. In a separate file, check every function against the slides' examples:
   - coinRow(C) → {"value": 17, "picked": [0, 3, 5]}, coinRow([]) → {"value": 0, "picked": []}, coinRow([7]) → {"value": 7, "picked": [0]}
   - changeMaking([1, 3, 4], 6) → [3, 3]
   - changeMaking([1, 3, 6, 12, 24, 30], 48) → [24, 24] (the old British coins)
   - changeMaking([5, 10], 3) → None, changeMaking([1, 3, 4], 0) → []
   - countWays([1, 3, 4], 6) → 4, and 9 with the loops swapped
   - countWays([1, 2, 5, 10, 20, 50, 100, 200], 200) → 73682
   - countWays([5, 10], 3) → 0, countWays(E, 0) → 1
   - coinCollecting(B).max → 5 and coinCollecting(B2).max → 4 for the slide's two 5 × 6 boards:
     B  = ['....o.', '.o.o..', '...o.o', '..o..o', 'o...o.']
     B2 = ['....o.', '.o#o..', '..#o.o', '..o#.o', 'o...o.']
   - coinCollecting(['.#', '#.']) → None
   - the path for B and B2 has 9 letters, is a legal walk that never enters "#", and really collects max coins

   Also check, with a fixed random seed:
   - that no input array or board is changed by any call,
   - random tests against independent checks written differently from the solution: 500 random coin rows (the pick has no two neighbours and adds up to value, and value equals coinRowMemo), 500 random changeMaking cases (only coins from D, adding up to n, as few as a second DP finds, or None when impossible), 300 random countWays cases (the same as counting by hand how many of each coin), and 500 random small boards (the same max as trying every path of D and R),
   - speed, each under 2 seconds: coinRow on 1,000,000 coins, changeMaking with the British coins for 99,999, countWays(E, 99,999) and coinCollecting on a 400 × 400 board, printing the time of each,
   - that __all__ has the 9 names in the slide's order, and that running the file on its own prints nothing and gives no error.

5. Run the checks with python, show me the full output, and tell me if any result is different from the expected one. Then briefly explain, for each function, what the table stores, the recurrence that fills it, how the answer (coins, path) is rebuilt by walking back through the table, and the time and space complexity.