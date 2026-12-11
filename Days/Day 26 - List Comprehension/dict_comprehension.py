import random
names = ["Alex","Simon","Aya","Cloe","Alessandra","Antonia"]

student_scores= {student:random.randint(1,100) for student in names}

# DICT COMPREHENSION: {new_key:new_value for (key,value) in dict.items() if test}
passed_students = {student:score for (student,score) in student_scores.items() if score >= 60}
print(passed_students)

# DATAFRAME COMPREHENSION {new_key:new_value for (index, row) in df.iterrows()}