

class Temperature:
    def __init__(self, celsius=0.0):
        self._celsius = float(celsius)

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, celsius):
        if celsius >= -273.15:
            self._celsius = celsius
        else:
            raise ValueError("can't take value less than -273.15")

    @celsius.deleter
    def celsius(self):
        self._celsius = 0.0

    @property
    def fahrenheit(self):
        fahrenheit = (self._celsius * 9/5) + 32
        return fahrenheit

    @fahrenheit.setter
    def fahrenheit(self, fahrenheit):
        celsius = (fahrenheit - 32) * 5/9
        self._celsius = celsius
        # print(f"temperature: {celsius}C")

    @fahrenheit.deleter
    def fahrenheit(self):
        self._celsius = 0.0

    def __str__(self):
        return f"Temperature: {self._celsius}C/{self.fahrenheit}F"
