"""參數預設值：呼叫時可以省略有預設值的參數。"""


def personal_info(name, height, weight, birthplace="Taiwan"):
    print(f"Hello {name}!")
    print(f"Your height is {height}!")
    print(f"Your weight is {weight}!")
    print(f"Your birthplace is {birthplace}")


# 使用預設參數
personal_info(name="小明", height=176, weight=60)

# 不使用預設參數
personal_info(name="小華", height=160, weight=55, birthplace="Japan")
