#single inheritance
class bird:
    def eat(self):
        print("bird eating and drinking water")

class parrot(bird):
    def sound(self):
        print("parrot sound good")
a=bird()
a.eat()
b=parrot()
b.sound()


#multiple inheritance
class father():
    def agri(self):
        print("land of 700 sq fit")

class mother():
    def money(self):
        print("20 lakhs")

class son(father,mother):
    def car(self):
        print("BMW")

f=father()
f.agri()

m=mother()
m.money()

s=son()
s.car()
s.agri()
s.money()

#multilevel inheritance
class grandfather():
    def appartment(self):
        print("2 appartments ")

class father(grandfather):
    def land(self):
        print("2000 sq fit ")

class son(father):
    def house(self):
        print("4 Bhk , 2 Bhk")

s=son()
s.house()
s.land()

#hierarchical inheritance

class mother():
    def jewelry(self):
        print("gold jewelry , sliver jewelry")

class youngerdaughter(mother):
    def jewelry(self):
        print("gold jewelry , sliver jewelry")

class elderdaughter(mother):
    def jewelry(self):
        print("gold jewelry , sliver jewelry")

c=mother()
c=youngerdaughter()
c=elderdaughter()

c.jewelry()


#method overriding
# it means it have different class name but have same method
class company():
    def document(self):
        print("selininum file")


class office():
    def document(self):
        print("python file")

class school():
    def document(self):
        print("rank report")

c=company()
c.document()
o=office()
o.document()
s=school()
s.document()


#super class

class office:
    def __inti__(self,name):
        self.name=name

class person(office):
    def __inti__(self,name,age,gender):
        self.age=age
        self.gender=gender

p=person(name="fazi",age=22,gender="female")
print(p.name)
print(p.age)
print(p.gender)