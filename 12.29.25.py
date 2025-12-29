1.
def two_sum(nums, target):
    seen = {}

    for i in range(len(nums)):
        num = nums[i]
        needed = target - num

        if needed in seen:
            return [seen[needed], i]

        seen[num] = i
assert two_sum([2, 7, 11, 15], 9) 
assert two_sum([3, 2, 4], 6)
assert two_sum([3, 3], 6)  


2.
def longest_common_prefix(strs):
    if not strs:
        return ""

    number = strs[0]

    for word in strs[1:]:
        while not word.startswith(prefix):
            number = number[:-1]
            if number == "":
                return ""
    return number


3.
def remove_duplicates(nums):
    if not nums:
        return 0

    k = 1  

    for i in range(1, len(nums)):
        if nums[i] != nums[i - 1]:
            nums[k] = nums[i]
            k += 1

    return k


4.
def reverse_integers(x):
    s = str(x)
    if s[0] == '-':
        s = s[1:]
    s = s.replace("0", "")
    reversed_num = s[::-1]
    return int(reversed_num)
assert reverse_integers(123) == 321
assert reverse_integers(-123) == 321
assert reverse_integers(120) == 21
assert reverse_integers(-1050) == 51


5.
def addition(a, b):
    return a + b
assert addition(3, 2) 
assert addition(-3, -6)
assert addition(7, 3) 
assert addition(0, 0) 
assert addition(100, -50)



6.
def remove_element(nums, delete):
    k = 0  

    for i in range(len(nums)):
        if nums[i] != delete:
            nums[k] = nums[i]
            k += 1

    return k



7.
def plus_one(digits):

    s = "".join(str(d) for d in digits)

    s = list(s)
    i = len(s) - 1

    carry = True

    while i >= 0 and carry:
        if s[i] != '9':
            s[i] = chr(ord(s[i]) + 1) 
            carry = False
        else:
            s[i] = '0'   
        i -= 1

    if carry:
        s.insert(0, '1')


    return [int(x) for x in s]
assert plus_one([1,2,3]) == [1,2,4]
assert plus_one([4,3,2,1]) == [4,3,2,2]
assert plus_one([9]) == [1,0]
assert plus_one([9,9]) == [1,0,0]


8.
class PalindromeWord:
    def is_palindrome(self, word: str):
        if word < 0:
            return False
        return str(word) == str(word)[::-1]



palindrome = PalindromeWord()
assert(palindrome.is_palindrome(121)) 
assert(palindrome.is_palindrome(-121))  
assert(palindrome.is_palindrome(10))


9.
def contains_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False


10.
def add_digits(num):
    while num >= 10: 
        total = 0
        while num > 0:
            total += num % 10 
            num //= 10       
        num = total
    return num

assert add_digits(38)
assert add_digits(0) 
assert add_digits(9) 
assert add_digits(199) 










