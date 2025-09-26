class Dog:
    def speak(self):
        return "boww"
class cat:
    def speak(self):
        return "meow"
class Duck:
    def speak(self):
        return "quack"
def make_sound(animal):
    return animal.speak()
d=Dog()
c=cat()
e=Duck()
print(make_sound(d))
print(make_sound(c))
print(make_sound(e))
print()
print(d.speak())
print(d.speak())
print(d.speak())
