import random
from datetime import date

class Node:
    def __init__(self, last_name, gender, card_number, exp_date):
        self.last_name = last_name   
        self.gender = gender
        self.card_number = card_number
        self.exp_date = exp_date
        self.priority = random.random()
        self.left = None
        self.right = None

    def __str__(self):
        return f"{self.last_name:<12} | Стать: {self.gender} | Квиток: {self.card_number:<4} | Пріоритет: {self.priority:.3f}"

class BST:
    def __init__(self):
        self.root = None

    def rotate_right(self, y):
        x = y.left
        y.left = x.right
        x.right = y
        return x

    def rotate_left(self, x):
        y = x.right
        x.right = y.left
        y.left = x
        return y

    def _insert_recursive(self, node, last_name, gender, card_number, exp_date):
        if not node:
            return Node(last_name, gender, card_number, exp_date)
        
        if last_name < node.last_name:
            node.left = self._insert_recursive(node.left, last_name, gender, card_number, exp_date)
            if node.left and node.left.priority > node.priority:
                node = self.rotate_right(node)
                
        elif last_name > node.last_name:
            node.right = self._insert_recursive(node.right, last_name, gender, card_number, exp_date)

            if node.right and node.right.priority > node.priority:
                node = self.rotate_left(node)
                
        return node
                
        return node

    def add(self, last_name, gender, card_number, exp_date):
        self.root = self._insert_recursive(self.root, last_name, gender, card_number, exp_date)

    def _search_recursive(self, node, key):
        if not node or node.last_name == key:
            return node
        if key < node.last_name:
            return self._search_recursive(node.left, key)
        return self._search_recursive(node.right, key)

    def find(self, key):
        return self._search_recursive(self.root, key)
        
    def print_inorder(self, node):
        if node:
            self.print_inorder(node.left)
            print(node)
            self.print_inorder(node.right)


def main():
    treap = BST()
    
    students_data = [
        ("Шевчук", "Ж", 1010, date(2025, 11, 20)),
        ("Бойко", "Ж", 1088, date(2024, 5, 12)),
        ("Коваленко", "Ж", 1042, date(2027, 9, 1)),
        ("Мельник", "Ч", 2010, date(2023, 10, 5)),
        ("Авраменко", "Ч", 2200, date(2025, 1, 10)),
        ("Ткаченко", "Ч", 2150, date(2026, 8, 15))
    ]
    
    for data in students_data:
        treap.add(*data)

    print("--- ВМІСТ ДЕРЕВА ---")
    treap.print_inorder(treap.root)
    print("-" * 65)

    search_key = "Коваленко"
    print(f"\n--- Результат пошуку за ключем '{search_key}' ---")
    
    found_node = treap.find(search_key)
    if found_node:
        print(f"Знайдено: {found_node}")
    else:
        print("Вузол з таким ключем не знайдено.")

if __name__ == "__main__":
    main()