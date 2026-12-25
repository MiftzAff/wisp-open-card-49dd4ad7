def steps(n):
 s=0
 while n>1:n=n//2 if n%2<1 else 3*n+1;s+=1
 return s
print([steps(n)for n in range(1,21)])
