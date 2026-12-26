from Circuit_Calculator import log_result
import math
class Resistor:
    def __init__(self, resistance):
        self.resistance = resistance

    @property
    def resistance(self) -> float:
        return self._resistance

    @resistance.setter
    def resistance(self, resistance: float):
        if resistance <= 0:
            raise ValueError("Resistance cannot be negative or zero.")
        self._resistance = resistance

    def current(self, voltage):
        current = voltage/ self.resistance
        return current
    def voltage_drop(self, current):
        drop = current * self.resistance
        return drop
    def power_output(self, voltage):
        power = (voltage ** 2) / self.resistance
        return power
    def __str__(self):
        return f"The resistor is {str(self.resistance)} ohms"

from Circuit_Calculator import resistance_series, resistance_parallel
class Circuit:
    def __init__(self, s_resistors, p_resistors):
        self.s_resistors = []
        self.p_resistors = []
        for r in s_resistors:
            self.add_series(r)
        for r in p_resistors:
            self.add_parallel(r)
    def total_series(self):
        s_list = []
        for r in self.s_resistors:
            s_list.append(r.resistance)
        return resistance_series(s_list)
    def total_parallel(self):
        p_list = []
        for r in self.p_resistors:
            p_list.append(r.resistance)
        return resistance_parallel(p_list)
    def add_series(self, resistor):
        self.s_resistors.append(resistor)
    def add_parallel(self, resistor):
        self.p_resistors.append(resistor)
    def total_resistance(self):
        parallel = self.total_parallel()
        series = self.total_series()
        return series + parallel
    def __str__(self):
        pass
        series = [r.resistance for r in self.s_resistors]
        parallel = [r.resistance for r in self.p_resistors]
        return f"The list of series resistors is {series} and the list of parallel resistors is {parallel}"


if __name__ == "__main__":
    r1 = Resistor(5)
    series = [Resistor(5), Resistor(10), Resistor(5)]
    parallel = [Resistor(5), Resistor(10), Resistor(5)]

    r2 = Circuit(series, parallel)
    print(r2)
    print(r1)

    r1.current(20)
    r1.voltage_drop(8)

    c = Circuit([Resistor(5), Resistor(10)], [Resistor(5), Resistor(10)])
    for r in c.p_resistors:
        print(r.resistance)
    print(c.total_resistance())
    print(c)