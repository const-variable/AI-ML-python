
class Car:
    def __init__(self, model, year, make, color):
        self.is_engine_on = True;
        self.model = model
        self.year = year
        self.make = make
        self.color = color
    
    def start(self): 
        self.is_engine_on = True;
        
    def stop(self):
        self.is_engine_on = False;
    
    def toggle_engine(self):
        self.is_engine_on = not self.is_engine_on;

    def show_info(self):
        print(f"Model: {self.model}, Year: {self.year}, Make: {self.make}, Color: {self.color}");

myCar = Car("Toyota Camry", 2021, "Toyota", "Blue");
myCar.show_info();
myCar.toggle_engine();
print(f"Is the engine on? {myCar.is_engine_on}");
myCar.toggle_engine();
print(f"Is the engine on? {myCar.is_engine_on}");