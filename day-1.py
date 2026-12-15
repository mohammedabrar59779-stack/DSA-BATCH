'''n=5
for i in range(n):
    print("*"*i)


n=5
for i in range(n):
      for j in range(n-i):
            print("*",end="")
      print()'''

n=8
for i in range(1,n):
      print(' '*(n-i)+'* '*i)


n=8
for i in range(n,0,-1):
      print(' '*(n-i)+'* '*i)


n=8
for i in range(n):
      print(' '*(n-i)+'* '*i)
for i in range(n-2,0,-1):
      print(' '*(n-i)+'* '*i)
