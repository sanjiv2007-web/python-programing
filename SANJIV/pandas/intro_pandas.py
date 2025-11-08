import pandas as pd

print(pd.Series([10,20,30,40]))

marks = pd.Series([90,80,85] ,index=["tamil","bob","charlie"])
print(marks)

print(marks["bob"])

print(marks+5)

print("average marks:",marks.mean())
print("total marks:", marks.sum())
print("highest mark:",marks.max())

student_marks = pd.Series({"tamil":90,"bob":80,"charlie":80})
print(student_marks)

print(student_marks["charlie"])
