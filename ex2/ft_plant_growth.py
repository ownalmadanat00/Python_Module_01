class Plant:
    name: str
    age: int
    height: float
    growth_rate: float

    def grow(self) -> None:
        self.height = self.height + self.growth_rate

    def age_day(self) -> None:
        self.age = self.age + 1

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self.age} days old")


def ft_plant_growth() -> None:
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25.0
    rose.age = 30
    rose.growth_rate = 0.8
    print("=== Garden Plant Growth ===")
    rose.show()

    start_growth = rose.height

    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.grow()
        rose.age_day()
        rose.show()

    final_growth = rose.height
    growth_week = final_growth - start_growth
    print(f"Growth this week: {round(growth_week, 1)}cm")


if __name__ == "__main__":
    ft_plant_growth()
