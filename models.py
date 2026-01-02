print("Hello this is Trip Money distribution app v1.0")

#class for person 
class Person:
    def __init__(self, name):
        self.name = name
        self.total_expenses = 0.0


#class for expenses
class Expense:
    def __init__(self, expense_type, amount, participants):
        self.expense_type = expense_type
        self.amount = amount
        self.participants = participants



        

    