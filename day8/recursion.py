# recursion

#print number 1 to 10 by using recursion
# def print_numbers(n):
#     if n > 10:
#         return
#     print(n)
#     print_numbers(n + 1)
# print_numbers(1)


#Return the sum of first n natural numbers using recursion.
# def sum_natural(n):
#     if n <= 0:
#         return 0
#     return n + sum_natural(n- 1)
# print("Sum of first n natural numbers:", sum_natural(5))


#factorial using recursion
# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * factorial(n - 1) 
# print(factorial(5))


#permutation
# n=5
# r=2
# def perm(n,r):
#     if r == 0:
#      return 1
#     return n * perm(n - 1,r - 1)
# print(perm(5,3))

#combination
# n=5
# n=5
# r=2
# def comb(n ,r):
#     if r == 0 or r == n:
#      return 1
#     return n * comb(n - 1,r - 1)+ comb(n-1,r)
# print(comb(5,3))















# def fibonacci(n):
#     """Return the nth Fibonacci number using recursion."""
#     if n <= 0:
#         return 0
#     elif n == 1:
#         return 1
#     return fibonacci(n - 1) + fibonacci(n - 2)

# # Example usage:
# if __name__ == "__main__":
#     print("Factorial of 5:", factorial(5))
#     print("Fibonacci of 6:", fibonacci(6))  
