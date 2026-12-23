class employee:
    def __init__(self,name,basic_salary):
        self.name=name
        self.basic_salary=basic_salary
    def calculate_salary(self):
        pass
class developer(employee):
    def calculate_salary(self):
        total=self.basic_salary+(self.basic_salary*20/100)
        print(self.name,total)
class manager(employee):
    def calculate_salary(self):
        total=self.basic_salary+(self.basic_salary*30/100)
        print(self.name,total)
class intern(employee):
    def calculate_salary(self):
        total=self.basic_salary+2000
        print(self.name,total)
d=developer("vignesh",20000)
m=manager("raja",30000)
i=intern("dhinesh",10000)
d.calculate_salary()
m.calculate_salary()
i.calculate_salary()