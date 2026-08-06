#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_different_errors.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: rmandimb <rmandimb@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/25 15:17:32 by rmandimb            #+#    #+#            #
#   Updated: 2026/07/07 08:43:48 by rmandimb           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        10/0
    elif operation_number == 2:
        open('/non/existent/file')
    elif operation_number == 3:
        "temp" + 2


def test_error_types() -> None:
    print("=== Garden Error Types Demo ====")
    for i in range(5):
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)
            print("Operation completed successfully\n")
        except ValueError as er:
            print(f"Caught ValueError: {er}")
        except ZeroDivisionError as zd:
            print(f"Caught ZeroDivisionZero: {zd}")
        except FileNotFoundError as fe:
            print(f"Caught FileNotFoundError: {fe}")
        except TypeError as te:
            print(f"Caught TypeError: {te}")
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
