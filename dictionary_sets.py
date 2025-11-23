band = {
    "name": "talha",
    "age": 22,
}
print(band)
band2 = dict(plant="tree", color="green")
print(band2)
print(band["age"])
print(band.keys())
print(band.values())
print(band.items())
print("name" in band)
print("age" in band2)
band["name"] = "mubeen"
print(band)
band.update({"name": "ali", "age": 30})
print(band)
print(band2.pop("plant"))
print(band2)
band2.update({'tree': "oak"})
print(band2.popitem())
print(band2)
del band["age"]
print(band)
band.update({"name": "ali", "age": 30})
band.update({"weight": 70, "height": 30})
print(band.clear())
print(band)
del band
band3 = band2.copy()
print(band3)

nums = {1, 2, 3, 4}
print(nums)
nums.add(5)
print(nums)
