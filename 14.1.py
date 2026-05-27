class Restaurant:

    def __init__(self, restaurant_name, cuisine_type ):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print("Название: ", self.restaurant_name)
        print("Тип кухни: ", self.cuisine_type)


class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = ["шоколад","ваниль","банан"]

    def show_flavors(self):
        print('Сорта мороженого: ')
        for flavor in self.flavors:
            print('-', flavor)

icestand = IceCreamStand("Зима близко", "кафе мороженое")

icestand.describe_restaurant()
icestand.show_flavors()