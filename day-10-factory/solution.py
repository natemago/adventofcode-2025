from itertools import combinations
from collections import deque

def read_input(inpf):
    with open(inpf) as f:
        configs = []
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            parts = line.split()
            state = [c for c in parts[0][1:-1]]
            buttons = []
            for b in parts[1:-1]:
                buttons.append(tuple([int(n.strip()) for n in b[1:-1].split(',')]))
            joltages = tuple([int(n.strip()) for n in parts[-1][1:-1].split(',')])
            configs.append((state, buttons, joltages))
        return configs

def press_buttons(state, buttons):
    state = ['.' for _ in state]
    for btn in buttons:
        for i in btn:
            state[i] = '#' if state[i] == '.' else '.'
    return tuple(state)

def fewer_presses(state, buttons):
    target = tuple(state)
    for k in range(len(buttons)):
        k = k + 1
        #print('Choose', k, 'from', buttons)
        for btns in combinations(buttons, k):
            new_state = press_buttons(state, btns)
            #print('Pressed:', btns, '->', new_state, '(target=',target,') state=', state)
            if new_state == target:
                return k
    return None



def part1(configs):
    total = 0
    for state, buttons, _ in configs:
        #print('target:', state, '; buttons=', buttons)
        count = fewer_presses(state, buttons)
        #print(' - count=', count)
        total += count
    return total


'''
Part 2:

Let b1, b2, ..., bn be the buttons, and y1, y2, y3, ... ym are the outputs.
We would have some system of linear equations like this

b1 +  0 +  0 + ... + bn  = y1
 0 + b2 +  0 + ... + 0   = y2
 0 +  0 +  0 + ... + 0   = y3
b1 + b2 + b3 + ... + bn  = y4
 0 +  0 +  0 + ... + bn  = y5
...
b1 +  0 +  0 + ....+ bn  = ym

then we want to minimize the sum of all variables min(sum(x1 + x2 + x3 ... +xn)) -
assuming we have variables x1...xn for every button.
Comes down to textbook linear programming problem.
Using a solver from scipy:
'''
def part2(configs):
    from scipy.optimize import linprog
    total = 0
    for _, buttons, target in configs:
        equations = [
            [0 for _ in buttons] for _ in target
        ]
        for x, b in enumerate(buttons):
            for y in b:
                equations[y][x] = 1

        c = [1 for _ in buttons]
        res = linprog(
            c,
            A_eq=equations,
            b_eq=target,
            integrality=1, # constrain the solution to integers only (other optimal solution might exits in R)
        )

        total += int(res.fun)
    return total



print('Part 1:', part1(read_input('input')))
print('Part 2:', part2(read_input('input')))