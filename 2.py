class PalindromeNumber:
    def is_palindrome(self, num: int):
        if num < 0:
            return False
        return str(num) == str(num)[::-1]



palindrome = PalindromeNumber()
print(palindrome.is_palindrome(121)) 
print(palindrome.is_palindrome(-121))  
print(palindrome.is_palindrome(10))    
