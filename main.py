#1. Animal nomli sinf yaratilsin. Undan Dog sinfi meros olsin. Dog sinfi sound() metodini chaqirganda “Woof!” so‘zini chiqarsin.
class Animal:
    def __init__(self, sound):
        self.sound = sound

class Dog(Animal):
    def ovozi(self):
        return f"Hayvon ovozi: {self.sound}"

it = Dog("Woof")
print(it.ovozi())
#2. Person sinfini yarating. Undan Student sinfi meros olsin. Ikkala sinfda ham info() metodi bo‘lsin. Student sinfida super() orqali ota sinf metodini chaqiring.
class Person:
    def info(self):
        return f'Talaba'
class Student(Person):
     def info(self):
         return super().info()
shaxs = Person()
talaba = Student()

print(shaxs.info()) 
print(talaba.info()) 
         
#3. Vehicle sinfini yarating. Undan Car va Bike sinflari meros olsin. Har biri uchun start() metodini yozing va turlicha xabar chiqarsin.
class Vehicle:
    def __init__(self, nomi):
        self.nomi = nomi

    def start(self):
        return f"{self.nomi} boshlandi"

class Car(Vehicle):
    def __init__(self):
        self.nomi = "Car"

class Bike(Vehicle):
    def __init__(self):
        self.nomi = "Bike"

mashina = Car()
velik = Bike()

print(mashina.start())
print(velik.start())
#4. Shape sinfida area() metodi bo‘lsin. Undan Square sinfi meros olib, area() metodini o‘zicha qayta aniqlasin (side * side).
class Shape:
    def area(self):
        return f'Taraf'
class Square(Shape):
    def __init__(self , side):
        self.side = side
    def area(self):
        return self.side * self.side
kvadrat = Square(5)
print(kvadrat.area())
#5. Employee sinfini yarating. Undan Manager sinfi meros olsin. Manager sinfi bonus nomli yangi xususiyat qo‘shsin va umumiy maoshni chiqaradigan metod yaratsin.
class Employee:
    def __init__(self , fixa,kpi):
        self.fixa=fixa
        self.kpi=kpi
    
    def oylik(self):
        return f'Oylik maosh: {self.fixa+self.fixa*self.kpi} '
class Manager(Employee):
    def __init__(self , bonus):
        self.bonus = bonus
    
    def bonusli_oylik(self):
        return f'Oylik maosh bonus bilan: {self.fixa+self.fixa*self.kpi +self.bonus} '
#6. Bird sinfida fly() metodi bo‘lsin. Undan Eagle va Penguin sinflari meros olsin. Eagle uchadi, Penguin esa “Men ucha olmayman” deb yozadi.
class Bird:
    def fly(self):
        return f'Uchish'
class Eagle(Bird):
    def fly(self):
        return f'Eagle uchadi'
class Penguin(Bird):
    def fly(self):
        return f'Penguin ucha olmaydi'
burgut = Eagle()
pinguin = Penguin()

print(burgut.fly())
print(pinguin.fly())
#7. Device sinfini yarating (brand xususiyati bilan). Undan Phone va Laptop sinflari meros olsin. Har biri specs() metodida o‘z modelini chiqaradi.
class Device:
    def __init__(self, brand):
        self.brand = brand
class Phone(Device):
    def specs(self):
        return f'Telefon brendi: {self.brand}'
class Laptop(Device):
    def specs(self):
        return f'Noutbuk brendi: {self.brand}'
    
telefon = Phone("Samsung")
noutbuk = Laptop("HP")

print(telefon.specs())
print(noutbuk.specs())
#8. Human sinfida talk() metodi bo‘lsin. Undan Teacher va Student sinflari meros olsin. Har biri talk() metodini o‘ziga xos matn bilan yozsin.
class Human:
    def __init__(self, turi):
        self.turi = turi  

class Teacher(Human):
    def __init__(self, turi, fan):
        self.turi = turi   
        self.fan = fan     

class Student(Human):
    def __init__(self, turi, sinf):
        self.turi = turi 
        self.sinf = sinf

oqituvchi = Teacher("Odam", "Matematika")
oquvchi = Student("Odam", "9-sinf")

#9.Food sinfi yarating. Undan Fruit va Vegetable sinflari meros olsin. Fruit sinfi sweet() metodini, Vegetable sinfi cook() metodini chiqarsin.
class Food:
    def __init__(self, name):
        self.name = name     

class Fruit(Food):
    def __init__(self, name, taste):
        self.name = name     
        self.taste = taste   

class Vegetable(Food):
    def __init__(self, name, method):
        self.name = name   
        self.method = method 

meva = Fruit("Olma", "Shirin")
sabzavot = Vegetable("Kartoshka", "Qovurish") 

#10. Account sinfi yarating (balance bilan). Undan SavingsAccount sinfi meros olsin. add_interest() nomli metod qo‘shib, balansga 5% foyda qo‘shsin.
#11. Animal sinfida move() metodi bo‘lsin. Undan Fish sinfi meros olsin va metodni “Men suvda suzaman” deb o‘zgartirsin.
class Animal:
    def move(self):
        return "Hayvon harakatlanadi"

class Fish(Animal):
    def move(self):
        return "Men suvda suzaman"

baliq = Fish()
print(baliq.move())
