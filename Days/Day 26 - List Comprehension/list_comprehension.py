numbers=[1,2,3]
new_numbers = [n+1 for n in numbers]

name = "Simone"
new_list = [letter for letter in name]


nums = range(1,5)
new_nums = [i*2 for i in nums]

names = ["Alex","Beth","Caroline","Simone","Aya"]

names_upper = [name.upper() for name in names if len(name)>5]

f = open("file.txt")
file = f.read()
numbers = [int(letter) for letter in file if (letter != "\n" and letter != " ")]
numbers2 = [1,2]

result = [num for num in numbers if num in numbers2]
print(result)
