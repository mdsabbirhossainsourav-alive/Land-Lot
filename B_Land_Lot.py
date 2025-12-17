n, m = map(int, input().split())
garden = [list(map(int, input().split())) for _ in range(n)]
a, b = map(int, input().split())
def min_trees(x, y):
    min_cut = float('inf')
    for i in range(n - x + 1):
        for j in range(m - y + 1):
            trees = sum(garden[i + dx][j + dy] for dx in range(x) for dy in range(y))
            min_cut = min(min_cut, trees)
    return min_cut
result = min(min_trees(a, b), min_trees(b, a))
print(result)
