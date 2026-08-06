#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_custom_errors.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: rmandimb <rmandimb@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/25 15:17:55 by rmandimb            #+#    #+#            #
#   Updated: 2026/06/05 14:47:02 by rmandimb           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def ft_testing_plant_error() -> None:
    print("Testing PlantError...")
    try:
        raise PlantError("The tomato plant is wilting!")
    except PlantError as e:
        print(f"Caught PlantError: {e}")


def ft_testing_water_error() -> None:
    print("Testing WaterError...")
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as er:
        print(f"Caught WaterError: {er}")


def ft_testing_garden_error() -> None:
    print("Testing catching all garden errors...")
    for error in (PlantError("The tomato plant is wilting!"),
                  WaterError("Not enough water in the tank!")):
        try:
            raise error
        except GardenError as e:
            print(f"Caught GardenError: {e}")


def ft_custom_errors() -> None:
    print("=== Custom Garden Errors Demo ===\n")
    ft_testing_plant_error()
    print()
    ft_testing_water_error()
    print()
    ft_testing_garden_error()
    print()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    ft_custom_errors()
