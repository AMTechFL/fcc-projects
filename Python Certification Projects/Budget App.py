class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []
    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})
    def withdraw(self, amount, description=''):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        else:
            return False
    def get_balance(self):
        return sum([n['amount'] for n in self.ledger])
    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': f'Transfer to {category.name}'})
            category.ledger.append({'amount': amount, 'description': f'Transfer from {self.name}'})
            return True
        else:
            return False
    def check_funds(self, amount):
        return sum([n['amount'] for n in self.ledger]) >= amount
    def __str__(self):
        output = ''
        output += self.name.center(30, '*')
        for entry in self.ledger:
            output += f'\n{entry["description"][:23]:<23}{entry["amount"]:>7.2f}'
        output += f'\nTotal: {self.get_balance():.2f}'
        return output

def create_spend_chart(categories):
    title = "Percentage spent by category\n"
    total_withdrawal = 0
    each_category = []
    for category in categories:
        each_category.append(0)
        for entry in category.ledger:
            if entry['amount'] < 0:
                total_withdrawal += entry['amount']
                each_category[-1] += entry['amount']
    horizontal_line = '\n    -'
    for i, value in enumerate(each_category):
        each_category[i] = value / total_withdrawal * 100 // 10 * 10
        horizontal_line += '---'
    horizontal_line += '\n'
    graph = []
    for percentage in range(100, -1, -10):
        graph_line = f'{percentage:>3}| '
        for value in each_category:
            if value >= percentage:
                graph_line += 'o  '
            else:
                graph_line += '   '
        graph.append(graph_line)
    name_lines = []
    longest_name = max([len(cat.name) for cat in categories])
    for i in range(longest_name):
        name_line = '     '
        for category in categories:
            if i < len(category.name):
                name_line += category.name[i] + '  '
            else:
                name_line += '   '
        name_lines.append(name_line)
    return title + '\n'.join(graph) + horizontal_line + '\n'.join(name_lines)
