#problem1
course_catalog = {"CS101": 'ITP', 'MATH201': 'LA', 'ENG105': 'AW'}
search_code = 'BI0101'
#course_catalog[search_code]
a = course_catalog.get(search_code)
if search_code in course_catalog:
    print(course_catalog)
else:
    print("Course not found")

if a==None:
    print('course not found')
couse_name = course_catalog.get('CS101')
print(couse_name)








#problem2
inventory={"apple": 10, "banana": 5}
inventory['apple'] += 20
inventory['orange'] = 15
del inventory['banana']
has_mangos = "mangos" in inventory
print(inventory)
print(has_mangos)

#problem3
grades = {"Math": 85, "Hisory": 92, "Physics": 78, "Programming": 95}
sum_of_scores = 0
for val in grades.values():
    sum_of_scores += val
    average_scores = sum_of_scores / len(grades)
print(sum_of_scores)
print(average_scores)

n = 0
highest_subject = ""
for subject,score in grades.items():
    if score>n:
        n = score
        highest_subject = subject
print(average_scores, highest_subject, n)

#problem4

