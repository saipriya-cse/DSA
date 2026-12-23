class Dog:
    def sound(self):
        print("barking")
class Cat:
    def sound(self):
        print("meow")
class Duck:
    def sound(self):
        print("bake")
def make_sound(animals):
    animals.sound()
d=Dog()
c=Cat()
du=Duck()
make_sound(d)
make_sound(c)
make_sound(du)

