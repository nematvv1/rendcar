class Car:
    def __init__(self, name, year, price_per_day):
        self.name = name
        self.year = year
        self.price_per_day = price_per_day
        self.is_rented = False

    def __str__(self):
        return f"Nomi:{self.name},Ishlab chiqarilgan yili {self.year}, Kunlik tolovi:{self.price_per_day}$ "


class User:
    def __init__(self, first_name, last_name, money):
        self.first_name = first_name
        self.last_name = last_name
        self.money = money
        self.rented_cars = []  # (car, days)

    def __str__(self):
        return f"Ismi:{self.first_name},  Familyasi:{self.last_name} - money: {self.money}$"


class RentCompany:
    def __init__(self):
        self.balance = 0
        self.cars = []
        self.rented_cars = []
        self.users = []

    def add_user(self):
        fname = input("Ismi: ")
        lname = input("Familiyasi: ")
        sal = int(input("Mavjud puli: "))
        user = User(fname, lname, sal)
        self.users.append(user)
        print(" User qo‘shildi")

    def view_users(self):
        print("--- Userlar ro'yxati ---")
        for i, u in enumerate(self.users, 1):
            print(f"{i}. {u}")

    def add_car(self):
        name = input("Mashina nomi: ")
        year = input("Yili: ")
        price = int(input("1 kunlik narxi: "))
        car = Car(name, year, price)
        self.cars.append(car)
        print(" Mashina qo‘shildi!")

    def edit_car(self):
        self.view_all_cars()
        idx = int(input("Qaysi mashinani tahrirlaysiz: ")) - 1

        if idx < 0 or idx >= len(self.cars):
            print(" Xato tanlov")
            return

        car = self.cars[idx]
        print("1. Nom\n2. Yil\n3. Narx")
        kod = input("Nimani o‘zgartirasiz? ")

        if kod == "1":
            car.name = input("Yangi nom: ")
        elif kod == "2":
            car.year = input("Yangi yil: ")
        elif kod == "3":
            car.price_per_day = int(input("Yangi narx: "))
        else:
            print("Xato tanlov")
            return

        print(" Tahrirlandi")

    def view_all_cars(self):
        if not self.cars:
            print("Mashinalar yo‘q")
            return
        print("--- Barcha mashinalar ---")
        for i, car in enumerate(self.cars, 1):
            print(f"{i}. {car}")

    def view_available_cars(self):
        print("--- Bo'sh mashinalar ---")
        for i, car in enumerate(self.cars, 1):
            if not car.is_rented:
                print(f"{i}. {car}")

    def view_rented_cars(self):
        print("--- Ijarada turgan mashinalar ---")

        if len(self.rented_cars) == 0:
            print("Hozircha yo'q")
            return

        i = 1
        while i <= len(self.rented_cars):
            car, user, days = self.rented_cars[i - 1]
            print(f"{i}. Mashina ismi:{car.name}, Ijaragaolgan odamning ismi:{user.first_name}, Familyasi:{user.last_name}, Necha kunga olgan:{days}")
            i += 1

    def rent_car(self):
        if not self.users:
            print("Avval user qo‘shing")
            return

        print("Qaysi user mashina oladi?")
        self.view_users()
        uidx = int(input("User raqami: ")) - 1

        if uidx < 0 or uidx >= len(self.users):
            print("Xato tanlov")
            return

        user = self.users[uidx]

        self.view_available_cars()
        idx = int(input("Qaysi mashina? (raqam): ")) - 1

        if idx < 0 or idx >= len(self.cars):
            print("Bunday mashina yo‘q")
            return

        car = self.cars[idx]

        if car.is_rented:
            print("Mashina ijarada")
            return

        days = int(input("Necha kunga? "))
        total = days * car.price_per_day

        if user.money < total:
            print("User puli mashina narxiga yetmaydi!")
            return

        user.money -= total
        self.balance += total

        car.is_rented = True
        user.rented_cars.append((car, days))
        self.rented_cars.append((car, user, days))
        print(f"Ijaraga berildi. To'lov: {total}$, Userning yangi balansi: {user.money}$")

    def return_car(self):
        self.view_rented_cars()
        idx = int(input("Qaysi mashina qaytdi? ")) - 1

        if idx < 0 or idx >= len(self.rented_cars):
            print(" Xato tanlov")
            return
        car, user, days = self.rented_cars[idx]
        self.rented_cars.pop(idx)

        car.is_rented = False

        print(" Mashina qaytarildi!")


def manager():
    comp = RentCompany()

    while True:
        print("\n===== RENTCAR MANAGER =====")
        print("1. User qo'shish")
        print("2. Mashina qo'shish")
        print("3. Mashina tahrirlash")
        print("4. Barcha mashinalarni ko'rish")
        print("5. Bo'sh mashinalarni ko'rish")
        print("6. Ijarada turgan mashinalar")
        print("7. Mashina ijaraga berish")
        print("8. Mashina qaytarish")
        print("9. Userlarni ko‘rish")
        print("10. Yig‘ilgan pul miqdori")
        print("0. Chiqish")
        kod = input("Tanlang: ")

        if kod == "1":
            comp.add_user()
        elif kod == "2":
            comp.add_car()
        elif kod == "3":
            comp.edit_car()
        elif kod == "4":
            comp.view_all_cars()
        elif kod == "5":
            comp.view_available_cars()
        elif kod == "6":
            comp.view_rented_cars()
        elif kod == "7":
            comp.rent_car()
        elif kod == "8":
            comp.return_car()
        elif kod == "9":
            comp.view_users()
        elif kod == "10":
            print(f"RentCompany yig‘gan pul: {comp.balance}$")
        elif kod == "0":
            print("Dastur tugadi.")
            break
        else:
            print("Noto‘g‘ri buyruq!")
manager()