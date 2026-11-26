n, m, t = map(int, input().split())

r = []
c = []
d = []
w = []

for _ in range(m):
    ri, ci, di, wi = input().split()
    c.append(int(ri))
    r.append(int(ci))
    d.append(di)
    w.append(int(wi))

# Please write your code here.
alive = [1 for _ in range(m)]


for _ in range(t):

    

    for i in range(m):
        if alive[i] == 0:
            continue

        if d[i] == 'U':
            nr = r[i]
            nc = c[i] - 1

        elif d[i] == 'D':
            nr = r[i]
            nc = c[i] + 1
        
        elif d[i] == 'R':
            nr = r[i] + 1
            nc = c[i]
        
        else:
            nr = r[i] - 1
            nc = c[i]

        if (nr < 1) or (nr > n) or (nc < 1) or (nc > n):

            if d[i] == 'U':
                d[i] = 'D'
                

            elif d[i] == 'D':
                d[i] = 'U'
            
            elif d[i] == 'R':
                d[i] = 'L'
            
            else:
                d[i] = 'R'
        
        else:
            r[i] = nr
            c[i] = nc

    for i in range(m-1,-1,-1):

        if alive[i] == 0:
            continue

        for j in range(i-1,-1,-1):
            if alive[j] == 0:
                continue

            if r[i] == r[j] and c[i] == c[j]:

                w[i] += w[j]
                alive[j] = 0

    

v_max = 0
idx = 0
count = 0
for i in range(m):

    if alive[i] == 1:
        count += 1
        if v_max < w[i]:
            v_max = w[i]
            idx = i

print(count, v_max)






