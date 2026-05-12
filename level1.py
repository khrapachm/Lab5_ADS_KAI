from datetime import date

class Student:
    def __init__(self, last_name, gender, card_number, expiration_date):
        self.last_name = last_name
        self.gender = gender
        self.card_number = card_number
        self.expiration_date = expiration_date

    def is_expired(self):
        return date.today() > self.expiration_date

    def __str__(self):
        status = "-" if self.is_expired() else "Дійсний"
        return f"{self.last_name:<14} | Стать: {self.gender} | Квиток: {self.card_number:<5} | Дійсний до: {self.expiration_date.strftime('%d.%m.%Y')} [{status}]"

def search_male(arr, target):
    low = -1
    high = -1
    
    for i in range(len(arr)):
        if arr[i].gender == 'Ч':
            if low == -1:
                low = i
            high = i
            
    if low == -1:
        return -1

    while low <= high and target >= arr[low].card_number and target <= arr[high].card_number:
        if low == high or arr[low].card_number == arr[high].card_number:
            if arr[low].card_number == target:
                return low
            return -1
            
        pos = low + int(((float(high - low) / (arr[high].card_number - arr[low].card_number)) * (target - arr[low].card_number)))
        
        if arr[pos].card_number == target:
            return pos
        if arr[pos].card_number < target:
            low = pos + 1
        else:
            high = pos - 1
            
    return -1

def main():
    students = [
        Student("Шевчук", "Ж", 1010, date(2025, 11, 20)),
        Student("Коваленко", "Ж", 1042, date(2027, 9, 1)),
        Student("Бойко", "Ж", 1088, date(2024, 5, 12)),
        Student("Ткаченко", "Ж", 1105, date(2026, 1, 15)),
        Student("Кравченко", "Ж", 1150, date(2026, 3, 10)),
        Student("Олійник", "Ж", 1199, date(2023, 8, 24)),
        Student("Поліщук", "Ж", 1240, date(2027, 12, 31)),
        Student("Марченко", "Ж", 1300, date(2025, 2, 28)),
        Student("Лисенко", "Ж", 1355, date(2025, 7, 14)),
        Student("Савченко", "Ж", 1402, date(2026, 6, 10)),
        Student("Іванова", "Ж", 1450, date(2026, 10, 10)),
        
        Student("Мельник", "Ч", 2010, date(2023, 10, 5)),
        Student("Шевченко", "Ч", 2055, date(2027, 5, 20)),
        Student("Бондаренко", "Ч", 2089, date(2025, 12, 1)),
        Student("Мороз", "Ч", 2120, date(2027, 4, 15)),
        Student("Кравчук", "Ч", 2185, date(2026, 8, 30)),
        Student("Коваль", "Ч", 2201, date(2024, 2, 14)),
        Student("Павленко", "Ч", 2250, date(2027, 11, 11)),
        Student("Рудницький", "Ч", 2310, date(2026, 9, 9)),
        Student("Гаврилюк", "Ч", 2400, date(2027, 1, 1)),
        Student("Сидоренко", "Ч", 2555, date(2023, 7, 7)),
        Student("Петренко", "Ч", 2604, date(2026, 6, 28))
    ]

    print("--- ВМІСТ МАСИВУ ---")
    for student in students:
        print(student)

    print("\n--- РЕЗУЛЬТАТИ ---")
    
    test_cards = [2089, 2555, 1300, 3000]
    
    for card in test_cards:
        idx = search_male(students, card)
        print(f"Пошук квитка № {card}: ", end="")
        
        if idx != -1:
            student = students[idx]
            if student.is_expired():
                print(f"Знайдено ({student.last_name}). Термін дії ЗАВЕРШИВСЯ.")
            else:
                print(f"Знайдено ({student.last_name}). Термін дії ТРИВАЄ.")
        else:
            print("Не знайдено або не належить студенту-чоловіку.")

if __name__ == "__main__":
    main()