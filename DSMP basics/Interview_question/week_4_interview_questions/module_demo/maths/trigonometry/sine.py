# sine.py
import math

def sine_value(x):
    """
    Returns the sine of x (x in radians)
    """
    return math.sin(x)


# test code
if __name__ == "__main__":
    print("sin(0) =", sine_value(0))
    print("sin(π/2) =", sine_value(math.pi / 2))
