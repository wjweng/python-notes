"""自定義函數：定義與呼叫，以及漏了括號時得到的是函數本身。"""


def hello():
    print("Hello World!")


hello()

# 沒有加括號，不會執行函數
print(hello)
