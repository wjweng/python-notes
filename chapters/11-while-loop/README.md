# while 迴圈

另一種迴圈的形式是 while 迴圈，和 for 迴圈常常可以達到相同的功能，差別在於 for 迴圈是在一定的範圍內迭代，例如從 1 到 100，或是串列裡的每一個元素；而 while 迴圈是一個條件判斷的迴圈，當滿足這個條件就執行迴圈的內容，不滿足時就跳出迴圈。

## while 迴圈

while 迴圈的基本語法如下，只要滿足 condition1 條件，就重覆執行 A 區塊程式：

```
while condition1:
    Do A
```

while 迴圈和 for 迴圈常常是可以互相改寫，並沒有一定的寫作準則，例如以下的例子，想要印出從 0 到 9 的整數，使用 for 迴圈和 while 迴圈都可以達到一樣的目的。

使用 for 迴圈：

```python
# for loop
for i in range(10):
    print(i, end=" ")
```

使用 while 迴圈：

```python
# while loop
i = 0
while i < 10:
    print(i, end=" ")
    i += 1
```

執行結果：

```
0 1 2 3 4 5 6 7 8 9
```

但在一些情況下，例如需要迭代的次數未知，或是某些條件是透過與使用者的互動才會產生，那使用 while 迴圈會更適合一些。

以下範例展示，假設我們在銀行存入 10000 元，年利率為 1%，至少需要經過多少年才能將本金翻倍，由於「多少年」是未知數，但我們知道條件是「本金翻倍」，因此這裡適合使用 while 迴圈：

```python
principal = 10000
year = 0
interest_rate = 0.01

while principal < 20000:
    principal = principal * (1 + interest_rate)
    year += 1

print(year)
```

執行結果顯示 70 年才能將本金翻倍。

```
70
```

另一個例子簡單展示一個和使用者互動的例子，當使用者輸入「q」時，跳出迴圈：

```python
input_chr = ""
while input_chr != "q":
    input_chr = input("輸入q結束：")
```

執行結果：

```
輸入q結束：a
輸入q結束：f
輸入q結束：e
輸入q結束：g
輸入q結束：q
```

## 巢狀 while 迴圈（Nested while loop）

和 for 迴圈一樣，while 迴圈也允許巢狀迴圈，其語法如下：

```
while condition1:
    while condition2:
        Do something
```

引用在[第 10 章](../10-advanced-for-loop/)〈巢狀 for 迴圈〉裡九九乘法表的例子，使用 while 迴圈我們也可以這樣寫：

```python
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
```

執行結果：

```
1*1=1    1*2=2    1*3=3    1*4=4    1*5=5    1*6=6    1*7=7    1*8=8    1*9=9
2*1=2    2*2=4    2*3=6    2*4=8    2*5=10   2*6=12   2*7=14   2*8=16   2*9=18
3*1=3    3*2=6    3*3=9    3*4=12   3*5=15   3*6=18   3*7=21   3*8=24   3*9=27
4*1=4    4*2=8    4*3=12   4*4=16   4*5=20   4*6=24   4*7=28   4*8=32   4*9=36
5*1=5    5*2=10   5*3=15   5*4=20   5*5=25   5*6=30   5*7=35   5*8=40   5*9=45
6*1=6    6*2=12   6*3=18   6*4=24   6*5=30   6*6=36   6*7=42   6*8=48   6*9=54
7*1=7    7*2=14   7*3=21   7*4=28   7*5=35   7*6=42   7*7=49   7*8=56   7*9=63
8*1=8    8*2=16   8*3=24   8*4=32   8*5=40   8*6=48   8*7=56   8*8=64   8*9=72
9*1=9    9*2=18   9*3=27   9*4=36   9*5=45   9*6=54   9*7=63   9*8=72   9*9=81
```

內層迴圈跑完時 `j` 已經是 10，因此外層每一輪結束前要用 `j = 1` 把它重設回 1。少了這一行，下一輪進到內層時 `j < 10` 一開始就不成立，內層迴圈不會執行，結果只會印出第一列，後面都是空行。

## 無窮迴圈

無窮迴圈指的就是永遠不會停止的迴圈。使用無窮迴圈通常有其目的，例如程式要隨時監控外界訊號的中斷或使用者的輸入，來決定要做出什麼樣的反應，如果不是，常常是程式寫錯了，設定了一個永遠不會被違背的條件，讓程式永遠停在迴圈內無法往下執行，寫作時必須特別注意。

最簡單的一個無窮迴圈可以這樣寫，但我這邊加上註解，因為一旦真的這樣寫，程式就永遠卡住，必須試試 `Ctrl + C` 或是停止直譯器來終止程式運行。

```python
# while True:
#     Do something
```

### 忘了更新條件裡的變數

寫錯而造成的無窮迴圈，常常是忘了在迴圈裡更新條件用到的變數。例如前面印出 0 到 9 的例子，如果漏掉 `i += 1`，`i` 會一直是 0，`i < 10` 永遠成立，程式就會不停印出 0：

```python
# 少了 i += 1，這段程式不會停止
# i = 0
# while i < 10:
#     print(i)
```

在終端機執行時，按下 `Ctrl + C` 可以中斷程式，錯誤訊息的最後一行如下：

```
KeyboardInterrupt
```

## break 指令

while 迴圈和 for 迴圈一樣，也可搭配 break 指令來使用，其基本語法如下，表示在 while 迴圈內，當滿足了 condition2 的條件後，可以在執行完 B 區塊程式後直接跳出迴圈：

```
while condition1:
    Do A
    if condition2:
        Do B
        break
    Do C
```

以前面和使用者互動的例子來說，結合無窮迴圈與 break 指令，我們也可以這樣寫：

```python
while True:
    input_chr = input("輸入q結束：")
    if input_chr == "q":
        break
```

## continue 指令

while 迴圈也可以搭配 continue 指令來使用，其基本語法如下，表示當滿足了 condition2 的條件之後，可以在執行完 B 區塊程式後直接進入下一個迴圈，而不執行 C 區塊程式：

```
while condition1:
    Do A
    if condition2:
        Do B
        continue
    Do C
```

在[第 10 章](../10-advanced-for-loop/)〈continue 指令〉，我們使用 for 迴圈和 continue 指令，來印出 `range()` 範圍內的奇數，同樣也可以用 while 迴圈來改寫：

```python
i = 0
odd_list = []
while i < 10:
    i += 1
    if i % 2 == 0:
        continue
    odd_list.append(i)
print(odd_list)
```

執行結果：

```
[1, 3, 5, 7, 9]
```

注意 `i += 1` 要寫在 continue 之前。continue 會直接回到迴圈開頭，如果把 `i += 1` 寫在 continue 後面，`i` 一開始的 0 是偶數，執行 continue 之後就再也不會增加，迴圈便停不下來。

## else 指令

else 指令是使 while 迴圈在條件不滿足後，執行另一個程式區塊，其基本語法如下，當 condition1 滿足時，執行 A 區塊程式，一旦 condition1 條件不滿足後，就執行 B 區塊程式，再結束 while 迴圈：

```
while condition1:
    Do A
else:
    Do B
```

在上面 continue 指令的例子中，我們可以多加一個 else 指令，做為 while 迴圈結束時的提示訊息：

```python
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
```

執行結果：

```
End of counting odd number to 9
[1, 3, 5, 7, 9]
```

這個例子裡沒有 break，所以 else 區塊一定會執行，效果跟直接寫在迴圈後面一樣。如同[第 10 章](../10-advanced-for-loop/)〈for … else〉提到的，迴圈被 break 跳出時 else 區塊會被跳過，while 迴圈的 else 也是如此。

---

這一章我們學會了用 while 迴圈在條件成立時重複執行程式，適合迭代次數事先未知的情況，也看到 break、continue 與 else 在 while 迴圈裡的用法跟 for 迴圈相同。程式卡在迴圈裡停不下來時，可以先檢查條件用到的變數有沒有在迴圈裡更新，以及更新的那一行會不會被 continue 跳過。

## 本章程式碼

- [GitHub](./code/) — 本章所有可執行範例
<!-- only:github,web -->
- [在 Colab 開啟](https://colab.research.google.com/github/wjweng/python-notes/blob/main/notebooks/11-while-loop.ipynb) — 用 Google 帳號登入就能執行，可以複製一份留在自己的雲端硬碟
<!-- /only -->
<!-- only:github,colab -->
- [在瀏覽器直接執行](https://wjweng.github.io/python-notes/web/11-while-loop.html) — 不用登入，開啟就能改程式碼看結果
<!-- /only -->

<!-- 方格子專用版（貼方格子時從這裡複製）：https://wjweng.github.io/python-notes/vocus/11-while-loop.html -->
