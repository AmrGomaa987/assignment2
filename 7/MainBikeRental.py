from Customer import Customer
from Bike import Bike


class MainBikeRental:
    def __init__(self):
        self.bikes = []
        self.rentals = []

    def get_bikes(self):
        return self.bikes

    def set_bikes(self, bikes):
        self.bikes = bikes

    def get_rentals(self):
        return self.rentals

    def set_rentals(self, rentals):
        self.rentals = rentals

    def addBike(self, bike):
        self.bikes.append(bike)

    def requestBike(self, customer, number_of_bikes):
        if customer.get_age() <= 6:
            print("Customer age must be over 6")

        elif number_of_bikes <= len(self.bikes):
            for i in range(number_of_bikes):
                self.bikes.pop()

            self.rentals.append(number_of_bikes)
            print("Bikes rented successfully")

        else:
            print("Please wait 10 mins")

    def returnBike(self, rentalTime, num_of_bikes):
        total_bill = rentalTime * 40

        for i in range(num_of_bikes):
            self.bikes.append(Bike("Bike", 0))

        print("Total Bill:", total_bill)

    def totalCost(self):
        total = 0

        for bike in self.bikes:
            total += bike.get_price()

        return total



