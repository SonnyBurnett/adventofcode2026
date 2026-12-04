with open('input', 'r') as f:
    grid = [[ch == "#" for ch in line] for line in f.read().splitlines()]
rows = len(grid)
cols = len(grid[0])

counter = 0
for size in range(2,rows+1):
    for x in range(cols):
        if x + size-1 > cols-1:
            break
        for y in range(rows):
            if y + size-1 > rows - 1:
                break
            if grid[x][y] and grid[x + size-1][y] and grid[x][y + size-1] and grid[x + size-1][y + size-1]:
                counter += 1
print(counter)
