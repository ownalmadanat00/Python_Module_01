class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height
        self._age = age

    def show(self):
        print(self.info())

    def info(self):
        return (
            f"{self._name}: "
            f"{self._height:.1f}cm, "
            f"{self._age} days old"
        )

    def grow(self):
        self._height += 2.1

    def age(self):
        self._age += 1


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str,
    ) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._status = f"{self._name} has not bloomed yet"

    def show(self):
        super().show()
        print(f"Color: {self._color}")
        print(self._status)

    def bloom(self):
        print(f"[asking the {self._name} to bloom]")
        self._status = f"{self._name} is blooming beautifully!"
        self.show()


class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        trunk_diameter: float,
    ) -> None:
        self._trunk_diameter = trunk_diameter
        super().__init__(name, height, age)

    def show(self):
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter:.1f}cm")

    def produce_shade(self):
        print(f"[asking the {self._name} to produce shade]")
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._height:.1f}cm long and "
            f"{self._trunk_diameter:.1f}cm wide."
        )


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str,
        nutritional_value: int,
    ) -> None:
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def grow(self):
        super().grow()
        self._nutritional_value += 0.5

    def age(self):
        super().age()
        self._nutritional_value += 0.5

    def show(self):
        super().show()
        print(f"Harvest season: {self._harvest_season}")
        print(f"Nutritional value: {self._nutritional_value:g}")


def ft_plant_types() -> None:
    print("=== Garden Plant Types ===")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    rose.bloom()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    oak.produce_shade()

    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April", 0)
    tomato.show()

    print("[make tomato grow and age for 20 days]")
    for i in range(20):
        tomato.grow()
        tomato.age()

    tomato.show()


if __name__ == "__main__":
    ft_plant_types()
