class Department:
    def __init__(self, name=None):
        self.name = name
        self.staffs = []

    def addStaff(self, staff):
        self.staffs.append(staff)

    def calculateTotals(self):
        total_income = 0
        total_tax = 0

        for staff in self.staffs:
            total_income += staff.yearIncome()
            total_tax += staff.calculateTax(staff.yearIncome())

        return total_income, total_tax

    def displayResults(self):
        total_income, total_tax = self.calculateTotals()

        average_income = total_income / len(self.staffs)
        average_tax = total_tax / len(self.staffs)

        print(f"Total Income: {total_income:.2f}   Average Income: {average_income:.2f}")
        print(f"Total Tax: {total_tax:.2f}       Average Tax: {average_tax:.2f}")

        for staff in self.staffs:
            print(f"{staff.name} - Annual Income: {staff.yearIncome():,.2f} Baht - Tax to Pay: {staff.calculateTax(staff.yearIncome()):,.2f} Baht")