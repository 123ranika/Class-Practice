colors=["White","Green","red","Blue"]
print(colors)
print(colors[1])
print(colors[-1])
#slicing
numbers=[1,2,12,4,5,6,7,8,9]
print(numbers[1:5]) 
'''count will start from 2nd index and it will show upto 5th element not index 5.
here 1= start index
5= How many elements will be printed'''
'''assigning to slice
numbers[1:1]=[10,11]
numbers[1:2]=[10,11]
numbers[1:3]=[10,11], [x,y] ekhane x= starting index, y= jei indext theke baki gula print hobe'''
numbers[1:4]=[10,11] # start from index 1 and rest of the values will print from index 4 upto end
print(numbers)
# append (add at the end)
List = [12,23,45,67,89]
L2=[1,2,3]
List.append(10)
print(List)
L3=List+L2
print(L3)
# put values from List onto L2
L2.extend(List)
print(L2)
string=['Hello']