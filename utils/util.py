from math import isclose
class Util:
    ABS_TOL = 0.001
    ZERO = 0

    @classmethod
    def is_zero(cls, number: float) -> bool:
        return isclose(cls.ZERO, number, abs_tol=cls.ABS_TOL)

    @classmethod
    def align_zero(cls, number: float) -> float:
        return cls.ZERO if cls.is_zero(number) else number