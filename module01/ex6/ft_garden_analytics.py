#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_garden_analytics.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: rmandimb <rmandimb@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/03/13 16:25:59 by rmandimb            #+#    #+#            #
#   Updated: 2026/07/22 15:01:10 by rmandimb           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    class Stats:
        def __init__(self) -> None:
            self.grow_calls = 0
            self.age_calls = 0
            self.show_calls = 0
            self.shade_calls = 0

        def display(self, plant_name: str) -> None:
            print(f"[statistics for {plant_name}]")
            print(
                f"Stats: {self.grow_calls} grow,"
                f" {self.age_calls} age, {self.show_calls} show"
            )

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age
        self._stats = self.Stats()

    @staticmethod
    def is_older_than_year(days: int) -> bool:
        return days > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")
        self._stats.show_calls += 1

    def grow(self, amount: float) -> None:
        self.height += amount
        self._stats.grow_calls += 1

    def age_plant(self, days: int) -> None:
        self.age += days
        self._stats.age_calls += 1


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str,
        has_bloomed: bool = False
    ) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.has_bloomed = has_bloomed

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")

    def bloom(self) -> None:
        print(f"[asking the {self.name.lower()} to grow and bloom]")
        self.height += 8
        self.has_bloomed = True
        self._stats.grow_calls += 1

    def check_blooming(self) -> None:
        if not self.has_bloomed:
            print(f" {self.name} has not bloomed yet")
        else:
            print(f" {self.name} is blooming beautifully!")


class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str,
        has_bloomed: bool = False
    ) -> None:
        super().__init__(name, height, age, color, has_bloomed)
        self.seeds = 0

    def bloom(self, growth: float = 30.0, days: int = 20) -> None:
        print(f"[make {self.name.lower()} grow, age and bloom]")
        self.grow(growth)
        self.age_plant(days)
        self.has_bloomed = True
        self.seeds = 42

    def show(self) -> None:
        super().show()

    def show_seeds(self) -> None:
        print(f" Seeds: {self.seeds}")


class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(f"[asking the {self.name.lower()} to produce shade]")
        print(
            f"Tree {self.name} now produces a shade "
            f"of {self.height}cm long and "
            f"{self.trunk_diameter}cm wide."
        )
        self._stats.shade_calls += 1

    def show_statistics(self) -> None:
        self._stats.display(self.name)
        print(f" {self._stats.shade_calls} shade")


def show_statistics(plant: Plant) -> None:
    if isinstance(plant, Tree):
        plant.show_statistics()
    else:
        plant._stats.display(plant.name)


def ft_garden_analytics() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_than_year(400)}")

    print("\n=== Flower")
    rose: Flower = Flower("Rose", 15.0, 10, "red")
    rose.show()
    rose.check_blooming()
    show_statistics(rose)
    rose.bloom()
    rose.show()
    rose.check_blooming()
    show_statistics(rose)

    print("\n=== Tree")
    oak: Tree = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    show_statistics(oak)
    oak.produce_shade()
    show_statistics(oak)

    print("\n=== Seed")
    sunflower: Seed = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    sunflower.check_blooming()
    sunflower.show_seeds()
    sunflower.bloom(30, 20)
    sunflower.show()
    sunflower.check_blooming()
    sunflower.show_seeds()
    show_statistics(sunflower)

    print("\n=== Anonymous")
    anon: Plant = Plant.anonymous()
    anon.show()
    show_statistics(anon)


if __name__ == "__main__":
    ft_garden_analytics()
