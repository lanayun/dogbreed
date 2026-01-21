class dog:
    spec = "good dog"

    def __init__(self, name, age):

        self.name = name
        self.age = age
    def say(self):
        print(F"{self.name} is {self.age} old")



dog1 = dog("donut",3)
dog2 = dog("auuuuu",7)
