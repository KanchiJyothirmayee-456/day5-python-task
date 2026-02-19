"""# print 1-100 numbers
num = 1
while num<101:
    print(num)
    num+=1 """
"""# print even numbers between 10-40
num = 10
while num<41:
    print(num)
    num+=2 """

""" # print odd numbers between 10-40
num = 1
while num<51:
    print(num)
    num+=2 """

"""# find which even or odd from list of numbers
lst=[12,7,9,4,3]
i=0
while i<len(lst):
    if lst[i]%2==0:
        print(lst[i],"is even")
    else:
        print(lst[i],"is odd")

    i+=1 """
#sum of even numbers upto 'n'
n=5
s=0
i=2
while i<=n:
    s+=i
    i+=2
print(s)
    
