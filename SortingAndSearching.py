# LISTS
#scenario 1: Sorting and Searching Student Marks with Names
#Problem: You have a list of students with their marks, and you want to sort them in ascending order and find the topper.

students = [("Akhik", 89), ("Meera", 76), ("Raj", 92), ("Sai", 85)]
sorted_students = sorted(students, key=lambda x:x[1], reverse=True) # here we have taken second element is marks thats why we use key=lambda x:x[1]
print(sorted_students)
print("Topper:", sorted_students[0]) # Finding Topper