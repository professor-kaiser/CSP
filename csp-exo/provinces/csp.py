import numpy as np
from itertools import product

# Variables
X = [
	"Antananarivo", 
	"Fianarantsoa", 
	"Mahajanga", 
	"Antsiranana", 
	"Toamasina", 
	"Toliara"
]

# Constraints
neighbors = {
	0: [1, 2, 4, 5],
	1: [0, 4, 5],
	2: [0, 3, 4, 5],
	3: [1, 2, 4],
	4: [0, 1, 2, 3],
	5: [0, 1, 2]
}

def respect_constraint(seq):
	for k, n in neighbors.items():
		seq_nk = [seq[nk] for nk in n]
		if seq[k] in seq_nk:
			return False
	return True

# Domain
colors = np.array(["Red", "Green", "Blue"])
D = range(len(colors))

# Operation
sequences = np.array(list(product(D, repeat=6)))
mask = np.array([respect_constraint(s) for s in sequences])
valid_sequences = sequences[mask]

# Solution
S = colors[valid_sequences]

print(f"Solution found: {len(S)}")
print(f"All Solution:\n{S}")

