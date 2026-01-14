class Customer:
    def __init__(self, first_name, family_name, age):
        self.first_name = first_name
        self.family_name = family_name
        self.age = age

    def full_name(self):
        return '"' + self.first_name + " " + self.family_name + '"'

    def entry_fee(self):
        if self.age <= 3:
            return 0
        elif self.age < 20:
            return 1000
        elif self.age < 65:
            return 1500
        elif self.age >= 75:
            return 500
        else:
            return 1200

    def info_csv(self):
        value = self.first_name + " " + self.family_name + "," + str(self.age) + "," + str(self.entry_fee())
        return '"' + value + '"'

    def info_tsv(self):
        return self.first_name + " " + self.family_name + "\t" + str(self.age) + "\t" + str(self.entry_fee())

    def info_pipe(self):
        return self.first_name + " " + self.family_name + "|" + str(self.age) + "|" + str(self.entry_fee())


ken = Customer(first_name="Ken", family_name="Tanaka", age=15)
tom = Customer(first_name="Tom", family_name="Ford", age=57)
ieyasu = Customer(first_name="Ieyasu", family_name="Tokugawa", age=75)
michelle = Customer(first_name="Michelle", family_name="Tanner", age=3)

# print(ken.full_name())  # "Ken Tanaka"
# print(tom.full_name())  # "Tom Ford"
# print(ieyasu.full_name())  # "Ieyasu Tokugawa"


# print(ken.age)  # 15 という値を出力
# print(tom.age)  # 57 という値を出力
# print(ieyasu.age)  # 75 という値を出力


# print(ken.entry_fee())  # 1000 という値を出力
# print(tom.entry_fee())  # 1500 という値を出力
# print(ieyasu.entry_fee())  # 1200 という値を出力


# print(ken.info_csv())  # "Ken Tanaka,15,1000" という値を出力
# print(tom.info_csv())  # "Tom Ford,57,1500" という値を出力
# print(ieyasu.info_csv())  # "Ieyasu Tokugawa,75,1200" という値を出力


# print(ken.entry_fee())  # 1000 という値を出力
# print(tom.entry_fee())  # 1500 という値を出力
# print(ieyasu.entry_fee())  # 500 という値を出力
# print(michelle.entry_fee())  # 0 という値を出力


# print(ken.info_tsv())  # "Ken Tanaka      15      1000" という値を出力
# print(tom.info_tsv())  # "Tom Ford        57      1500" という値を出力
# print(ieyasu.info_tsv())  # "Ieyasu Tokugawa 75      500" という値を出力
# print(michelle.info_tsv())  # "Michelle Tanner 3       0" という値を出力


# print(ken.info_pipe())  # "Ken Tanaka|15|1000" という値を出力
# print(tom.info_pipe())  # "Tom Ford|57|1500" という値を出力
# print(ieyasu.info_pipe())  # "Ieyasu Tokugawa|75|500" という値を出力
# print(michelle.info_pipe())  # "Michelle Tanner|3|0" という値を出力
