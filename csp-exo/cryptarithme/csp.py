import numpy as np
from itertools import permutations

"""
Variables:
	X = { words[0], words[1], words[2] }
"""
words = ["SEND", "MORE", "MONEY"]

max_len = max(len(w) for w in words)

X = np.array([
	[0] * (max_len - len(w)) + list(w)
	for w in words
])

print(X)

"""
Domain
	D = {1, 2, ..., 9}
"""
D = range(10)

"""
Constraint
	C = {
		assign[<first word>] != 0,
		expr[0] + expr[1] = expr[2]
	}
"""
C = lambda expr: expr[0] + expr[1] == expr[2]

"""
Solution
	S = Problem(X, D, C).solve()
"""
S = []

letters = list(set("".join(words)))
n_letters = len(letters)
first_letters = np.array([w[0] for w in words])
last_letters = np.array([w[-1] for w in words])

def power(words):
	return [10 ** np.arange(len(word)-1, -1, -1) for word in words]

def to_expressions(words, powers, assign):
    asigned = [[assign[w] if w != '0' else 0 for w in row] for row in words]
    asigned = np.array(asigned)
    return np.sum(asigned * powers, axis=1)

powers = power(X)

for permutation in permutations(D, n_letters):
	assign = dict(zip(letters, permutation))

	if any(assign[l] == 0 for l in first_letters):
		continue

	if str(assign[last_letters[0]] + assign[last_letters[1]])[-1] != str(assign[last_letters[2]]):
		continue

	expressions = to_expressions(X, powers, assign)

	if C(expressions):
		S.append(assign)
		print(f"Solution ({len(S)}) = {assign}")

print(f"Solution found: {len(S)}")
print(f"All Solution: {S}")
