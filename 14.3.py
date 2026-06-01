from tkinter import *
import tkinter as tk
from tkinter import messagebox, ttk


class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, location, working_hours):
        super().__init__(restaurant_name, "кафе-мороженое")
        self.location = location
        self.working_hours = working_hours
        self.flavors = ["ванильное", "шоколадное", "клубничное"]  # Сорта мороженого
        self.types = ["На палочке", "Мягкое"]  # Типы мороженого

    def get_flavors(self):
        return self.flavors.copy()

    def add_flavor(self, flavor):
        if flavor not in self.flavors:
            self.flavors.append(flavor)
            return True
        return False

    def remove_flavor(self, flavor):
        if flavor in self.flavors:
            self.flavors.remove(flavor)
            return True
        return False

    def check_flavor(self, flavor):
        return flavor in self.flavors

    def get_types(self):
        return self.types.copy()

    def add_type(self, type_name):
        if type_name not in self.types:
            self.types.append(type_name)
            return True
        return False

    def remove_type(self, type_name):
        if type_name in self.types:
            self.types.remove(type_name)
            return True
        return False


########################


class IceCreamStandApp:
    def __init__(self):
        self.root = Tk()
        self.root.title("Управление кафе-мороженым")
        self.root.geometry("800x600")
        self.root.resizable(width=False, height=False)

        ########################
        self.ice_cream_stand = IceCreamStand("Мороженое Радуга", "ул. Центральная, 15", "10:00 - 22:00")
        self.create_widgets()

    def create_widgets(self):
        info_frame = LabelFrame(self.root)
        info_frame.pack()

        Label(info_frame, text="Название:" + " " + self.ice_cream_stand.restaurant_name).grid()
        Label(info_frame, text="Кухня:" + " " + self.ice_cream_stand.cuisine_type).grid()


        ########################
        middle_frame = Frame(self.root)
        middle_frame.pack()



        flavors_frame = LabelFrame(middle_frame, text="Сорта мороженого (вкусы)")
        flavors_frame.pack(side=LEFT)

        self.flavors_listbox = Listbox(flavors_frame, height=20, width=35)
        self.flavors_listbox.pack()

        flavors_btn_frame = Frame(flavors_frame)
        flavors_btn_frame.pack()

        self.flavor_entry = Entry(flavors_btn_frame, width=15)
        self.flavor_entry.pack()

        Button(flavors_btn_frame, text="Добавить", command=self.add_flavor).pack(side=LEFT)
        Button(flavors_btn_frame, text="Удалить", command=self.remove_flavor).pack(side=LEFT)
        Button(flavors_btn_frame, text="Проверить", command=self.check_flavor).pack(side=LEFT)

        ########################

        types_frame = LabelFrame(middle_frame, text="Типы мороженого")
        types_frame.pack()

        self.types_listbox = Listbox(types_frame, height=20, width=35)
        self.types_listbox.pack()

        types_btn_frame = Frame(types_frame)
        types_btn_frame.pack()

        self.type_entry = Entry(types_btn_frame, width=15)
        self.type_entry.pack()

        Button(types_btn_frame, text="Добавить тип", command=self.add_type).pack(side=LEFT)
        Button(types_btn_frame, text="Удалить тип", command=self.remove_type).pack(side=LEFT)
        Button(types_btn_frame, text="Список типов", command=self.show_types).pack(side=LEFT)

        ########################

        bottom_frame = Frame(self.root)
        bottom_frame.pack()

        Button(bottom_frame, text="Готово", command=self.root.quit).pack()

        self.update_flavors_list()
        self.update_types_list()

    ########################

    def update_flavors_list(self):
        self.flavors_listbox.delete(0, END)
        for flavor in self.ice_cream_stand.get_flavors():
            self.flavors_listbox.insert(END, flavor)

    def update_types_list(self):
        self.types_listbox.delete(0, END)
        for type_name in self.ice_cream_stand.get_types():
            self.types_listbox.insert(END, type_name)

    def add_flavor(self):
        flavor = self.flavor_entry.get()
        if flavor:
            if self.ice_cream_stand.add_flavor(flavor):
                self.update_flavors_list()
                messagebox.showinfo("Успех", f"Сорт '{flavor}' добавлен!")
                self.flavor_entry.delete(0, END)
            else:
                messagebox.showwarning("Внимание", f"Сорт '{flavor}' уже существует!")
        else:
            messagebox.showwarning("Внимание", "Введите название сорта!")


    def remove_flavor(self):


        selection = self.flavors_listbox.curselection()
        if selection:
            flavor = self.flavors_listbox.get(selection[0])
            if self.ice_cream_stand.remove_flavor(flavor):
                self.update_flavors_list()
                messagebox.showinfo("Успех", f"Сорт '{flavor}' удалён!")
            else:
                messagebox.showerror("Ошибка", "Не удалось удалить сорт!")
        else:




            flavor = self.flavor_entry.get().strip().lower()
            if flavor:
                if self.ice_cream_stand.remove_flavor(flavor):
                    self.update_flavors_list()
                    messagebox.showinfo("Успех", f"Сорт '{flavor}' удалён!")
                    self.flavor_entry.delete(0, END)
                else:
                    messagebox.showwarning("Внимание", f"Сорт '{flavor}' не найден!")
            else:
                messagebox.showwarning("Внимание", "Выберите сорт из списка или введите название!")

    def check_flavor(self):
        flavor = self.flavor_entry.get().strip().lower()
        if flavor:
            if self.ice_cream_stand.check_flavor(flavor):
                messagebox.showinfo("Результат", f"Сорт '{flavor}' есть в наличии!")
            else:
                messagebox.showinfo("Результат", f"Сорт '{flavor}' отсутствует!")
        else:
            messagebox.showwarning("Внимание", "Введите название сорта для проверки!")

    def add_type(self):
        type_name = self.type_entry.get().strip()
        if type_name:
            if self.ice_cream_stand.add_type(type_name):
                self.update_types_list()
                messagebox.showinfo("Успех", f"Тип '{type_name}' добавлен!")
                self.type_entry.delete(0, END)
            else:
                messagebox.showwarning("Внимание", f"Тип '{type_name}' уже существует!")
        else:
            messagebox.showwarning("Внимание", "Введите название типа!")

    def remove_type(self):
        selection = self.types_listbox.curselection()
        if selection:
            type_name = self.types_listbox.get(selection[0])
            if self.ice_cream_stand.remove_type(type_name):
                self.update_types_list()
                messagebox.showinfo("Успех", f"Тип '{type_name}' удалён!")
            else:
                messagebox.showerror("Ошибка", "Не удалось удалить тип!")
        else:
            type_name = self.type_entry.get().strip()
            if type_name:
                if self.ice_cream_stand.remove_type(type_name):
                    self.update_types_list()
                    messagebox.showinfo("Успех", f"Тип '{type_name}' удалён!")
                    self.type_entry.delete(0, END)
                else:
                    messagebox.showwarning("Внимание", f"Тип '{type_name}' не найден!")
            else:
                messagebox.showwarning("Внимание", "Выберите тип из списка или введите название!")

    def show_types(self):
        types = self.ice_cream_stand.get_types()
        if types:
            messagebox.showinfo("Список типов", "Доступные типы:\n- " + "\n- ".join(types))
        else:
            messagebox.showinfo("Список типов", "Типы мороженого отсутствуют")

    def run(self):
        self.root.mainloop()



if __name__ == "__main__":
    app = IceCreamStandApp()
    app.run()