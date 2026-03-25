class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False

    def get_balance(self):
        return sum(item["amount"] for item in self.ledger)

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {category.name}")
            category.deposit(amount, f"Transfer from {self.name}")
            return True
        return False

    def check_funds(self, amount):
        return self.get_balance() >= amount

    def __str__(self):
        # Header line
        title = self.name.center(30, "*")
        items = ""
        for item in self.ledger:
            # Format description (23 chars) and amount (7 chars, 2 decimal places)
            desc = f"{item['description'][:23]:<23}"
            amt = f"{item['amount']:>7.2f}"
            items += f"{desc}{amt}\n"
        
        total = f"Total: {self.get_balance():.2f}"
        return f"{title}\n{items}{total}"


def create_spend_chart(categories):
    # 1. Calculate the total spent in each category (only withdrawals)
    spent_amounts = []
    for cat in categories:
        spent = sum(-item['amount'] for item in cat.ledger if item['amount'] < 0)
        spent_amounts.append(spent)
    
    total_spent = sum(spent_amounts)
    
    # 2. Calculate percentages rounded down to the nearest 10
    # Handle division by zero just in case
    percentages = []
    for amount in spent_amounts:
        if total_spent > 0:
            percentages.append(int((amount / total_spent) * 100 // 10) * 10)
        else:
            percentages.append(0)

    # 3. Build the Chart String
    res = "Percentage spent by category\n"
    
    # Y-axis and Bars
    for i in range(100, -1, -10):
        res += f"{str(i).rjust(3)}| "
        for p in percentages:
            res += "o  " if p >= i else "   "
        res += "\n"
    
    # Horizontal line
    res += "    " + "-" * (len(categories) * 3 + 1) + "\n"
    
    # X-axis (Vertical Category Names)
    max_name_length = max(len(cat.name) for cat in categories)
    for i in range(max_name_length):
        res += "     "
        for cat in categories:
            if i < len(cat.name):
                res += f"{cat.name[i]}  "
            else:
                res += "   "
        if i < max_name_length - 1:
            res += "\n"
            
    return res