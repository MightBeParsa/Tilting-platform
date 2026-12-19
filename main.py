import math, time

def tilt(grid, inp):
    if inp == 'U':
        r = 0
        c = 0

        for _ in grid:
            for k in _:
                if k == 'O' and r != 0:
                    if grid[r-1][c] != '#' and grid[r-1][c] != 'O':
                        obs_r = []
                        for m in range(10):
                            if grid[m][c] == '#' or grid[m][c] == 'O':
                                obs_r.append(m)

                        if len(obs_r) == 0:
                            grid[0][c] = 'O'
                            grid[r][c] = '.'
                        elif len(obs_r) == 1:
                            if obs_r[0] < r:
                                grid[obs_r[0]+1][c] = 'O'
                                grid[r][c] = '.'
                            elif r < obs_r[0]:
                                grid[0][c] = 'O'
                                grid[r][c] = '.'
                        elif len(obs_r) > 1:
                            for d, s in enumerate(obs_r):
                                if d < len(obs_r) - 2:
                                    if s < r < obs_r[d+2]:
                                        grid[s+1][c] =  'O'
                                        grid[r][c] = '.' 
                                        obs_r.pop(d)
                                    elif r < s:
                                        grid[0][c] = 'O'
                                        grid[r][c] = '.'
                                        obs_r.pop(d)
                                elif d == len(obs_r) - 2:
                                    grid[s+1][c] = 'O'
                                    grid[r][c] = '.'
                                    obs_r.pop(d)

                c += 1
            r += 1
            c = 0

    if inp == 'D':
        grid.reverse()
        for i in range(10):
            grid[i].reverse()
            
        grid = tilt(grid, 'U')
        grid.reverse()
        for i in range(10):
            grid[i].reverse()

    if inp == 'L':
        r = 0
        c = 0

        for _ in grid:
            for k in _:
                if k == 'O' and c != 0:
                    if grid[r][c-1] != '#' and grid[r][c-1] != 'O':
                        obs_c = []
                        for m in range(10):
                            if grid[r][m] == '#' or grid[r][m] == 'O':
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
                            for d, s in enumerate(obs_c):
                                if d < len(obs_c) - 2:
                                    if s < c < obs_c[d+2]:
                                        grid[r][s+1] =  'O'
                                        grid[r][c] = '.'
                                        obs_c.pop(d)
                                    elif c < s:
                                        grid[r][0] = 'O'
                                        grid[r][c] = '.'
                                        obs_c.pop(d)
                                
                                elif d == len(obs_c) - 2:
                                    grid[r][s+1] = 'O'
                                    grid[r][c] = '.'
                                    obs_c.pop(d)

                c += 1
            r += 1
            c = 0

    if inp == 'R':

        grid.reverse()
        for i in range(10):
            grid[i].reverse()
            
        grid = tilt(grid, 'L')
        grid.reverse()
        for i in range(10):
            grid[i].reverse()


    return grid
    


while True:
    [w, s] = map(int, input().split(" "))
    q = int(input())
    commands = input()

    s_time = time.time()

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
        break

    print("\nInitial Grid: \n")
    for i in grid:
        r = ''
        for j in i:
            r += f"{j} "
        print(r)

    print('\n-------------------------\n')
    print("Final Grid: \n")

    new_grid = [['#'] + row + ['#'] for row in grid]

    width = len(new_grid[0])
    new_grid.insert(0, ['#'] * width)
    new_grid.append(['#'] * width)

    for i in commands:
        new_grid = tilt(new_grid, i)

    new_grid = new_grid[1:-1]
    new_grid = [row[1:-1] for row in new_grid]

    for i in new_grid:
        r = ''
        for j in i:
            r += f"{j} "
        print(r)

    print(f"\n\nTook {time.time() - s_time}s to complete.\n")