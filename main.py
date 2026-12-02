transactions = []  
next_id=1
# Function To Display Menu 
def main():
    choice=0
    while choice!=10:
        print("====== EXPENSE TRACKER ======")
        print("1. Add Income\n"
        "2. Add Expense\n"
        "3. View Transactions\n"
        "4. Search Transaction\n"
        "5. Update Transaction\n"
        "6. Delete Transaction\n"
        "7. Total Income\n"
        "8. Total Expenses\n"
        "9. Available Balance\n"
        "10. Exit\n")
        try:
            choice=int(input("Enter your choice:"))
        except ValueError:
            print("enter only numeric data")
            continue
        if choice < 1 or choice > 10:
            print("Invalid choice!")    
        elif choice==10:
            print("Thank you for using Expense Tracker!.")
        elif choice==1:
            add_income()
        elif choice==2:
            add_expense()
        elif choice==3:
            view_transactions()
        elif choice==4:
            search_transaction()
        elif choice==5:
            update_transaction()
        elif choice==6:
            delete_transaction()
        elif choice==7:
            total_income()
        elif choice==8:
            total_expense()
        elif choice==9:
            available_balance()
            
# Function To Add Income
def add_income():
    global next_id 
    try:
        amount = int(input("Enter amount = "))
    except ValueError:
        print("Enter only numeric data")
        return

    if amount <= 0:
        print("Amount must be greater than zero")
        return

    category = input("Enter income category = ")
    if not category.strip():
        print("Category cannot be empty")
        return
    transaction = {
        "id": next_id,
        "type": "Income",
        "amount": amount,
        "category": category
    }

    transactions.append(transaction)
    next_id+=1
    print("Income added successfully!")

# Function To Add Expense 
def add_expense():
    global next_id
    try:
        amount=int(input("Enter amount = "))
    except ValueError:
        print("Enter only numeric data")
        return
    if amount<=0:
        print("Enter valid amount")
        return
    category=input("Enter cateory on which amount spend = ")
    if not category.strip():
        print("Category cannot be empty")
        return
    transaction={
        "id":next_id,
        "type":"Expense",
        "amount":amount,
        "category":category
    }
    transactions.append(transaction)
    next_id+=1
    print("Expense added successfully!")

# Fuction To All View Transactions
def view_transactions():
    if not transactions:
        print("No transactions found!")
        return
    else:
        for i in transactions:
            print("----------------------")
            print(f"ID = {i['id']}")
            print(f"Type = {i['type']}")
            print(f"Amount = {i['amount']}")
            print(f"category = {i['category']}")
            

# Fuction To Search Specific Transaction
def search_transaction():
    if not transactions:
        print("No transactions found!")
        return
    else:
        try:
            key=int(input("Enter transaction id = "))
        except ValueError:
            print("Enter numeric data only")
            return
        for i in transactions:
            if key==i['id']:
                print("-------------------")
                print("Transaction Found")
                print(f"ID = {i['id']}")
                print(f"Type = {i['type']}")
                print(f"Amount = {i['amount']}")
                print(f"category = {i['category']}")
                break
        else:
            print("Transaction not found")
  
# Fuction To Update Specific Transaction                  
def update_transaction():
    if not transactions:
        print("Empty Transactions")
        return
    try:
        key=int(input("Enter ID to update = "))
    except ValueError:
        print("Enter numeric data only")
        return
    for i in transactions:
        if key==i['id']:
            print("Transaction Found")
            print(f"ID = {i['id']}")
            print(f"Type = {i['type']}")
            print(f"Amount = {i['amount']}")
            print(f"category = {i['category']}")
            break
    else:
        print("Transaction not found")
        return
    value=input("Enter 'A' to update amount or 'C' to update category = ")
    
    if value=='a' or value=='A':
       try:
           amount = int(input("Enter amount = "))
           if amount <= 0:
                print("Amount must be greater than zero")
                return
       except ValueError:
           print("Enter only numeric data")
           return 
       i['amount']=amount
       print("Transaction Updated Sucessfully")
    elif value=='c' or value=='C':
        category=input("Enter new category =")
        if not category.strip():
            print("Category cannot be empty")
            return
        i['category']=category
        print("Transaction Updated Sucessfully")
    else:
        print("Invalid Choice")

# Fuction To Delete a Transaction
def delete_transaction():
    if not transactions:
        print("Empty Transactions")
        return
    try:
            key=int(input("Enter ID to Delete = "))
    except ValueError:
        print("Enter numeric data only")
        return
    for i in transactions:
        if key == i['id']:
            print("Transaction Found")
            print(f"ID = {i['id']}")
            print(f"Type = {i['type']}")
            print(f"Amount = {i['amount']}")
            print(f"category = {i['category']}")
            transactions.remove(i)
            print("transaction delted sucessfully")
            break
    else:
        print("Transaction not Found")
     
# Fuction To  Caluculate Total Income 
def total_income():
    total=0
    for i in transactions:
        if i['type']=="Income":
            total+=i['amount']
    print(f"Total Income = {total}")

# Fuction To  Caluculate Total Expense
def total_expense():
    total=0
    for i in transactions:
        if i['type']=="Expense":
            total+=i['amount']
    print(f"Total Expense = {total}")
    
    
# Fuction To  Caluculate Balance Amount
def available_balance():
    balance=0
    ti=0
    e=0
    for i in transactions:
        if i['type']=="Income":
            ti+=i['amount']
        else:
            e+=i['amount']
    balance=ti-e
    print(f"Balance Amount = {balance}")


# Fuction To Save Data
def save_transactions():
    with open("transactions.txt","w")as file:
        for i in transactions:
            file.write(f"{i['id']},{i['type']},{i['amount']},{i['category']}\n")
        print("Transactions Saved Sucessfully!")
transactions = []
next_id = 1


# Fuction To Load Previous Data in to List
def load_transactions():
    global next_id
    try:
        with open("transactions.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")
                transaction = {
                    "id": int(data[0]),
                    "type": data[1],
                    "amount": int(data[2]),
                    "category": data[3]
                }
                transactions.append(transaction)
                if transaction["id"] >= next_id:
                    next_id = transaction["id"] + 1
        print("Transactions Loaded Successfully!")
    except FileNotFoundError:
        print("No previous transactions found. Starting fresh!")

load_transactions()
main()
save_transactions()
