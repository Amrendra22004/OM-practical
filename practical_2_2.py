# Practical 2.2 : Sequencing of 6 jobs on 2 machines (Johnson's rule)
from itertools import permutations

m1 = {1: 5, 2: 9, 3: 4, 4: 7, 5: 8, 6: 6}   # Machine I times
m2 = {1: 7, 2: 4, 3: 8, 4: 3, 5: 9, 6: 5}   # Machine II times

def johnson(jobs):
    front, back, left = [], [], list(jobs)
    while left:
        a = min(left, key=lambda j: m1[j])
        b = min(left, key=lambda j: m2[j])
        if m1[a] <= m2[b]:
            front.append(a); left.remove(a)      # smallest on M-I: front
        else:
            back.insert(0, b); left.remove(b)    # smallest on M-II: back
    return front + back

def schedule(seq):
    t1 = t2 = 0
    rows = []
    for j in seq:
        out1 = t1 + m1[j]
        in2 = max(out1, t2)
        rows.append((j, t1, out1, in2, in2 + m2[j]))
        t1, t2 = out1, in2 + m2[j]
    return rows, t2

seq = johnson(m1)
rows, total = schedule(seq)
print("Optimal sequence:", " -> ".join(map(str, seq)))
print("Job  M1 in-out   M2 in-out")
for j, a, b, c, d in rows:
    print(f"{j:>3}  {a:>3}-{b:<4}   {c:>3}-{d:<3}")
print("Minimum elapsed time =", total, "hours")
print("Idle time M-I =", total - rows[-1][2], " M-II =", total - sum(m2.values()))

best = min(schedule(s)[1] for s in permutations(m1))   # check all 720 sequences
print("Brute-force minimum =", best, "-> optimal:", best == total)
