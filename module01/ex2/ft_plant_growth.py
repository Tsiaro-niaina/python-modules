#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plant_growth.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: rmandimb <rmandimb@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/03/13 16:25:38 by rmandimb            #+#    #+#            #
#   Updated: 2026/07/01 17:36:16 by rmandimb           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height:}cm, {self.age} days old")

    def getting_older(self) -> None:
        self.age += 1

    def grow(self) -> None:
        self.height = round(self.height + 0.8, 1)


def ft_plant_growth() -> None:
    print("=== Garden Plant Growth ===")
    rose: Plant = Plant("Rose", 25.0, 30)
    start_height: float = rose.height
    rose.show()
    for day in range(1, 8):
        rose.grow()
        rose.getting_older()
        print(f"=== Day {day} ===")
        rose.show()
    growth = round(rose.height - start_height, 1)
    print(f"Growth this week: {growth}cm")


if __name__ == "__main__":
    ft_plant_growth()
