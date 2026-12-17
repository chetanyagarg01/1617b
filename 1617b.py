t=int(input())
for i in range (t): 
    n=int(input())
    a=0
    b=0
    c=1
    if n%2==0:
        a=(n-1)//2
        b=((n-1)//2)+1 
        print (a, b, c)
    elif (n%2!=0) and ((n-1)%4==0): 
        a=((n-1)//2)+1 
        b=((n-1)//2)-1 
        print (a,b,c)
    else: 
        a=((n-1)//2)+2 
        b=((n-1)//2)-2 
        print (a,b,c)




