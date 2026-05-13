# 3-m
class Phone:
    def __init__(self,model, battary):
        self.model = model
        self.__battary = battary

    def get_battary(self):
        return self.__battary

    def set_battary(self, new_battary):
        self.__battary = new_battary

p1 = Phone('iPhone 15', 90)
print(p1.model)
print(p1.get_battary())

p1.set_battary(100)
print(p1.get_battary())
