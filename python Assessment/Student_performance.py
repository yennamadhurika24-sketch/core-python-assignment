def calculate_avg(marks):
    return sum(marks)/len(marks)

n=int(input("Enter no.of students="))
students={}
for i in range(n):
    name=input('Enter name:')
    marks=list(map(int,input(f"Enter marks of {name}:").split(",")))
    students[name]=marks
avg={}
for name,marks in students.items():
    avg[name]=calculate_avg(marks)
print("\nAverage Marks:",avg)
top_std=max(avg,key=avg.get)
print("Top Performer=",top_std)
    
    