import math as mt
import matplotlib as plt
import numpy as np


firstResponse = input("Metric are you trying to convert?").lower()




if firstResponse == "length" :

##                                                          THIS ALL WORKS
## inital varibles being set ##
    lengthDictionary = {
        "in": {
            "cm": 2.54,
            "ft": 1/12,
            "m": 0.0254,
            "microns": 25400,
            "angstroms": 254000000,
            "mi": 1.578e5
        },
        "cm": {
            "in": 0.393701,
            "ft": 0.0328084,
            "m": 0.01,
            "microns": 10000,
            "angstroms": 1e8,
            "mi": 6.214e-6
        },
        "ft": {
            "in": 12,
            "cm": 30.48,
            "m": 0.3048,
            "microns": 304800,
            "angstroms": 3.048e9,
            "mi": 0.000189394
        },
        "mi": {
            "in" : 63360,
            "cm" : 160934.4,
            "ft" :5280,
            "microns" :1609344000,
            "angstroms" :1.609e13,
            "m" : 1609.344
        },
        "m": {
            "mi" : .000621,
            "in" : 39.37,
            "cm" : 100,
            "ft" : 3.28084,
            "microns" : 1000000,
            "angstroms" : 10000000000
        },
        "microns" : {
            "mi" : 6.214e-10,
            "in" : 3.937e-5,
            "cm" : 1e-4,
            "ft" : 3.937e-5,
            "m" : 1e-6,
            "angstroms" : 10000
        },
        "angstroms" : {
            "microns" : .0001,
            "mi" : 6.214e-14,
            "in": 3.937e-9,
            "cm" : 1e10-8,
            "ft" : 3.937e-9,
            "m" : 1e-10
        }

    }


    print("The ONLY inputs that'll allow this program to work are: \nin \ncm \nft \nm \nmicrons \nangstroms \nmi\n\n")

    initialUnit = input("What unit do you have? : ").lower()

    # Validate initial unit
    if initialUnit not in lengthDictionary:
        print(f"Unit '{initialUnit}' not supported.")
        exit()

    # Get numeric value safely
    while True:
        try:
            initialNum = float(input("What is the quantity of that unit (number)?: "))
            break
        except ValueError:
            print("Please enter a valid number.")

    # Get target unit
    targetUnit = input("What unit do you want to convert to? : ").lower()

    # Another quick breaker
    if targetUnit not in lengthDictionary:
        print(f"Unit '{initialUnit}' not supported.") 
        exit()


    if targetUnit in lengthDictionary[initialUnit]:
        result = initialNum * lengthDictionary[initialUnit][targetUnit]
        print(f"{initialNum} {initialUnit} = {result} {targetUnit}")
    else:
        print(f"Cannot convert from {initialUnit} to {targetUnit}")
    ##

elif firstResponse == ("area") :
    areaDictionary = {
        "sq m" : {
            "sq ft" : 10.674,
            "acre" : .000247
        },
        "sq ft" : {
            "sq m" : .0929,
            "acre" : 2.296e-5
        },
        "acre" : {
            "sq ft" : 43560,
            "sq m" : 4046.856
        }

    }
    print("The ONLY inputs that'll allow this program to work are: \nsq M \nsq ft \nacre\n\n")

    initialUnit = input("What unit do you have? : ").lower()

    if initialUnit not in (areaDictionary):
        print("sorry this unit is not supported or you typed it wrong:(")
        exit()
    while True :
        try:
            initialNum = float(input("what is the numerical value?: "))
            break
        except ValueError:
            print("please enter a real number")
    
    targetUnit = input("what is your target unit?: ")
    if targetUnit not in (areaDictionary):
        print("unit is not supported sorry:( ")
        exit()
    
    if targetUnit in areaDictionary[initialUnit]:
        result = initialNum * areaDictionary[initialUnit][targetUnit]
        print(f"{initialNum} {initialUnit} = {result} {targetUnit}")
    else:
        print(f"Cannot convert from {initialUnit} to {targetUnit}")

elif firstResponse == ("mass"):
    massDictionary = {
        "kg": {
            "g": 1000,
            "lbm": 2.20462,
            "oz": 35.274
        },
        "g": {
            "kg": 0.001,
            "lbm": 0.00220462,
            "oz": 0.035274
        },
        "lbm": {
            "kg": 0.453592,
            "g": 453.592,
            "oz": 16
        },
        "oz": {
            "kg": 0.0283495,
            "g": 28.3495,
            "lbm": 0.0625
        }
    }
    print("The ONLY inputs that'll allow this program to work are: \noz \nlbm \ng \nkg \n\n")

    initialUnit = input("What unit do you have? : ").lower()

    if initialUnit not in (massDictionary):
        print("sorry this unit is not supported or you typed it wrong:(")
        exit()
    while True :
        try:
            initialNum = float(input("what is the numerical value?: "))
            break
        except ValueError:
            print("please enter a real number")
    
    targetUnit = input("what is your target unit?: ")
    if targetUnit not in (massDictionary):
        print("unit is not supported sorry:( ")
        exit()
    
    if targetUnit in massDictionary[initialUnit]:
        result = initialNum * massDictionary[initialUnit][targetUnit]
        print(f"{initialNum} {initialUnit} = {result} {targetUnit}")
    else:
        print(f"Cannot convert from {initialUnit} to {targetUnit}")
    


elif firstResponse == ("volume"):
    volumeDictionary = {
        "m^3": {
            "L": 1000,
            "ft^3": 35.3147,
            "gal": 264.172,   # US gallons
            "bbl": 6.28981    # oil barrels
        },
        "L": {
            "m^3": 0.001,
            "ft^3": 0.0353147,
            "gal": 0.264172,
            "bbl": 0.00628981
        },
        "ft^3": {
            "m^3": 0.0283168,
            "L": 28.3168,
            "gal": 7.48052,
            "bbl": 0.178107
        },
        "gal": {
            "m^3": 0.00378541,
            "L": 3.78541,
            "ft^3": 0.133681,
            "bbl": 0.0238095
        },
        "bbl": {
            "m^3": 0.158987,
            "L": 158.987,
            "ft^3": 5.61458,
            "gal": 42
        }
    }
    print("The ONLY inputs that'll allow this program to work are: \nbbl \nm^3 \nL \nft^3 \ngal \n\n")

    initialUnit = input("What unit do you have? : ").lower()

    if initialUnit not in (volumeDictionary):
        print("sorry this unit is not supported or you typed it wrong:(")
        exit()
    while True :
        try:
            initialNum = float(input("what is the numerical value?: "))
            break
        except ValueError:
            print("please enter a real number")
    
    targetUnit = input("what is your target unit?: ")
    if targetUnit not in (volumeDictionary):
        print("unit is not supported sorry:( ")
        exit()
    
    if targetUnit in volumeDictionary[initialUnit]:
        result = initialNum * volumeDictionary[initialUnit][targetUnit]
        print(f"{initialNum} {initialUnit} = {result} {targetUnit}")
    else:
        print(f"Cannot convert from {initialUnit} to {targetUnit}")
    

elif firstResponse == "force":
    forceDictionary = {
        "N": {
            "kg*m/s^2": 1,
            "dynes": 1e5,
            "lbf": 0.224809,
            "lbm*ft/s^2": 0.737562
        },
        "kg*m/s^2": {   # equivalent to N
            "N": 1,
            "dynes": 1e5,
            "lbf": 0.224809,
            "lbm*ft/s^2": 0.737562
        },
        "dynes": {
            "N": 1e-5,
            "kg*m/s^2": 1e-5,
            "lbf": 2.24809e-6,
            "lbm*ft/s^2": 7.37562e-6
        },
        "lbf": {
            "N": 4.44822,
            "kg*m/s^2": 4.44822,
            "dynes": 444822,
            "lbm*ft/s^2": 3.28544
        },
        "lbm*ft/s^2": {
            "N": 1.35582,
            "kg*m/s^2": 1.35582,
            "dynes": 135582,
            "lbf": 0.3048
        }
    }
    print("The ONLY inputs that'll allow this program to work are: \nlbm*ft/s^2 \nN \nKg*m/s^2 \ndynes \nlbf \n\n")

    initialUnit = input("What unit do you have? : ").lower()

    if initialUnit not in (forceDictionary):
        print("sorry this unit is not supported or you typed it wrong:(")
        exit()
    while True :
        try:
            initialNum = float(input("what is the numerical value?: "))
            break
        except ValueError:
            print("please enter a real number")
    
    targetUnit = input("what is your target unit?: ")
    if targetUnit not in (forceDictionary):
        print("unit is not supported sorry:( ")
        exit()
    
    if targetUnit in forceDictionary[initialUnit]:
        result = initialNum * forceDictionary[initialUnit][targetUnit]
        print(f"{initialNum} {initialUnit} = {result} {targetUnit}")
    else:
        print(f"Cannot convert from {initialUnit} to {targetUnit}")