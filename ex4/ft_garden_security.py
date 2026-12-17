class Plant:
    def __init__(self, name: str, height: float, age: int):
        self._age = age
        self._name = name
        self._height = height

        if age < 0:
            print("Error, age can't be negative")
            self._age = 0
        else:
            self._age = age

        if height < 0:
            print("Error, height can't be negative")
            self._height = 0.0
        else:
            self._height = height

    def set_age(self, age):
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {self._age} days")

    def set_height(self, height):
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {self._height}cm")

    def get_age(self):
        return self._age

    def get_height(self):
        return self._height

    def show(self):
        print(f"Plant created: {self._name},", end=" ")
        print(f"{self._height:.1f}cm, {self._age} days old")

    def show_end(self):
        print(f"Current state: {self._name},", end=" ")
        print(f"{self._height:.1f}cm, {self._age} days old")


def ft_plant_factory() -> None:

    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    rose.show()

    rose.set_age(30)
    rose.set_height(25)

    print()

    rose.set_age(-10)
    rose.set_height(-15)

    print()

    rose.show_end()


if __name__ == "__main__":
    ft_plant_factory()
