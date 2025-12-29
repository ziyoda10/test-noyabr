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

2.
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
3.
def fizz_buzz(n):
    answer = []

    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:   
            answer.append("FizzBuzz")
        elif i % 3 == 0:
            answer.append("Fizz")
        elif i % 5 == 0:
            answer.append("Buzz")
        else:
            answer.append(str(i))

    return answer

assert fizz_buzz(3) == ["1", "2", "Fizz"]
assert fizz_buzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
assert fizz_buzz(15) == [
    "1", "2", "Fizz", "4", "Buzz",
    "Fizz", "7", "8", "Fizz", "Buzz",
    "11", "Fizz", "13", "14", "FizzBuzz"
]
4.
def tri_area(base, height):
    if base == 0 or height == 0:
        return 0.0

    ratio = base / height 
    count = 0             

    for i in range(1, height + 1):
        
        row_width = int(i * ratio)
        count += row_width  

    return float(count)

5.
def addition(a, b):
    return a + b
assert addition(3, 2) 
assert addition(-3, -6)
assert addition(7, 3) 
assert addition(0, 0) 
assert addition(100, -50) 
6.
def even_chars(s):
    return s[0::2]
assert even_chars("Hello") 
assert even_chars("Python 3.13") 
assert even_chars("") 
assert even_chars("a") 
assert even_chars("abcd")  
assert even_chars("programming")

7.
def reverse_words(sentence):

    words = sentence.split()

    reversed_words = words[::-1]
    return " ".join(reversed_words)

assert reverse_words("the sky is blue") 
assert reverse_words("  hello world  ") 
assert reverse_words("a good   example") 

8.
def calculate_product(s):
    numbers = [int(x) for x in s.split()]


    product = 1

    for num in numbers:
        
        if num == 0 or product == 0:
            product = 0
            break
        
        temp = 0

        for _ in range(abs(num)):
            temp += product
        
        
        if num < 0:
            temp = -temp
        
        product = temp

    print(product)
    return product

assert calculate_product("2 3 4 5 6 7 8 9 10 11") 
assert calculate_product("1 2 3") 
assert calculate_product("5") 
assert calculate_product("-2 4")
assert calculate_product("1 2 3 4") 

9.
def count_unique_values(s):
    if not s.strip():  
        return 0
    numbers = [int(x) for x in s.split()]
    
    
    unique_numbers = set(numbers)
    
    
    return len(unique_numbers)
assert count_unique_values("1 1 2 2 3 3 4 4 5 5") 
assert count_unique_values("10 20 30 10 20") 
assert count_unique_values("5") 

10.
def sum_odd_and_even(numbers):
    even_sum = 0
    odd_sum = 0
    
    for num in numbers:
        if num % 2 == 0:  
            even_sum += num
        else:             
            odd_sum += num
    
    return [even_sum, odd_sum]
assert sum_odd_and_even([1, 2, 3, 4, 5, 6]) 
assert sum_odd_and_even([-1, -2, -3, -4, -5, -6]) 
assert sum_odd_and_even([0, 0]) 










