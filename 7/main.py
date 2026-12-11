from Customer import Customer
from Bike import Bike
from MainBikeRental import MainBikeRental

customer1 = Customer("Ahmed", 20)

shop = MainBikeRental()

shop.addBike(Bike("Bike 1", 1000))
shop.addBike(Bike("Bike 2", 1200))
shop.addBike(Bike("Bike 3", 1500))

shop.requestBike(customer1, 2)

shop.returnBike(3, 2)

print("Total Cost:", shop.totalCost())
