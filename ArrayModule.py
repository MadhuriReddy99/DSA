# ARRAY MODULE
# Scenario 2: Efficiently Storing and processing large-scale student marks using the array module
# problem statement:
# you need to store the marks of 50 students efficiently using minimal memory.
# Additionally, you want to calculate the average student marks quickly.
# Using Python lists may consumes more memory, so you decide to use the array module for better performance.
from array import array
student_marks=array('f', [89, 76, 92, 85, 78, 90, 88.5, 95, 72, 80,
 67, 85, 79, 93, 84, 91, 73, 82, 77, 88,
 94, 70, 87, 81, 83, 86, 75, 92, 78, 89,
 90, 74, 69, 95, 88, 76, 79, 94, 91, 87,
 80, 73, 78, 85, 92, 89, 77, 81, 75, 88])
average_marks = sum(student_marks)/len(student_marks)
#print(student_marks)
print(average_marks)