class RBI:
    def intrest(self):
        return 5
class AXIS(RBI):
    def intrest(self):
        return 7
bank=AXIS()
print(f"{bank.intrest()}%")