n, m, t = map(int, input().split())

dc = [0,0,-1,1]
dr = [-1,1,0,0]
# Create n x n grid
a = [list(map(int, input().split())) for _ in range(n)]

# Get m marble positions
marbles = [tuple(map(int, input().split())) for _ in range(m)]
r = [pos[0] for pos in marbles]
c = [pos[1] for pos in marbles]

alives = [0 for _ in range(m)]

# Please write your code here.

#t초 간 반복.
for _ in range(t):
    for i in range(m):

        if alives[i] == 1:
            continue

        max_value = 0
        max_dir = 0

        er = r[i]
        ec = c[i]

        for d in range(4):
            nr = er + dr[d] - 1
            nc = ec + dc[d] - 1

            if nr < 0 or nr >= n or nc < 0 or nc >= n:
                continue

            if a[nr][nc] > max_value:
                max_value = a[nr][nc]
                max_dir = d

        
        r[i] = er + dr[max_dir]
        c[i] = ec + dc[max_dir]

    
    for i in range(m):
        if alives[i] == 1:
            continue

        for j in range(i + 1, m):

            if alives[j] == 1:
                continue

            if r[i] == r[j] and c[i] == c[j]:
                alives[i] = 1
                alives[j] = 1 

k = 0

for aaa in alives:
    if aaa == 0:
        k += 1




print(k)



