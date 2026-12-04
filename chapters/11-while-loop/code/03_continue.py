"""continue 指令：用 while 迴圈印出 1 到 9 的奇數。"""

i = 0
odd_list = []
while i < 10:
    i += 1
    if i % 2 == 0:
        continue
    odd_list.append(i)
print(odd_list)
