
print("Add the persons name that are part of the trip:")
from models import Person, Expense

print("\n==================== PERSON ENTRY ====================")
persons = []
while True:
    name = input("Enter person's name (or type 'done' to finish): ")
    if name.lower() == 'done':
        break
    person = Person(name)
    persons.append(person)

print(f"Added {len(persons)} persons to the trip.")
print("The name of the persons that are added to the trip:")
for index, person in enumerate(persons, start=1):
    print(f"{index}- {person.name}")

print("\n")
expenses = []
print("==================== EXPENSE ENTRY ====================")
while True:
    print("Add an expense of the Trip")
    expense_name = input("Enter expense type (or type 'done' to finish): ")
    if expense_name.lower() == 'done':
        break
    expense_amount = float(input("Enter expense amount: "))

    print("Enter the participants involved in this expense (comma separated names) thorugh the index-number :")
    for index, person in enumerate(persons, start=1):
        print(f"{index}- {person.name}")

    participant_indices = input("Enter participant indices (comma separated: eg 1,3,4): ")
    selected_indices = participant_indices.split(',')
    participants_list = []
    for idx in selected_indices:
        idx_participant = int(idx.strip()) - 1
        participants_list.append(persons[idx_participant])

    expense = Expense(expense_name, expense_amount, participants_list)
    expenses.append(expense)
    print(f"Added expense: {expense.expense_type} - Amount: {expense.amount} - Participants: {[p.name for p in participants_list]}")

print("\n==================== EXPENSE SUMMARY ====================")
print(f"Total expenses recorded: {len(expenses)}")
for index, expense in enumerate(expenses, start=1):
    print(f"{index}- {expense.expense_type}: {expense.amount} Participants: {[p.name for p in expense.participants]}")

total_expense = sum(expense.amount for expense in expenses)
print(f"Total Expense Amount: {total_expense}")


print("\n==================== EACH PERSON'S SHARE ====================")
for each_expenses in expenses:
    per_participant_cost = each_expenses.amount/len(each_expenses.participants)
    print(f"Expense: {each_expenses.expense_type} - Total Amount: {each_expenses.amount} - Each Participant Share: {per_participant_cost} - Participants: {[p.name for p in each_expenses.participants]}")
    # Update each participant's total expenses
    for participant in each_expenses.participants:
        participant.total_expenses += per_participant_cost
print("\nFinal Expense Distribution among Persons:")
for person in persons:
    print(f"{person.name}: Total Expenses = {person.total_expenses}")