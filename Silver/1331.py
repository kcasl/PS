import sys
input = sys.stdin.readline

board = [[0]*6 for _ in range(6)]
path_list = []
valid = True

for i in range(36):
    path = input().strip()
    path_list.append(path)

    x = ord(path[0]) - 65
    y = int(path[1]) - 1

    if board[x][y] == 1:
        valid = False
    else:
        board[x][y] = 1

for i in range(36):
    start = path_list[i]
    end = path_list[(i+1) % 36]

    dx = abs(ord(start[0]) - ord(end[0]))
    dy = abs(int(start[1]) - int(end[1]))

    if not ((dx == 1 and dy == 2) or (dx == 2 and dy == 1)):
        valid = False
        break

if valid:
    print("Valid")
else:
    print("Invalid")