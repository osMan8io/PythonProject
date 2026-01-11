

# class creation
class Car:
    # constructor
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    # object creation
    def car_drive(self):
        print(f'{self.color} {self.brand} is moving')

    def car_stop(self):
        print(f'{self.color} {self.brand} is stopping')


car1 = Car('BMW', 'Red')
car1.car_drive()
car1.car_stop()
print('*' * 17)

car2 = Car('Audi', 'Black')
car2.car_drive()
car2.car_stop()
print('*' * 17)


class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def introduction(self):
        print(f'My name is {self.name}, and my grade is {self.grade}')

student1 = Student('John', '100')
student1.introduction()

student2 = Student('Emma', '99')
student2.introduction()


# inheritance
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def talk(self):
        print(f'{self.name} says hello')

class Dog(Animal):
    def talk(self): # object is overridden
        print('Dog is barking')

dog = Dog('Dog', '1')
dog.talk()