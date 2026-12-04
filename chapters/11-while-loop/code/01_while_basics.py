"""while 迴圈：與 for 迴圈互相改寫，以及迭代次數未知的情況。"""

# for loop
for i in range(10):
    print(i, end=" ")
print()

# while loop
i = 0
while i < 10:
    print(i, end=" ")
    i += 1
print()

principal = 10000
year = 0
interest_rate = 0.01

while principal < 20000:
    principal = principal * (1 + interest_rate)
    year += 1

print(year)
