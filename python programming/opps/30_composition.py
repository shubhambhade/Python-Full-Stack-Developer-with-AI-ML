class Engine:
    def __init__(self):
        self.power ="125kw"
    def engine_functionality(self):
        print("engine functionalities")

class Car:
    def __init__(self):
        self.engine = Engine()

    def use_enigine_functionality(self):
        print("car required engine functionalities")
        self.engine.engine_functionality()
        print("power : ",self.engine.power)

car = Car()
car.use_enigine_functionality()