class Restaurant:

    def __init__(self, restaurant_name, cuisine_type ):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print("Название: ", self.restaurant_name)
        print("Тип кухни: ", self.cuisine_type)


class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, location, working_hours):
        super().__init__(restaurant_name, "кафе-мороженое")
        self.location = location
        self.working_hours = working_hours
        self.flavors = ["ванильное", "шоколадное", "клубничное"]
        self.popsicles = []
        self.soft_ice_cream = []

    def show_info(self):
        print(f"Кафе: {self.restaurant_name}")
        print(f"Адрес: {self.location}")
        print(f"Часы работы: {self.working_hours}")

    def show_flavors(self):
        print("Доступные сорта мороженого:")
        if self.flavors:
            for flavor in self.flavors:
                print(f"  - {flavor}")
        else:
            print("  (нет сортов)")

    def add_flavor(self, flavor):
        self.flavors.append(flavor)
        print(f"Сорт '{flavor}' добавлен!")

    def remove_flavor(self, flavor):
        if flavor in self.flavors:
            self.flavors.remove(flavor)
            print(f"Сорт '{flavor}' удалён!")
        else:
            print(f"Сорт '{flavor}' не найден.")

    def check_flavor(self, flavor):
        if flavor in self.flavors:
            print(f"Сорт '{flavor}' есть в наличии.")
            return True
        else:
            print(f"Сорт '{flavor}' отсутствует.")
            return False

    def add_popsicle(self, name):
        self.popsicles.append(name)
        print(f"Мороженое на палочке '{name}' добавлено!")

    def show_popsicles(self):
        print("Мороженое на палочке:")
        if self.popsicles:
            for item in self.popsicles:
                print(f"  - {item}")
        else:
            print("  (нет)")


    def add_soft_ice_cream(self, name):
        self.soft_ice_cream.append(name)
        print(f"Мягкое мороженое '{name}' добавлено!")

    def show_soft_ice_cream(self):
        print("Мягкое мороженое:")
        if self.soft_ice_cream:
            for item in self.soft_ice_cream:
                print(f"  - {item}")
        else:
            print("  (нет)")


ice = IceCreamStand("Сладкий холод", "ул. Ленина, 10", "10:00-22:00")
ice.show_info()
ice.show_flavors()

print("\n--- Проверка добавления/удаления ---")
ice.add_flavor("фисташковое")
ice.check_flavor("фисташковое")
ice.remove_flavor("шоколадное")
ice.show_flavors()

print("\n--- Проверка типов мороженого ---")
ice.add_popsicle("Эскимо")
ice.add_popsicle("Фруктовый лёд")
ice.show_popsicles()

ice.add_soft_ice_cream("Сливочное в стаканчике")
ice.show_soft_ice_cream()