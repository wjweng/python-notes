"""巢狀 while 迴圈：九九乘法表。"""

# nested while loop
i = 1
j = 1
while i < 10:
    while j < 10:
        print(f"{i}*{j}={i*j:<4}", end=" ")
        j += 1
    i += 1
    j = 1
    print()
