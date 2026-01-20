#check its pallindrome or not
name= input("Enter the  Name :")
result = name
rs = result[::-1]
is_palindrome= result == result[::-1]
print(f" palindrome={is_palindrome}")
print(f" rs={is_palindrome}")