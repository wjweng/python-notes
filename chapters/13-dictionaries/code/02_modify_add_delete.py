"""修改、增加與刪除字典元素。"""

cities_dict = {"台北": 2531659, "新北": 4011586, "桃園": 2272452, "台中": 2814422, "台南": 1863435, "高雄": 2746939}

cities_dict["台北"] = 2530000
print(cities_dict)

cities_dict["新竹"] = 452665
print(cities_dict)

del cities_dict["新竹"]
print(cities_dict)

del_value = cities_dict.pop("高雄")
print(del_value)
print(cities_dict)
