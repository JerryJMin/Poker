from time import perf_counter
from collections import defaultdict


def strength_index(c1: str, c2: str) -> tuple[int, int]:
    """Returns the index from 2 hole cards so they can be used for the strengths index
    
        All hands of the same type always map to the same index"""
    return tuple(sorted(
        (14 - card_values[c1[0]], 14 - card_values[c2[0]]), reverse=c1[1] != c2[1]
    ))


def pre_strength(c1: str, c2: str) -> float:
    """Returns the pre flop strength of the two inputted cards"""
    i1, i2 = strength_index(c1, c2)
    return strengths[i1][i2]


strengths = [
    [float("inf"), 3.44, 2.80, 2.36, 2.06, 1.65, 1.52, 1.39, 1.29, 1.38, 1.29, 1.20, 1.10,],
    [3.00, 6.58, 2.26, 1.98, 1.77, 1.40, 1.19, 1.10, 1.03, 0.95, 0.86, 0.80, 0.74],
    [2.14, 1.62, 5.48, 1.82, 1.67, 1.32, 1.10, 0.89, 0.84, 0.76, 0.70, 0.64, 0.59],
    [1.66, 1.33, 1.20, 4.53, 1.62, 1.28, 1.06, 0.83, 0.63, 0.58, 0.52, 0.47, 0.42],
    [1.35, 1.11, 1.03, 1.01, 3.81, 1.32, 1.11, 0.87, 0.66, 0.47, 0.43, 0.39, 0.35],
    [0.94, 0.74, 0.68, 0.67, 0.72, 3.13, 1.11, 0.91, 0.70, 0.47, 0.35, 0.32, 0.29],
    [0.81, 0.56, 0.51, 0.50, 0.53, 0.54, 2.59, 0.98, 0.82, 0.59, 0.38, 0.27, 0.24],
    [0.70, 0.49, 0.38, 0.36, 0.38, 0.41, 0.44, 2.14, 0.89, 0.69, 0.48, 0.30, 0.19],
    [0.62, 0.43, 0.33, 0.25, 0.26, 0.28, 0.32, 0.36, 1.81, 0.79, 0.61, 0.40, 0.23],
    [0.67, 0.39, 0.30, 0.22, 0.17, 0.17, 0.21, 0.26, 0.30, 1.48, 0.71, 0.53, 0.33],
    [0.59, 0.33, 0.25, 0.18, 0.13, 0.07, 0.10, 0.14, 0.19, 0.24, 1.22, 0.45, 0.28],
    [0.53, 0.29, 0.21, 0.14, 0.09, 0.04, 0.02, 0.05, 0.08, 0.14, 0.08, 1.01, 0.23],
    [0.45, 0.25, 0.17, 0.10, 0.06, 0.01, 0.01, 0.01, 0.01, 0.04, 0.01, 0.01, 0.87],
]

card_values = {1: "A"}
for v, k in enumerate("23456789TJQKA", 2):
    card_values[k] = v
    card_values[v] = k

flatt_strengths = sorted([a for b in strengths for a in b], reverse=True)
deck = [c + s for s in "CSHD" for c in "23456789TJQKA"]
all_hole_cards = [
    (c1, c2)
    for c1 in deck
    for c2 in deck
    if card_values[c1[0]] > card_values[c2[0]] or c1[0] == c2[0] and c1[1] > c2[1]
]
sorted_hands = sorted(all_hole_cards, key=lambda x: pre_strength(*x), reverse=True)
strengths_to_index = defaultdict(list)
for i, x in enumerate(sorted_hands):
    strengths_to_index[pre_strength(*x)].append(i)


def sort_hole(c1: str, c2: str) -> tuple[str, str]:
    """Normalises a pair of hole cards so they can be used as keys in range dictionary
    
        If c1 and c2 are swapped, the same value is returned"""
    return tuple(
        sorted((c1, c2), key=lambda x: (card_values[x[0]], x[1]), reverse=True)
    )


def get_ps_index(c_range, m_strength: float) -> int:
    """Returns the index of the weakest possible hand in the range pre-flop"""
    l, h = 0, len(c_range) - 1

    while l <= h:
        m = l + (h - l) // 2

        t_strength = pre_strength(*c_range[m])

        if t_strength < m_strength:
            h = m - 1
        elif t_strength > m_strength:
            l = m + 1
        else:
            return l

    return m


def get_ps_strength(m_strength: float, minimum=True) -> float:
    """Returns the minimum hand strength greater than m_strength pre-flop"""
    l, h = 0, len(flatt_strengths) - 1

    while l <= h:
        m = l + (h - l) // 2

        t_strength = flatt_strengths[m]

        if t_strength < m_strength:
            h = m - 1
        elif t_strength > m_strength:
            l = m + 1
        else:
            return t_strength

    # l is now the index of the first strength weaker than m_strength
    if minimum:
        return flatt_strengths[max(l - 1, 0)]
    return flatt_strengths[min(l, len(flatt_strengths) - 1)]


def main():
    print(get_ps_strength(float("inf"), minimum=False))
    print(sort_hole("AH", "AD"))


if __name__ == "__main__":
    start = perf_counter()

    main()

    print(f"Time taken: {(perf_counter() - start) *1000} miliseconds")
