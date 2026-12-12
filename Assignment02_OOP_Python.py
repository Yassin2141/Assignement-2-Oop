import copy


# Classes

class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self._tracking_code = tracking_code
        self.description = description
        self.weight = weight
        self._delivery_fee = delivery_fee
        self.destination = destination

    @property
    def tracking_code(self):
        return self._tracking_code

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if value is None or value.strip() == "":
            raise ValueError("Description cannot be empty")
        self._description = value

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than zero")
        self._weight = value

    @property
    def delivery_fee(self):
        return self._delivery_fee

    @delivery_fee.setter
    def delivery_fee(self, value):
        if value <= 0:
            raise ValueError("Delivery fee must be greater than zero")
        self._delivery_fee = value

    @property
    def estimated_cost(self):
        return self.delivery_fee + self.weight * 5

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self._delivery_fee = new_fee
        else:
            raise ValueError("Delivery fee must be greater than zero")

    def print_shipment(self):
        print("Tracking Code:", self.tracking_code)
        print("Description:", self.description)
        print("Weight:", self.weight, "KG")
        print("Delivery Fee:", self.delivery_fee, "EGP")
        print("Destination:", self.destination.get_full_address())
        print("Estimated Cost:", self.estimated_cost, "EGP")


# Shipment Types

class StandardShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)

    def print_shipment(self):
        print("\n--- Standard Shipment ---")
        super().print_shipment()


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.extra_fee = extra_fee

    @property
    def extra_fee(self):
        return self._extra_fee

    @extra_fee.setter
    def extra_fee(self, value):
        if value < 0:
            raise ValueError("Extra fee must be greater than or equal to zero")
        self._extra_fee = value

    @property
    def estimated_cost(self):
        return self.delivery_fee + self.weight * 5 + self.extra_fee

    def print_shipment(self):
        print("\n--- Express Shipment ---")
        print("Tracking Code:", self.tracking_code)
        print("Description:", self.description)
        print("Weight:", self.weight, "KG")
        print("Delivery Fee:", self.delivery_fee, "EGP")
        print("Extra Fee:", self.extra_fee, "EGP")
        print("Destination:", self.destination.get_full_address())
        print("Estimated Cost:", self.estimated_cost, "EGP")


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.destination_country = destination_country
        self.customs_fee = customs_fee

    @property
    def destination_country(self):
        return self._destination_country

    @destination_country.setter
    def destination_country(self, value):
        if value is None or value.strip() == "":
            raise ValueError("Destination country cannot be empty")
        self._destination_country = value

    @property
    def customs_fee(self):
        return self._customs_fee

    @customs_fee.setter
    def customs_fee(self, value):
        if value < 0:
            raise ValueError("Customs fee must be greater than or equal to zero")
        self._customs_fee = value

    @property
    def estimated_cost(self):
        return self.delivery_fee + self.weight * 5 + self.customs_fee

    def print_shipment(self):
        print("\n--- International Shipment ---")
        print("Tracking Code:", self.tracking_code)
        print("Description:", self.description)
        print("Weight:", self.weight, "KG")
        print("Delivery Fee:", self.delivery_fee, "EGP")
        print("Destination:", self.destination.get_full_address())
        print("Destination Country:", self.destination_country)
        print("Customs Fee:", self.customs_fee, "EGP")
        print("Estimated Cost:", self.estimated_cost, "EGP")


class DeliveryCenter:
    def __init__(self, center_name):
        self.center_name = center_name
        self.__shipments = [None] * 20

    def __getitem__(self, index):
        if 0 <= index < 20:
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < 20:
            self.__shipments[index] = shipment

    def add_shipment(self, shipment):
        for i in range(20):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def remove_shipment(self, tracking_code):
        for i in range(20):
            shipment = self.__shipments[i]

            if shipment is not None and shipment.tracking_code == tracking_code:
                for j in range(i, 19):
                    self.__shipments[j] = self.__shipments[j + 1]

                self.__shipments[19] = None
                return True

        return False

    def print_all_shipments(self):
        print("\n===================================")
        print("Delivery Center:", self.center_name)
        print("===================================")

        for shipment in self.__shipments:
            if shipment is not None:
                shipment.print_shipment()
                print("-----------------------------------")


# Input Functions

def read_address():
    city = input("City: ")
    street = input("Street: ")
    building_number = int(input("Building Number: "))
    return DeliveryAddress(city, street, building_number)


def read_common_data():
    tracking_code = input("Tracking Code: ")
    description = input("Description: ")
    weight = float(input("Weight: "))
    delivery_fee = float(input("Delivery Fee: "))
    destination = read_address()

    return tracking_code, description, weight, delivery_fee, destination


# Main

def main():
    center_name = input("Enter Delivery Center Name: ")
    center = DeliveryCenter(center_name)

    print("\nEnter Standard Shipment Data")
    data = read_common_data()
    standard = StandardShipment(*data)
    center.add_shipment(standard)

    print("\nEnter Express Shipment Data")
    data = read_common_data()
    extra_fee = float(input("Extra Fee: "))
    express = ExpressShipment(*data, extra_fee)
    center.add_shipment(express)

    print("\nEnter International Shipment Data")
    data = read_common_data()
    destination_country = input("Destination Country: ")
    customs_fee = float(input("Customs Fee: "))
    international = InternationalShipment(
        *data, destination_country, customs_fee
    )
    center.add_shipment(international)

    print("\nShipments Added Successfully.")
    center.print_all_shipments()

    search_code = input("\nEnter a tracking code to search: ")
    found = False

    for i in range(20):
        shipment = center[i]

        if shipment is not None and shipment.tracking_code == search_code:
            print("\nShipment found:")
            shipment.print_shipment()
            found = True
            break

    if not found:
        print("Shipment not found.")

    remove_code = input("\nEnter a tracking code to remove: ")

    if center.remove_shipment(remove_code):
        print("Shipment removed successfully.")
    else:
        print("Shipment not found.")

    center.print_all_shipments()


if __name__ == "__main__":
    main()
