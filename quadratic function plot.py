import math as mt
import numpy as np
import matplotlib.pyplot as plt

while True:

    a = float(input("enter your 'a' value of the quadratic function: "))
    b = float(input("enter your 'b' value of the quadratic function: "))
    c = float(input("enter your 'c' value of the quadratic function: "))

    print(f"Is your quadratic function {a}x^2 + {b}x + {c}? type yes or no")
    response = input()
    if response.lower() in ["yes", "y"]:
        break

    else:
        print("Okay let's try again!\n")

def f(x):
     return a*x**2 + b*x + c
x = np.linspace(-10, 10, 400)
y = f(x)
plt.plot(x, y, label=f"f(x) = {a}x^2 + {b}x + {c}")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Function Plot")
plt.legend()
plt.grid(True)
plt.show()