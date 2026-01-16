from datetime import datetime



class Vehicle:
    def __init__(self, plate_number, brand, model, year):
        if not plate_number:
            raise ValueError("Plate number cannot be empty")
        if not brand.strip():
            raise ValueError("Brand cannot be empty")
        if not model.strip():
            raise ValueError("Model cannot be empty")
        current_year = datetime.now().year

        try:
            year = int(year)
        except ValueError:
            raise ValueError("Year must be a number")

        if year > current_year:
            raise ValueError("Year cannot be in the future!")
            
        self.plate_number = plate_number
        self.brand = brand
        self.model = model
        self.year = year 
    def to_list(self):
        return [self.plate_number, self.brand, self.model, self.year]

    @classmethod
    def from_input(cls):
        plate = input("Plate number (q to quit): ").strip()
        if plate.lower() == "q":
            exit()

        brand = input("Brand: ").strip()
        model = input("Model: ").strip()
        year = input("Year: ")

        return cls(plate, brand, model, year)

class Service:
    def __init__(self, plate_number, service_name, price, date):

        if not plate_number.strip():
            raise ValueError("Plate number cannot be empty")

        if not service_name.strip():
            raise ValueError("Service name cannot be empty")

        # Price validation
        

        self.plate_number = plate_number
        self.service_name = service_name
        self.price = price
        self.date = date  # store as date object

    def to_list(self):
        return [self.plate_number, self.service_name, self.price, self.date.strftime("%Y-%m-%d")]
    @classmethod
    def from_input(cls):
        plate_number = input("Vehicle plate number (q to quit): ")
        if plate_number.lower() == "q":
            exit()

        service_name = input("Service name: ")
        price = input("Price: ")
        date = input("Date (YYYY-MM-DD): ")
        date = datetime.strptime(date, "%Y-%m-%d")
        return cls(plate_number, service_name, price, date)


class Fuel:
    def __init__(self, plate_number, date, quantity, odometer):
        if not plate_number.strip():
            raise ValueError("Palte number cannot be empty")
        if not date:
            raise ValueError("Date cannot be empty")
        if not quantity.strip():
            raise ValueError("Quantity cannot be empty")
        if not odometer.strip():
            raise ValueError("Odometer cannot be empty")

        self.plate_number = plate_number
        self.date = date
        self.quantity = quantity
        self.odometer = odometer
       

    def to_list(self):
        return [self.plate_number, self.date.strftime("%Y-%m-%d"),  self.quantity, self.odometer ]
    @classmethod
    def from_input(cls):
        plate_number = input("Vehicle plate number : ")
        date = input("Date (YYYY-MM-DD): ")
        date = datetime.strptime(date, "%Y-%m-%d")
        quantity = input("Fuel Quantity: ")
        odometer = input("odometer: ")
        
        
        return cls(plate_number, date, quantity, odometer)


def get_input(prompt):
    value = input(prompt).strip()
    if value.lower() == "q":
        print("Program ended, Good Bye!!")
        exit()
    
    return value





    

