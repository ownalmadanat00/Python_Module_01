class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(
            f"Created: {self.name}: {self.height: .1f}cm,"
            f" {self.age} days old"
        )


def ft_plant_factory() -> None:

    print("=== Plant Factory Output ===")
    rose = Plant("Rose", 25.0, 30)
    rose.show()
    oak = Plant("Oak", 200.0, 365)
    oak.show()
    cactus = Plant("Cactus", 5.0, 9)
    cactus.show()
    sunflower = Plant("Sunflower", 80.0, 45)
    sunflower.show()
    fern = Plant("Fern", 15.0, 120)
    fern.show()


if __name__ == "__main__":
    ft_plant_factory()
