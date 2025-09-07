def book(n):
    if n not in booked_seats:
        booked_seats.append(n)

def cancel(n):
    if n in booked_seats:
        cancel_seats.append(n)
        booked_seats.remove(n) 
    
m=int(input("Total seats="))
booked_seats=list(map(int,input("booked_seats=").split(",")))
b=int(input("book_seat="))
c=int(input("cancel_seat="))
cancel_seats=[]
book(b)
cancel(c)

a=[]
for i in range(1,m+1):
    if i not in booked_seats and i not in cancel_seats:
        a.append(i)
print("Available seats=",a)
    