from typing import List, Dict
from dataclasses import dataclass


@dataclass
class PrintJob: # це клас для представлення завдання на друк, який містить інформацію про ідентифікатор, об'єм, пріоритет та час друку
    id: str
    volume: float
    priority: int
    print_time: int


@dataclass
class PrinterConstraints: # це клас для представлення обмежень принтера, який містить інформацію про максимальний об'єм та максимальну кількість предметів, які можна друкувати одночасно 
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    """
    Оптимізує чергу 3D-друку згідно з пріоритетами та обмеженнями принтера.
    """

    # Перетворюємо словники на об'єкти PrintJob
    jobs = [
        PrintJob(
            id=job["id"],
            volume=job["volume"],
            priority=job["priority"],
            print_time=job["print_time"]
        )
        for job in print_jobs
    ]

    # Перетворюємо словник обмежень на об'єкт PrinterConstraints
    printer_limits = PrinterConstraints(
        max_volume=constraints["max_volume"],
        max_items=constraints["max_items"]
    )

    # Сортуємо завдання за пріоритетом
    sorted_jobs = sorted(jobs, key=lambda job: job.priority)

    # Тут зберігаємо групи завдань
    groups = []

    # Поточна група моделей для одночасного друку
    current_group = []

    # Поточний об'єм групи
    current_volume = 0

    # Формуємо групи
    for job in sorted_jobs:
        can_add_by_volume = current_volume + job.volume <= printer_limits.max_volume
        can_add_by_items = len(current_group) < printer_limits.max_items

        if can_add_by_volume and can_add_by_items:
            current_group.append(job)
            current_volume += job.volume
        else:
            groups.append(current_group)
            current_group = [job]
            current_volume = job.volume

    # Додаємо останню групу
    if current_group:
        groups.append(current_group)

    # Рахуємо загальний час друку
    total_time = 0

    # Тут зберігаємо фінальний порядок друку
    print_order = []


    for group in groups:
        group_ids = [job.id for job in group]

        # Додаємо ID моделей у фінальний порядок друку
        print_order.extend(group_ids)

        # Час друку групи = максимальний час серед моделей у групі
        group_time = max(job.print_time for job in group)

        # Додаємо час цієї групи до загального часу
        total_time += group_time

    return {
        "print_order": print_order,
        "total_time": total_time
    }
 


# Тестування
def test_printing_optimization():
    # Тест 1: Моделі однакового пріоритету
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    # Тест 2: Моделі різних пріоритетів
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120}, # лабораторна
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90}, # дипломна
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150} # особистий  
    ]

    # Тест 3: Перевищення обмежень об'єму
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок друку: {result1['print_order']}")
    print(f"Загальний час: {result1['total_time']} хвилин")

    print("\nТест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок друку: {result2['print_order']}")
    print(f"Загальний час: {result2['total_time']} хвилин")

    print("\nТест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок друку: {result3['print_order']}")
    print(f"Загальний час: {result3['total_time']} хвилин")


if __name__ == "__main__":
    test_printing_optimization()