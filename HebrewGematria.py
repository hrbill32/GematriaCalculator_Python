class HebrewGematria:
    Dictionary = \
        {
            'A':1,
            'B':2,
            'C':3,
            'G':3,
            'D':4,
            'E':5,
            'F':6,
            'U':6,
            'V':6,
            'W':6,
            'Y':6,
            'Z':7,
            'H':8,
            'J':10,
            'I':10,
            'K':20,
            'L':30,
            'M':40,
            'N':50,
            'X':60,
            'O':70,
            'P':80,
            'Q':100,
            'R':200,
            'S':300,
            'T':400
         }

    def __new__(cls, *args, **kwargs):
        raise TypeError("Static class cannot be instantiated.")

    #finished, tested
    @staticmethod
    def Calculate(input):
        if input=="": return 0
        sum=0
        for c in input:
            upper=c.upper()
            value = HebrewGematria.Dictionary.get(upper)
            if value is None: raise ValueError()
            sum+=value
        return sum