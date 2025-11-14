class SumCalculator:
    def __init__(self, n):
        self.n = n

    def calculate_sum(self):
        return sum(range(1, self.n + 1))

n = int(input())
calc = SumCalculator(n)
print("Yigindi:", calc.calculate_sum())



class Animal:
    def sound(self):
        return "Some sound"


class Cat(Animal):
    def sound(self):
        return "Meow"


class Dog(Animal):
    def sound(self):
        return "Woof"



animal_type = input().strip()

if animal_type == "Cat":
    animal = Cat()
elif animal_type == "Dog":
    animal = Dog()
else:
    animal = Animal()

print(animal.sound())



words = ["code", "python", "map", "developer", "ai"]

long_words = list(filter(lambda w: len(w) > 5, words))

print(long_words)



words = ["ibrohim", "dilnura", "islom", "ziyoda"]
reversed_words = list(map(lambda w: w[::-1], words))
print(reversed_words)


class TextAnalyzer:
    def __init__(self, text):
        self.text = text

    def length(self):
        return len(self.text)


text = input()
analyzer = TextAnalyzer(text)
print(analyzer.length())



