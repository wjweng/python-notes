# 函數

隨著程式的功能愈來愈複雜，程式碼也愈來愈多，若程式從頭寫到尾沒有任何的段落，可讀性會愈來愈差，甚至會發現同樣的一段程式碼重覆很多遍，因為類似的功能區塊在程式中可能會一再出現。這樣的程式碼不利於多人的協作開發，即使是寫作者本身在一段時間後回來看，可能也難以一眼就掌握程式的主要架構。

函數則是用來解決如這類「段落」與「重覆」的問題，函數本身也是由一系列的程式碼所組成，主要目的有兩個：

1. 讓程式開發者可依照程式區塊的功能，包裝成較小單位的程式碼。
2. 讓重覆使用的程式區塊可以被獨立出來，以較為精簡的方式被呼叫取用。

## 函數

在此之前，我們已經使用過許多 Python 內建的函數，例如 `print()`、`input()`、`range()` 等等，以及串列的 `append()` 方法，這一章我們主要在學習開發者自定義的函數，其最基本的語法如下：

```
def 函數名稱():
    函數內容
```

函數名稱如[第 02 章](../02-variables-and-types/)〈變數的命名規則〉一般，在規則內可自由定義；函數內容則是當這個函數被呼叫時所要執行的內容。回到最一開始學習 Python 的時候，當我們想要 Python 印出一行「Hello World!」的文字時，可以直接用 `print()` 函數把想打的內容放進去，也可以將這個功能包裝成一個函數，再呼叫這個函數即可將 `print()` 的內容印出，例如：

```python
def hello():
    print("Hello World!")


hello()
```

執行結果：

```
Hello World!
```

雖然看起來程式的行數變多了，但若 `hello()` 需要在多個地方被呼叫，或是 `hello()` 內要處理的內容變多了，例如要印出多行文字，我們就只需要修改一次 `hello()` 函數的內容，即可讓所有呼叫到這個函數的地方改變執行結果。

### 呼叫時要加上括號

呼叫函數時，函數名稱後面的括號不能省略。只寫 `hello` 不會執行函數，拿到的是函數本身，印出來會像下面這樣：

```python
def hello():
    print("Hello World!")


print(hello)
```

執行結果：

```
<function hello at 0x7a6233bda2a0>
```

最後的 `0x7a6233bda2a0` 是這個函數在記憶體裡的位址，每次執行都可能不同。重點是「Hello World!」並沒有被印出來，函數的內容沒有執行。

## 傳遞一個參數（parameter）的函數

如同 `print()` 函數，函數可以根據呼叫函數時所傳遞的參數做出不同的反應，也就是這個參數不是預先可以知道，而是根據程式執行到該處時當下的狀態所決定，我們可以將這個參數傳入函數中，其語法如下：

```
def 函數名稱(參數):
    函數內容
```

定義函數時寫在括號裡的名稱叫做參數（parameter），呼叫函數時實際傳進去的值則叫做引數（argument），之後在錯誤訊息裡看到的 argument 指的就是後者。

承上例子，我們可以讓使用者輸入名字，再根據這個名字輸出訊息：

```python
def hello_to_someone(name):
    print(f"Hello {name}!")


hello_to_someone(input("What's your name? "))
```

執行結果：

```
What's your name? weijie
Hello weijie!
```

## 傳遞多個參數的函數

延伸上一節，函數也可以傳入多個參數，視需要而定，語法如下：

```
def 函數名稱(參數1, 參數2, 參數3, ...):
    函數內容
```

例如，我們不只要輸入人名，還要輸入這個人的身高、體重，這時就可以傳遞多個參數：

```python
def personal_info(name, height, weight):
    print(f"Hello {name}!")
    print(f"Your height is {height}!")
    print(f"Your weight is {weight}!")


info_name = input("What's your name? ")
info_height = input("Height? ")
info_weight = input("Weight? ")
personal_info(info_name, info_height, info_weight)
```

執行結果：

```
What's your name? weijie
Height? 180
Weight? 75
Hello weijie!
Your height is 180!
Your weight is 75!
```

傳入多個參數的用法必須注意參數的順序問題，程式並沒有辦法幫我們找出參數順序錯誤的問題，例如上例，如果呼叫函數的地方寫成：

```
personal_info(info_name, info_weight, info_height)
```

那結果就會出現不符合期待的錯誤：

```
What's your name? weijie
Height? 180
Weight? 75
Hello weijie!
Your height is 75!
Your weight is 180!
```

除了依賴開發者仔細的檢查以避免這類型的錯誤以外，我們也可以在呼叫函數時，直接將值指定給參數，如此一來參數傳入的順序就不重要了：

```
personal_info(name=info_name, weight=info_weight, height=info_height)
```

這種在呼叫時寫明參數名稱的引數，叫做關鍵字引數（keyword argument）。關鍵字引數也可以和依照位置傳入的引數混用，但依照位置傳入的引數要寫在前面，例如以下的寫法會出錯：

```
personal_info(name=info_name, info_height, info_weight)
```

錯誤訊息的最後一行如下：

```
SyntaxError: positional argument follows keyword argument
```

正確的寫法是把依照位置傳入的引數寫在前面，關鍵字引數寫在後面，例如第一個引數依照位置傳給 `name`，身高與體重用關鍵字引數指定：

```
personal_info(info_name, weight=info_weight, height=info_height)
```

執行結果與一開始依照順序傳入時相同：

```
What's your name? weijie
Height? 180
Weight? 75
Hello weijie!
Your height is 180!
Your weight is 75!
```

### 引數的個數要對

呼叫函數時傳入的引數比參數少，Python 不會自己補上，而是直接報錯。例如以下少傳了體重：

```python
def personal_info(name, height, weight):
    print(f"Hello {name}!")
    print(f"Your height is {height}!")
    print(f"Your weight is {weight}!")


personal_info("weijie", 180)
```

錯誤訊息的最後一行如下，告訴我們缺少了一個叫做 `weight` 的引數：

```
TypeError: personal_info() missing 1 required positional argument: 'weight'
```

## 參數預設值

我們可以給參數加上預設值，承上例，假如我們再加上一項出生地的資料，也知道程式的使用者大多數都是出生在台灣，我們可在 birthplace 參數加上預設值為「Taiwan」，調用這個函數時，便可以不用每次都傳入此參數。以下的例子第一次呼叫時使用預設參數，第二次呼叫時不使用預設參數：

```python
def personal_info(name, height, weight, birthplace="Taiwan"):
    print(f"Hello {name}!")
    print(f"Your height is {height}!")
    print(f"Your weight is {weight}!")
    print(f"Your birthplace is {birthplace}")


# 使用預設參數
personal_info(name="小明", height=176, weight=60)

# 不使用預設參數
personal_info(name="小華", height=160, weight=55, birthplace="Japan")
```

執行結果：

```
Hello 小明!
Your height is 176!
Your weight is 60!
Your birthplace is Taiwan
Hello 小華!
Your height is 160!
Your weight is 55!
Your birthplace is Japan
```

需要注意的是提供預設值的參數要集中在函數傳入參數的右方，因此以下的寫法在執行時是會出錯的：

```python
def personal_info(name, height, birthplace="Taiwan", weight):
    print(f"Hello {name}!")
    print(f"Your height is {height}!")
    print(f"Your weight is {weight}!")
    print(f"Your birthplace is {birthplace}")
```

錯誤訊息的最後一行如下：

```
SyntaxError: parameter without a default follows parameter with a default
```

## 函數回傳值

到目前為止，我們所定義的函數都沒有定義回傳值，若用一個變數去接收函數的回傳值，會得到回傳值為 `None`。例如：

```python
def hello():
    print("Hello World!")


result = hello()
print(result)
```

執行結果：

```
Hello World!
None
```

`hello()` 裡的 `print()` 只是把文字印在螢幕上，並沒有把任何值交回給呼叫它的地方，因此 `result` 拿到的是 `None`。

在函數結束前使用 return 語法，可將函數執行的結果，以數值、字串、串列等等的形式回傳給主程式使用，以下範例把傳入函數的個人資料包裝成串列回傳。

```python
def personal_info(name, height, weight, birthplace="Taiwan"):
    print(f"Hello {name}!")
    print(f"Your height is {height}!")
    print(f"Your weight is {weight}!")
    print(f"Your birthplace is {birthplace}")
    return [name, height, weight, birthplace]


personal_info_list = personal_info(name="小明", height=176, weight=60)
print(personal_info_list)
```

執行結果：

```
Hello 小明!
Your height is 176!
Your weight is 60!
Your birthplace is Taiwan
['小明', 176, 60, 'Taiwan']
```

注意函數執行到 return 時就會立即結束，寫在 return 後面的程式碼不會被執行。

---

這一章我們學會了自定義函數，用參數讓函數根據傳入的值做出不同的反應，用預設值省略常用的引數，再用 return 把結果交回主程式。呼叫函數出錯時，可以先檢查引數的個數與順序是不是跟參數對得上，拿到 `None` 時則可以確認函數裡有沒有寫 return。

## 本章程式碼

- [GitHub](./code/) — 本章所有可執行範例
<!-- only:github,web -->
- [在 Colab 開啟](https://colab.research.google.com/github/wjweng/python-notes/blob/main/notebooks/12-functions.ipynb) — 用 Google 帳號登入就能執行，可以複製一份留在自己的雲端硬碟
<!-- /only -->
<!-- only:github,colab -->
- [在瀏覽器直接執行](https://wjweng.github.io/python-notes/web/12-functions.html) — 不用登入，開啟就能改程式碼看結果
<!-- /only -->

<!-- 方格子專用版（貼方格子時從這裡複製）：https://wjweng.github.io/python-notes/vocus/12-functions.html -->
