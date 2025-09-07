def fare_calc():
    sum=0
    for i in range(len(trip)):
        a=50+(10*trip[i])
        print("Trip ",i,"=$",a)
        sum+=a
    print("Total fare=$",sum)
trip=list(map(int,input().split()))
fare_calc()
