"""函數回傳值：沒有 return 時回傳 None，用 return 把結果交回主程式。"""


def hello():
    print("Hello World!")


result = hello()
print(result)


def personal_info(name, height, weight, birthplace="Taiwan"):
    print(f"Hello {name}!")
    print(f"Your height is {height}!")
    print(f"Your weight is {weight}!")
    print(f"Your birthplace is {birthplace}")
    return [name, height, weight, birthplace]


personal_info_list = personal_info(name="小明", height=176, weight=60)
print(personal_info_list)
