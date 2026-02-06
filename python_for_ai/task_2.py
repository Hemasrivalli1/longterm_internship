class Vehicle:
    def _init_(self, brand, model):
        self.brand = brand
        self.model = model
    def move(self):
        pass

class Car(Vehicle):
    def _init_(self, brand, model, fuel_type):
        super()._init_(brand, model)
        self.fuel_type = fuel_type
    def move(self):
        print("Car is driving on the road.")
    
class Plane(Vehicle):
    def _init_(self, brand, model, max_altitude):
        super()._init_(brand, model)
        self.max_altitude = max_altitude
    def move(self):
        print(f"Plane is flying at {self.max_altitude} feet.")

class Boat(Vehicle):
    def _init_(self, brand, model, capacity):
        super()._init_(brand, model)
        self.capacity = capacity
    def move(self):
        print(f"Boat is sailing with {self.capacity} passengers.")

class Drone(Vehicle):
    def _init_(self, brand, model, battery):
        super()._init_(brand, model)
        self.battery = battery
    def move(self):
        if self.battery > 20:
            print("Drone is hovering.")
        else:
            print("Drone battery low, cannot fly.")

car_input = input("Please enter car input:").split()
car_brand = car_input[0]
car_model = car_input[1]
car_fuel_type = car_input[2]

plane_input = input("Please enter plane input:").split()
plane_brand = plane_input[0]
plane_model = plane_input[1]
plane_max_altitude = int(plane_input[2])

boat_input = input("Please enter boat input:").split()
boat_brand = boat_input[0]
boat_model = boat_input[1]
boat_capacity = int(boat_input[2])

drone_input = input("Please enter drone input:").split()
drone_brand = drone_input[0]
drone_model = drone_input[1]
drone_battery = int(drone_input[2])

car1 = Car(car_brand, car_model, car_fuel_type)
plane1 = Plane(plane_brand, plane_model, plane_max_altitude)
boat1 = Boat(boat_brand, boat_model, boat_capacity)
drone1 = Drone(drone_brand, drone_model, drone_battery)

fleet = [car1, plane1, boat1, drone1]

active_vehicles_count = 0

for v in fleet:
    v.move()
    if isinstance(v, Car):
        active_vehicles_count +=1
    elif isinstance(v, Plane):
        if plane_max_altitude > 10000:
            active_vehicles_count +=1
    elif isinstance(v, Boat):
        if boat_capacity > 0:
            active_vehicles_count += 1
    elif isinstance(v, Drone):
        if drone_battery > 20:
            active_vehicles_count += 1

print("Active Vehicles: ", active_vehicles_count)