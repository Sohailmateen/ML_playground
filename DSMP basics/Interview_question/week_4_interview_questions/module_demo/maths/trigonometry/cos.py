# cos.py
import math

def cos_value(x):
    """
    Returns the cosine of x (x in radians)
    """
    return math.cos(x)

# test code
if __name__ == "__main__":
    print("cos(0) =", cos_value(0))
    print("cos(π/2) =", cos_value(math.pi / 2))
