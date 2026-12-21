student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}
student_grades={}
for i,j in student_scores.items():
    if j>=91 and j<=100:
        student_grades[i]="Outstanding"
    elif j>=81 and j<=90:
        student_grades[i]="Exceeds Expectations"
    elif j>=71 and j<=80:
        student_grades[i]="Acceptable"
    else:
        student_grades[i]="Fail"
print(student_grades)
        
    