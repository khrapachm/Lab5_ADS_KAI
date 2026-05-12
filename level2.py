from datetime import date

class Node:
    def __init__(self, last_name, gender, card_number, exp_date):
        self.last_name = last_name
        self.gender = gender
        self.card_number = card_number
        self.exp_date = exp_date
        self.left = None
        self.right = None

    def __str__(self):
        return f"{self.last_name:<14} | Стать: {self.gender} | Квиток: {self.card_number:<5} | Дійсний до: {self.exp_date.strftime('%d.%m.%Y')}"

class BST:
    def __init__(self):
        self.root = None

    def _insert_recursive(self, node, last_name, gender, card_number, exp_date):
        if not node:
            return Node(last_name, gender, card_number, exp_date)
        
        if last_name < node.last_name:
            node.left = self._insert_recursive(node.left, last_name, gender, card_number, exp_date)
        elif last_name > node.last_name:
            node.right = self._insert_recursive(node.right, last_name, gender, card_number, exp_date)
            
        return node

    def add(self, last_name, gender, card_number, exp_date):
        self.root = self._insert_recursive(self.root, last_name, gender, card_number, exp_date)

    def rotate_left(self, node):
        if not node or not node.right:
            return node
        
        new_root = node.right
        node.right = new_root.left
        new_root.left = node
        
        return new_root

    def rotate_right(self, node):
        if not node or not node.left:
            return node
        
        new_root = node.left
        node.left = new_root.right
        new_root.right = node
        
        return new_root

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
    tree = BST()
    
    tree.add("Шевчук", "Ж", 1010, date(2025, 11, 20))
    tree.add("Бойко", "Ж", 1088, date(2024, 5, 12))
    tree.add("Коваленко", "Ж", 1042, date(2027, 9, 1))
    tree.add("Мельник", "Ч", 2010, date(2023, 10, 5))
    tree.add("Авраменко", "Ч", 2200, date(2025, 1, 10))
    tree.add("Ткаченко", "Ч", 2150, date(2026, 8, 15))

    print("--- ВМІСТ ДЕРЕВА ---")
    tree.print_inorder(tree.root)
    print("-" * 60)

    search_keys = ["Коваленко", "Петренко", "Мельник"]
    
    print("--- РЕЗУЛЬТАТИ ---")
    for key in search_keys:
        result_node = tree.find(key)
        if result_node:
            print(f"Вузол з ключем '{key}' знайдено:")
            print(f" -> {result_node}")
        else:
            print(f"Вузол з ключем '{key}' НЕ знайдено.")

if __name__ == "__main__":
    main()