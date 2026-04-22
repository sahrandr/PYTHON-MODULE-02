#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_raise_exception.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: sahrandr <sahrandr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/22 07:44:19 by sahrandr            #+#    #+#            #
#   Updated: 2026/04/22 07:54:38 by sahrandr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def input_temperature(temp_str):
    return int(temp_str)


def test_temperature() -> None:
    print("=== Garden Temperature ===")

    try:
        print("Input data is '25'")
        temp = input_temperature("25")
        print(f"Temperature is now {temp}°C")
    except ValueError as er:
        print(f"Caught input_temperature error: invalid literal for"
              f"int() with base 10: {er}"
              )

    try:
        print("Input data is 'abc'")
        temp = input_temperature("abc")
        print(f"Temperature is now {temp}°C")
    except ValueError as er:
        print(
            f"Caught input_temperature error: invalid literal for"
            f"int() with base 10: {er}"
            )

    try:
        print("Input data is '100'")
        temp = input_temperature("100")
        if temp > 40:
            print(
                f"Caught input_temperature error: {temp}°C"
                f"is too hot for plants"
                )
        elif temp < 0:
            print(
                f"Caught input_temperature error: {temp}°C"
                f"is too cold for plants"
                )
    except ValueError as er:
        print(
            f"Caught input_temperature error: invalid literal for"
            f"int() with base 10: {er}"
            )
        print("hdih")

    try:
        print("Input data is '-50'")
        temp = input_temperature("-50")
        if temp > 40:
            print(
                f"Caught input_temperature error: {temp}°C"
                f"is too hot for plants"
                )
        elif temp < 0:
            print(
                "Caught input_temperature error: -50°C is too cold for plants")
    except ValueError as er:
        print(
            f"Caught input_temperature error: invalid literal for"
            f"int() with base 10: {er}"
            )
        print("hdih")

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
