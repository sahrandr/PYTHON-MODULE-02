#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_custom_errors.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: sahrandr <sahrandr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/22 08:22:36 by sahrandr            #+#    #+#            #
#   Updated: 2026/04/22 08:50:28 by sahrandr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class GardenError(Exception):
    def __init__(self, message="Unknow Garden Error"):
        super().__init__(message)


class PlantError(Exception):
    def __init__(self, message="Unknow Plant Error"):
        super().__init__(message)


class WaterError(Exception):
    def __init__(self, message="Unknow Water Error"):
        super().__init__(message)


def test():
    print("=== Custom Garden Errors Demo ===")
    print("Testing PlantError...")
    try:
        raise PlantError(" The tomato plant is wilting!")
    except PlantError as error:
        print(f"Caught PlantError: {error}")
    print("Testing WaterError...")
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as error:
        print(f"Caught WaterError: {error}")
    print("Testing catching all garden errors...")
    try:
        raise PlantError(" The tomato plant is wilting!")
    except PlantError as error:
        print(f"Caught PlantError: {error}")
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as error:
        print(f"Caught WaterError: {error}")
    print("All custom error types work correctly!")


if __name__ == "__main__":
    test()
