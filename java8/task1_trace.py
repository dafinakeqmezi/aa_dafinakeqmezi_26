# Week 6 - Task 1: Trace (predicted vs real value and calls, in the table's order)

from dp import C, memo, resetCalls, getCalls, coinRowRec, coinRowMemo, coinRowMemo2

# Predicted on paper before running:
#   F for C = [5, 1, 2, 10, 6, 2]:  F(0..6) = 0, 5, 5, 7, 15, 15, 17
#   coinRowRec makes T(n) = 1 + T(n-1) + T(n-2) calls, T(0) = T(1) = 1:
#     1, 1, 3, 5, 9, 15, 25, ..., T(20) = 21891
#   coinRowMemo computes each F(2..n) once, 2 calls each: 1 + 2(n-1)
#   coinRowMemo2 keeps one memo for the whole file run: after coinRowMemo2(C)
#     it holds F(0..6) of C, so coinRowMemo2([1, 2, 3]) finds memo[3] = 7
#     at once and never looks at [1, 2, 3] (the right answer is 4)
#   calls of coinRowMemo2 are not asked ("-" on the slide)
predicted = {
    "coinRowRec(C)": ("17", "25"),
    "coinRowRec(Array(20).fill(1))": ("10", "21891"),
    "coinRowMemo(C)": ("17", "11"),
    "coinRowMemo2(C)": ("17", "-"),
    "coinRowMemo2([1, 2, 3])": ("7", "-"),
    "coinRowMemo([1, 2, 3])": ("4", "5"),
}


def run(f, *args, counted=True):
    resetCalls()
    value = f(*args)
    return str(value), (str(getCalls()) if counted else "-")


if __name__ == "__main__":
    # in the table's order, each after resetCalls(), in one file run
    real = {}
    real["coinRowRec(C)"] = run(coinRowRec, C)
    real["coinRowRec(Array(20).fill(1))"] = run(coinRowRec, [1] * 20)
    real["coinRowMemo(C)"] = run(coinRowMemo, C)
    real["coinRowMemo2(C)"] = run(coinRowMemo2, C, counted=False)
    real["coinRowMemo2([1, 2, 3])"] = run(coinRowMemo2, [1, 2, 3], counted=False)
    real["coinRowMemo([1, 2, 3])"] = run(coinRowMemo, [1, 2, 3])

    print(f"{'call':<32}{'pred value':<12}{'pred calls':<12}{'real value':<12}{'real calls':<12}match")
    for call in predicted:
        pv, pc = predicted[call]
        rv, rc = real[call]
        ok = "yes" if (pv, pc) == (rv, rc) else "NO"
        print(f"{call:<32}{pv:<12}{pc:<12}{rv:<12}{rc:<12}{ok}")

    print("\nshared memo of coinRowMemo2 (filled by coinRowMemo2(C)):", memo)
