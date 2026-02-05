import math

class ComplexNumber:
    def __init__(self, rl: float, im: float):
        self.rl = rl
        self.im = im

    def __to_complex(self, other):
        if isinstance(other, ComplexNumber):
            return other
        return ComplexNumber(other, 0)

    def __add__(self, other):
        other = self.__to_complex(other)
        return ComplexNumber(self.rl + other.rl, self.im + other.im)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        other = self.__to_complex(other)
        return ComplexNumber(self.rl - other.rl, self.im - other.im)

    def __rsub__(self, other):
        return self.__to_complex(other) - self

    def __mul__(self, other):
        other = self.__to_complex(other)
        return ComplexNumber(
            self.rl * other.rl - self.im * other.im,
            self.rl * other.im + self.im * other.rl
        )

    def __rmul__(self, other):
        return self * other

    def __truediv__(self, other):
        other = self.__to_complex(other)
        conj = ComplexNumber(other.rl, -other.im)
        num = self * conj
        den = other.rl**2 + other.im**2
        return ComplexNumber(num.rl / den, num.im / den)

    def __rtruediv__(self, other):
        return self.__to_complex(other) / self

    def __floordiv__(self, other):
        other = self.__to_complex(other)
        res = self / other
        return ComplexNumber(math.floor(res.rl), math.floor(res.im))

    def __pos__(self):
        return ComplexNumber(self.rl, self.im)

    def __neg__(self):
        return ComplexNumber(-self.rl, -self.im)

    def __invert__(self):
        return ComplexNumber(self.rl, -self.im)

    def __repr__(self):
        rl = "" if self.rl == 0 else str(self.rl)
        if self.im > 0:
            im = ("+" if self.rl != 0 else "") + f"{self.im}i"
        elif self.im < 0:
            im = f"-{abs(self.im)}i"
        else:
            im = ""

        if rl == "" and im == "":
            return "0"
        return rl + im
