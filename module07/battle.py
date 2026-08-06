#!/usr/bin/env python3

from ex0 import CreatureFactory, Aquafactory, FlameFactory

aquafactory = Aquafactory()
flamefactory = FlameFactory()


def factory_object(factory: CreatureFactory) -> None:
    base = factory.create_base()
    evolve = factory.create_evolved()
    lst = [base, evolve]
    for item in lst:
        print(item.describe())
        print(item.attack())


if __name__ == "__main__":
    print("Testing factory")
    factory_object(flamefactory)
    print("\nTesting factory")
    factory_object(aquafactory)
    print("\nTesting battle")
    print(flamefactory.create_base().describe())
    print(" vs.")
    print(aquafactory.create_base().describe())
    print(" fight!")
    print(flamefactory.create_base().attack())
    print(aquafactory.create_base().attack())
