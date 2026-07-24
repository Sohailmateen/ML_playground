from .sine import sine_value
from .cos import cos_value
from .tan import tan_value

# Optional: define what will be imported with '*'
__all__ = ['sine_value', 'cos_value', 'tan_value']


# Now in your main script, you can do:

# from maths.trigonometry import sine_value, cos_value, tan_value

# print(sine_value(0))
# print(cos_value(0))
# print(tan_value(0))