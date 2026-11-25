from enum import Enum


class CandyType(Enum):
    BAR = 1
    CHOCOLATE = 2
    POPCORN = 3
    BUBBLEGUM = 4


class Candy:
    def __init__(
        self,
        name: str,
        mass: float,
        amount: int,
        price: float,
        candy_type: CandyType
    ) -> None:
        self.name = name
        self.mass = mass
        self.amount = amount
        self.price = price
        self.candy_type = candy_type

    def check_mass(self) -> None:
        if self.mass * self.amount > 2000:
            print("You're on a diet!")
        else:
            print("What delicious candies!")

    def text(self) -> None:
        print(f'{self.name} | {self.mass} g | {self.amount} pcs | {self.price} UAH')


class Dinner:
    def __init__(self, day: str, time: str) -> None:
        self.day = day
        self.time = time
        self.candy_dinner: list[Candy] = []

    def add_candy(self, candy: Candy) -> None:
        self.candy_dinner.append(candy)

    def check_dinner(self) -> None:
        print(f'Dinner: {self.day} at {self.time}')

        for candy in self.candy_dinner:
            candy.text()


def find_expensive_candies(
    candy_dinner: list[Candy],
    name: str = ''
) -> None:
    found: list[Candy] = []

    for candy in candy_dinner:
        if name == '' or candy.name == name:
            found.append(candy)

    for i in range(len(found)):
        for j in range(i + 1, len(found)):
            if found[i].price < found[j].price:
                found[i], found[j] = found[j], found[i]

    print("Top 3 most expensive candies:")

    for i in range(min(3, len(found))):
        found[i].text()


c1 = Candy("Snickers", 50, 5, 35, CandyType.BAR)
c2 = Candy("Mars", 45, 3, 30, CandyType.BAR)
c3 = Candy("Orbit", 14, 2, 25, CandyType.BUBBLEGUM)
c4 = Candy("Popcorn", 100, 4, 60, CandyType.POPCORN)
c5 = Candy("Chocolate", 250, 10, 80, CandyType.CHOCOLATE)

candy_dinner = [c1, c2, c3, c4, c5]
dinner = Dinner('Monday', '15:00')

dinner.add_candy(c1)
dinner.add_candy(c2)
dinner.add_candy(c3)

dinner.check_dinner()

print()

c4.check_mass()
c5.check_mass()

print()

find_expensive_candies(candy_dinner)