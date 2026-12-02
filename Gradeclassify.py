scores= str(input("Enter students' score: "))# input format is[23,45,89] 
scores= scores[1:-1] # will start from index 1 (not 0)
scores= scores.split(",") # splitted by ,
print(scores)

for x in scores:
    x=float(x)
if x>=90 :
    grade = "A"
elif 80<=x<=89:
    grade = "B"
elif 70<=x<=79:
    grade = "C"
elif 60<=x<=69:
    grade = "D"
else:
    grade = "F"
print(f"Scores: {x:.2f}, Grade: {grade}")



    
