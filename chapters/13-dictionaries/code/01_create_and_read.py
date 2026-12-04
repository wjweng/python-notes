"""字典：建立、讀取，以及用 in 與 get() 處理不存在的鍵。"""

cities_dict = {"台北": 2531659, "新北": 4011586, "桃園": 2272452, "台中": 2814422, "台南": 1863435, "高雄": 2746939}
print(cities_dict)

cities_list = ["台北", "新北", "桃園", "台中", "台南", "高雄"]
print(cities_list[0])
print(cities_dict["台北"])

# 鍵重複時，後面的值會蓋掉前面的
print({"台北": 2531659, "台北": 2530000})

print("新竹" in cities_dict)
print(cities_dict.get("新竹"))
print(cities_dict.get("新竹", 0))
print(cities_dict.get("台北", 0))
