
class InformationAboutYou:
    def information_about_you(self):
        input("Перед этим опросом вы соглашаетесь на условие нашего приложение и его пользование, нажмите Enter чтобы продолжить")
        self.name = input("Введите ваше имя: ")
        self.surname = input("Введите вашу фамилию: ")
        self.date_birthaday = input("Введите ваш год рождения(число.месяц.год): ")
        self.address = input("Введите ваш домашний или просто адрес:")
        self.category_of_rights = input("Введите категория ваших прав(A, B, C, D): ")
        self.color_car = input("Введите цвет машини которые вы хотите: ")
        self.age = int(input("Введите ваш возраст: ")) 
        if self.age < 18:
            print("Вам ещё рано водить машину!")
            return 
        self.car_age = int(input("Введите год вашей машины которую хотите арендовать(год машины): "))
        self.vision = float(input("Введите ваше зрения например(1.0): "))
        self.another_option = input("Введите дополнительные фунций или вещи которые вы хотите писать в телеграмм(Мой телеграммм: https://t.me/GENERAL754 ): ")
        save_your_information.append(self)
class ChooseCar:
        def car_choose(self):
            choose = input("Продолжить программу? (Эти типо реклама): ").lower()
            if choose == "да":
                print("РЕКЛАМА")
                print(cars)
            elif choose == "нет":
                print("Реклама ну ты молодец")
                return
class ChooseCarV1:
    def car_choose_v1(self):
        print("Список машин")
        print(cars)
        choice = input("Введите марку которую хотите выбрать: ")
        print("Внимание марка должна быть точной, иначе наша программа не разпознает ваш текст!")
        if choice in save_cars:
            print(f"Извините, но машина {choice} уже забронирована")
        elif choice in cars:
            print("Вы забронировали машину")
            cars.remove(choice)
            save_cars.append(choice)
        else:
            print(f"Извините, но машины {choice} нету в списке. Гляньте ещё раз список и выберите точку марку которуя вам нужна.")
class ClarificationCar:
    def clarificationCar(self):
        print("Ваш договор:")
        print(f"""1. Общая информация:

Название компании: [вставьте название]

Тип автомобиля: седан / кроссовер / внедорожник / минивэн

Марка и модель: {save_cars}

Год выпуска: [2022]

Цвет: [серебристый]

Топливо: бензин / дизель / электро

Коробка передач: автомат / механика

2. Условия аренды:

Минимальный срок аренды: 1 день

Пробег: включено 300 км в сутки, далее — [стоимость за км]

Возраст водителя: от 21 года

Водительский стаж: от 2 лет

Залог: [сумма в рублях]

Способы оплаты: наличные / карта / онлайн-оплата

3. Включено в стоимость:

Страховка ОСАГО / КАСКО

Техническая поддержка 24/7

Комплект зимней / летней резины

Чистый и заправленный автомобиль

4. Дополнительные услуги:

Детское кресло

GPS-навигатор

Доставка и возврат авто по адресу клиента

Аренда с водителем

5. Возврат автомобиля:

Возврат осуществляется в чистом виде и с тем же уровнем топлива.

При повреждениях или нарушении условий аренды удерживается часть залога.""")
cars = ["Toyota","BMW","Mercedes-Benz","Volkswagen","Audi","Ford","Chevrolet","Honda","Hyundai","Kia","Nissan","Lexus","Mazda","Volvo","Porsche","Subaru","Jeep","Tesla","Land Rover","Peugeot",]
save_cars = []
save_your_information = []
while True:
    input("Добро пожаловать в компанию Auto, нажмите пробел чтобы продолжить!")
    print("Выберите действие")
    print("\n1. Просмотреть список автобилей \n2. Выбрать и забронировать авто \n3. Зарегестрироваться \n4. Договор аренды \n5.Просмотреть данные о вашей регистраций \n6. Выйти из программы")
    autos = int(input("Выберите действие (1-3)"))
    if autos == 1:
        ChooseCar().car_choose()
    elif autos == 2:
        ChooseCarV1().car_choose_v1()
    elif autos == 3:
        InformationAboutYou().information_about_you()
    elif autos == 4:
        ClarificationCar().clarificationCar()
    elif autos == 5:
        for c in save_your_information:
            print(f"\nВаше Имя: {c.name} \nВаша Фамилия: {c.surname} \nВаш Возраст: {c.age} \nВаш цвет машины: {c.color_car}")
    elif autos == 6:
        input("Нажмите Ente чтобы выйти из программы")
        print("До встречи!")
        break