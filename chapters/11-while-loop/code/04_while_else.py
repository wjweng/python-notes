"""while … else：迴圈條件不成立後執行 else 區塊。"""

i = 0
odd_list = []
while i < 10:
    i += 1
    if i % 2 == 0:
        continue
    odd_list.append(i)
else:
    print(f"End of counting odd number to {i-1}")
print(odd_list)
