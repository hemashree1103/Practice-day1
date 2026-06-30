'''n=input()
print (len(n))'''

'''n=int(input())#sum of digit
summ=0
for i in range(n):
    digit=n%10
    summ=digit+summ
    n=n//10
print(summ)'''

'''n=input() #max num
arr=set(map(int,n))
print(max(arr))'''

'''n=input() #min num
arr=set(map(int,n))
print(min(arr))'''

'''n=int(input()) #perfect number
summ=0
for i in range(1,n):
    if n%i==0:
        summ=summ+i
if summ==n:
    print('perfect number')
else:
    print('Not a perfect number')'''

'''n=int(input())#factorial count
arr=[]
count=0
for i in range(1,n+1):
    if n%i==0:
        arr.append(i)
        count+=1
print(count)'''

'''n=int(input())#armstrong
summ=0
temp=n
digits=len(str(n))
while n>0:
    digit=n%10
    summ=summ+(digit**digits)
    n=n//10
if summ==temp:
    print('armstrong')
else:
    print('not a armstrong')'''

'''n=int(input())  reverse the digit
rev=0
while n>0:
    digit=n%10
    rev=rev*10+digit
    n=n//10
print(rev)'''


'''n=int(input()) #palindrom
temp=n
rev=0
while n>0:
    digit=n%10
    rev=rev*10+digit
    n=n//10
if rev==temp:
    print('palindrome')
else:
    print('Not a palindorme')'''

'''n=int(input()) #fibonnaci series
a,b=0,1 
for i in range(n):
    print(a,end='')
    c=a+b
    a=b
    b=c'''

'''n=int(input()) # series of no.
arr=[]
for i in range (1,n,1):
    arr.append(i)
    if i%5==0:
        arr.remove(i)
print(arr)'''


        
        
        

    
    
      



    
