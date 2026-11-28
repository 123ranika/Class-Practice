def print_highest_mark(marks):
    print(max(marks))

def highest_mark(marks):
    return max(marks)
marks = [78, 92, 85]
print_highest_mark(marks)
top = highest_mark(marks)
print(top+5)

s= "hi crystal"
print(s.capitalize())
#find(substring, begin, end)
print(s.find("crystal"),0,7)
print(s.lower())
print(s.upper())
print(s.startswith("crystal",3))
print(s.split(' '))
a = "Hi {name}, you are {age} years old"
print(s.format(name="Anila", age=25))