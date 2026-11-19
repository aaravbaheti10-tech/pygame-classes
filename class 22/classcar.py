class Car:
    def __init__(self,brandvalue,modelvalue,yearvalue):
        self.brand = brandvalue
        self.model = modelvalue
        self.year = yearvalue
        print("car has been made")
    def start(self):
        print(self.brand,self.model,"is driving")
    def brake(self):
        print(self.brand,"has stopped")
lambo =Car("lamborghini","aventador","2011")
buggati = Car("buggati","veyron","2005")
lambo.start()
buggati.start()