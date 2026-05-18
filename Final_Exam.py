#transportation class inheritance

from abc import ABC, abstractmethod


class Driver:
    n = 1001
    def __init__(self, name):
        self.name = name
        self.number = Driver.n
        Driver.n += 1
    
    def __str__(self):
        return f"driver: {self.name}"


class Transport(ABC):
    def __init__(self, driver):
        self.driver = driver
        self.trips = []
    
    def __str__(self):
        #Transport revenue: 10.0 (driver: Korben Dallas)
        return f"Transport revenue: {self.total_cost()} ({self.driver})"
    
    @abstractmethod
    def trip(self, km_travelled):
        self.trips.append(km_travelled)
        return self.trips

    @abstractmethod
    def total_cost():
        pass



class Shuttle(Transport):
    def __init__(self,driver, fee):
        super().__init__(driver)
        self.fee = fee
        self.trips = []
    
    def total_cost(self):
        return self.fee

    def trip(self, km):
        return super().trip(km)


class Taxi(Transport):
    def __init__(self,driver, trip_fee, per_km):
        super().__init__(driver)
        self.trip_fee = trip_fee
        self.per_km = per_km
        self.trips = []
    
    def total_cost(self):
        total  = 0
        for trip in self.trips:
            total += self.per_km * trip + self.trip_fee
        return total
    
    def trip(self, km):
        self.trips.append(km)
        return self.trips


class DiscountTaxi(Taxi):
    def __init__(self,driver, trip_fee, per_km):
        super().__init__(driver, trip_fee, per_km)
        self.trips = []
    
    def total_cost(self):
        return super().total_cost() * 0.8
    
    def trip(self, km):
        return super().trip(km)

if __name__ == '__main__':
    driver = Driver("Travis Bickle")
    driver = Driver("Korben Dallas")
    print(driver.number)
    taxi = Taxi(driver, 2.00, 0.10)
    taxi.trip(10)
    taxi.trip(50)
    print(taxi.trips)
    print(type(taxi.trips))
    print(taxi.total_cost()) # (2.00+10*0.10 + 2.00+50*0.10)
    print(taxi)
    dtaxi = DiscountTaxi(driver, 2.00, 0.10)
    dtaxi.trip(10)
    dtaxi.trip(50)
    print(dtaxi.trips)
    print(dtaxi.total_cost()) # (2.00+10*0.10 + 2.00+50*0.10) * 0.8
    shuttle = Shuttle(driver, 250)
    shuttle.trip(10)
    shuttle.trip(50)
    print(shuttle.trips)
    print(shuttle.total_cost())