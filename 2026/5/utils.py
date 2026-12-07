class FancyMicrowave:

    def __init__(self, startValue = "0"):
        self.value = startValue

    def getValue(self):
        return self.value

    def append(self, num: str):
        self.value = self.value + num if self.value != "0" else num

    def multiply(self, num: str):
        self.value = str(int(self.value) * int(num))

    def divide(self, num: str):
        self.value = str(int(self.value) // int(num))

    def replace(self, num1, num2):
        self.value = self.value.replace(num1, num2)

    def oct(self):
        numToConvert = int(self.value)

        remainders = []
        while numToConvert > 0:
            remainders.append(str(numToConvert % 8))
            numToConvert //= 8

        self.value = "".join(remainders[::-1]) if len(remainders) > 0 else "0"


    def bksp(self):
        self.value = self.value[:-1]
        if self.value == "":
            self.value = "0"

    def press(self, button):
        if button == "[bksp]":
            self.bksp()
        elif button == "[oct]":
            self.oct()
        elif "->" in button:
            vals = button.split("->")
            self.replace(vals[0][1:], vals[1][:-1])
        elif "/" in button:
            self.divide(button[2:-1])
        elif "*" in button:
            self.multiply(button[2:-1])
        else:
            self.append(button[1:-1])