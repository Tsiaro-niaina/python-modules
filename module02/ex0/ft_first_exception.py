#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_first_exception.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: rmandimb <rmandimb@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/25 15:16:47 by rmandimb            #+#    #+#            #
#   Updated: 2026/07/07 09:29:03 by rmandimb           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def input_temperature(temp_str: str) -> int:
    temp: int = int(temp_str)
    return temp


def test_temperature() -> None:
    print("=== Garden Temperature ===\n")
    for temp_str in ("25", "abc"):
        print(f"Input data is '{temp_str}'")
        try:
            temp: int = input_temperature(temp_str)
            print(f"Temperature is now {temp}°C\n")
        except ValueError as er:
            print(f"Caught input_temperature error: {er}\n")
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
