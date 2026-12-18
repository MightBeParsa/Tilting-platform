import math

[w, s] = map(int, input().split(" "))
q = int(input())
commands = input()

grid: list[list[str]] = []
for i in range(8):
    grid.append(['.', '.', '.', '.', '.', '.', '.', '.'])

for i in range(64):
    bit1 = (w >> i) & 1
    bit2 = (s >> i) & 1

    if bit1 == 1:
        grid[7 - math.ceil(i//8)][7 - (i % 8)] = '#'

    if bit2 == 1:
        grid[7 - math.ceil(i//8)][7 - (i % 8)] = 'O'    

if q < len(commands):
    print("More commands entered than expected.")

cl = ['U', 'D', 'L', 'R']

for i in grid:
    r = ''
    for j in i:
        r += f"{j} "
    print(r)

print('-------------------------')

for i in commands:
    if i == 'U':
        r = 0
        c = 0

        for _ in grid:
            for k in _:
                if k == 'O' and r != 0:
                    if grid[r-1][c] != '#' and grid[r-1][c] != 'O':
                        obs_r = []
                        for m in range(8):
                            if grid[m][c] == '#':
                                obs_r.append(m)

                        if len(obs_r) == 0:
                            grid[0][c] = 'O'
                            grid[r][c] = '.'
                        elif len(obs_r) == 1:
                            if obs_r[0] < r:
                                grid[r-m][c] = 'O'
                                grid[r][c] = '.'
                            elif r < obs_r[0]:
                                grid[0][c] = 'O'
                                grid[r][c] = '.'
                        elif len(obs_r) > 1:
                            for s, d in enumerate(obs_r):
                                if d < len(obs_r) - 1:
                                    if s < r < obs_r[d+1]:
                                        grid[s+1][c] =  'O'
                                        grid[r][c] = '.' 
                                    elif r < s:
                                        grid[0][c] = 'O'
                                        grid[r][c] = '.'
                                elif d == len(obs_r) - 1:
                                    grid[r-s][c] = 'O'
                                    grid[r][c] = '.'

                c += 1
            r += 1
            c = 0

    if i == 'D':
        r = 0
        c = 0
    
        for _ in grid:
            for k in _:
                if k == 'O' and r != len(_) - 1:
                    if grid[r+1][c] != '#' and grid[r+1][c] != 'O':
                        obs_r = []
                        for m in range(8):
                            if grid[m][c] == '#':
                                obs_r.append(m)
    
                        if len(obs_r) == 0:
                            grid[-1][c] = 'O'
                            grid[r][c] = '.'
                        elif len(obs_r) == 1:
                            if obs_r[0] < r:
                                grid[-1][c] = 'O'
                                grid[r][c] = '.'
                            elif r < obs_r[0]:
                                grid[obs_r[0]-1][c] = 'O'
                                grid[r][c] = '.'
                        elif len(obs_r) > 1:
                            for s, d in enumerate(obs_r):
                                if d < len(obs_r) - 1 :
                                    if s < r < obs_r[d+1]:
                                        grid[obs_r[d+1] - 1][c] =  'O'
                                        grid[r][c] = '.' 
                                    elif r < s:
                                        grid[s-1][c] = 'O'
                                        grid[r][c] = '.'
                                elif d == len(obs_r) - 1:
                                    grid[-1][c] = 'O'
                                    grid[r][c] = '.'
                c += 1
            r += 1
            c = 0

    if i == 'L':
        r = 0
        c = 0

        for _ in grid:
            for k in _:
                if k == 'O' and c != 0:
                    if grid[r][c-1] != '#' and grid[r][c-1] != 'O':
                        obs_c = []
                        for m in range(8):
                            if grid[r][m] == '#':
                                obs_c.append(m)

                        if len(obs_c) == 0:
                            grid[r][0] = 'O'
                            grid[r][c] = '.'
                        elif len(obs_c) == 1:
                            if obs_c[0] < c:
                                grid[r][obs_c[0] + 1] = 'O'
                                grid[r][c] = '.'
                            elif c < obs_c[0]:
                                grid[r][0] = 'O'
                                grid[r][c] = '.'
                        elif len(obs_c) > 1:
                            for s, d in enumerate(obs_c):
                                if s < c < obs_c[d+1] and d < len(obs_c) - 1:
                                    grid[r][s+1] =  'O'
                                    grid[r][c] = '.'
                                elif d == len(obs_c) - 1:
                                    grid[r][s+1] = 'O'
                                    grid[r][c] = '.'
                                elif c < s:
                                    grid[r][0] = 'O'
                                    grid[r][c] = '.'

                c += 1
            r += 1
            c = 0

    if i == 'R':
        r = 0
        c = 0

        for _ in grid:
            for k in _:
                if k == 'O' and c != len(_) - 1:
                    if grid[r][c+1] != '#' and grid[r][c+1] != 'O':
                        obs_c = []
                        for m in range(8):
                            if grid[r][m] == '#':
                                obs_c.append(m)

                        if len(obs_c) == 0:
                            grid[r][-1] = 'O'
                            grid[r][c] = '.'
                        elif len(obs_c) == 1:
                            if obs_c[0] < c:
                                grid[r][-1] = 'O'
                                grid[r][c] = '.'
                            elif c < obs_c[0]:
                                grid[r][obs_c[0] - 1] = 'O'
                                grid[r][c] = '.'
                        elif len(obs_c) > 1:
                            for s, d in enumerate(obs_c):
                                if s < c < obs_c[d+1] and d < len(obs_c) - 1:
                                    grid[r][obs_c[d+1] - 1] =  'O'
                                    grid[r][c] = '.'
                                elif d == len(obs_c) - 1:
                                    grid[r][-1] = 'O'
                                    grid[r][c] = '.'
                                elif c < s:
                                    grid[r][s-1] = 'O'
                                    grid[r][c] = '.'

                c += 1
            r += 1
            c = 0


for i in grid:
    r = ''
    for j in i:
        r += f"{j} "
    print(r)