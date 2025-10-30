# class
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self, cry):
        return f"{self.name}の鳴き声は{cry}"

# 子クラス（継承）
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def speak(self, cry="ワンワン"):
        return f"{self.name}（{self.breed}）の鳴き声は{cry}！"

dog = Animal("Dog")
dog_info = dog.speak("ワンワン")
print(dog_info)

cat = Animal("Cat")
cat_info = cat.speak("ニャーニャー")
print(cat_info)

dog2 = Dog("Dog", "犬")
dog2_info = dog2.speak()
print(dog2_info)