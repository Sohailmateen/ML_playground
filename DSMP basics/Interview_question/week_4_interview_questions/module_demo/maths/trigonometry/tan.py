# tan.py
import math

def tan_value(x):
    """
    Returns the tangent of x (x in radians)
    """
    return math.tan(x)

# test code
if __name__ == "__main__":
    print("tan(0) =", tan_value(0))
    print("tan(π/4) =", tan_value(math.pi / 4))
