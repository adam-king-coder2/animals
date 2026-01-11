class Animal:
    def __init__ (self,legs,sound):
        self.legs = legs
        self.sound= sound
        

    def fly (self):
       print(self.sound , ' is making sound') 

    def run (self):
        print(self.legs, ' is running')

Animal1 = Animal('bird','bird')
Animal2 = Animal('tiger','runing')

Animal1.fly()
Animal2.run()