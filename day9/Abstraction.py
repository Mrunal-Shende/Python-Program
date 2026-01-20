#Abstraction means showing necessary information rather than backend working
class car:
    def __init__(self, clutch, acc, brake):
        self.clutch = clutch
        self.acc = acc
        self.brake = brake
    def start(self):   
        self.clutch = True
        self.acc = False
        self.brake = True
        print("car is Moving....")
    def stop(self):   
        self.clutch = False
        self.acc = False
        self.brake = True
        print("car has stopped....")
ferrari = car(True, False,False)
ferrari.start()
ferrari= car(False, False,True)
ferrari.stop()
