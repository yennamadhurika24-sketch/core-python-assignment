def feedback():
    c=0
    if len(l1)>0:
        for i in l1:
            if i==4 or i==5:
                c+=1
        return (c/len(l1))*100
    else:
        return "No feedback"

l1=list(map(int,input().split()))

print("Poitive feedback=",round(feedback(),2))