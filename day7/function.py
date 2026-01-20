#function is block of code 

# def cal_sum(a,b):
#     sum = a+b
#     print(sum)

# cal_sum(5,10)


#length of element

# def list(mylist):
#     print(len(mylist))

# mylist=[1,2,3,4,5]
# list(mylist)

#print the elemnet of list
# def list(mylist):
#     for i in mylist:
#         print(i, end= "")
# mylist=[1,2,3,4,5]
# list(mylist)


#factorial
# n=5
# def fact(n):
#     fac=1
#     for i in range(1,n+1):
#         fac= fac*i
#     print(f"fact ={fac}")
# fact(5)


#permutation
# n=5
# r=2
# def perm(n,r):
#     facn=1
#     facr=1
#     for i in range(1,n+1):
#         facn*=i
#     for j in range(1,r+1):
#         facr*=j
#         perm= facn//facr
#     print(f"fact ={perm}")
# perm(n,r)


# def fact(n):
#     fac=1
#     for i in range(1,n+1):
#         fac= fac*i
#     return fac
# n=6
# r=5
# num=fact(n)
# d= fact(n-r)
# per=num//d
# print(per)


#combination
n = 5
r = 2
def combination(n, r):
    facn = 1
    facr = 1
    facnr = 1
    for i in range(1, n + 1):
        facn *= i
    for j in range(1, r + 1):
        facr *= j
    for k in range(1, n - r + 1):
        facnr *= k
    comb = facn // (facr * facnr)
    print(f"Combination= {comb}")
combination(n, r)

        