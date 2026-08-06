#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_garden_data.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: rmandimb <rmandimb@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/03/13 16:23:09 by rmandimb            #+#    #+#            #
#   Updated: 2026/06/02 15:19:48 by rmandimb           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


def ft_garden_data() -> None:
    print("=== Garden Plant Registry ===")
    rose: Plant = Plant("Rose", 25, 30)
    rose.show()
    sunflower: Plant = Plant("Sunflower", 80, 45)
    sunflower.show()
    cactus: Plant = Plant("Cactus", 15, 120)
    cactus.show()


if __name__ == "__main__":
    ft_garden_data()
