# Base class
class Smartphone:
    def __init__(self, brand, model, price, battery_life):
        self.brand = brand
        self.model = model
        self.price = price
        self.battery_life = battery_life  # in hours

    def phone_info(self):
        return f"{self.brand} {self.model} costs ₦{self.price} with {self.battery_life}h battery life."

    def make_call(self, number):
        return f"Dialing {number} from {self.model}..."

    def charge(self):
        return f"{self.model} is charging..."


# Subclass for Nigerian Smartphones (Inheritance, Encapsulation, Polymorphism)
class NigerianSmartphone(Smartphone):
    def __init__(self, brand, model, price, battery_life, local_language_support, _manufacturing_location):
        super().__init__(brand, model, price, battery_life)
        self.local_language_support = local_language_support
        self._manufacturing_location = _manufacturing_location   # Protected attribute
        self.__imei_number = self.__generate_imei()              # Private attribute

    def __generate_imei(self):
        import random
        return f"35{random.randint(100000000000, 999999999999)}"

    def get_imei(self):  # Getter for private attribute
        return self.__imei_number

    def phone_info(self):  # Method overriding (Polymorphism)
        base_info = super().phone_info()
        return f"{base_info} Supports local languages: {', '.join(self.local_language_support)}."

    def get_manufacturing_location(self):  # Access protected attribute safely
        return f"Manufactured in: {self._manufacturing_location}"


# --- Testing the Classes ---

# Generic smartphone object
samsung = Smartphone("Samsung", "Galaxy A15", 180000, 24)
print("Generic Smartphone Info:")
print(samsung.phone_info())
print(samsung.make_call("08012345678"))
print(samsung.charge())

print("\n" + "-"*40 + "\n")

# Nigerian smartphone object
itel = NigerianSmartphone(
    brand="Itel",
    model="P40",
    price=85000,
    battery_life=36,
    local_language_support=["Hausa", "Yoruba", "Igbo"],
    _manufacturing_location="Lagos, Nigeria"
)

print("Nigerian Smartphone Info:")
print(itel.phone_info())
print(itel.make_call("08198765432"))
print(itel.charge())
print(itel.get_manufacturing_location())
print("IMEI Number:", itel.get_imei())
