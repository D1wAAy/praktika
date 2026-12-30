# Лабораторная работа №5
# Вариант 05 — Стойка выдачи
# Вход: команды и число K.
# Выход: список результатов выполнения команд.
# Хранение: словарь journal, список order, множество used.
# Первый алгоритм: подсчёт через словарь.
# Второй алгоритм: подсчёт перебором записей.
# Выбран первый алгоритм, так как он быстрее.

def sort_result(result):
    for i in range(len(result)):
        for j in range(i + 1, len(result)):
            if result[i][1] < result[j][1] or (
                result[i][1] == result[j][1]
                and result[i][0] > result[j][0]
            ):
                result[i], result[j] = result[j], result[i]
    return result
def report1(records, K):
    totals = {}
    for code, books in records:
        totals[code] = totals.get(code, 0) + books
    result = [(code, total) for code, total in totals.items()]
    result = sort_result(result)
    return [code for code, total in result[:K]]
def report2(records, K):
    codes = []
    for code, books in records:
        if code not in codes:
            codes.append(code)
    result = []
    for code in codes:
        total = 0
        for reader, books in records:
            if reader == code:
                total += books
        result.append((code, total))
    result = sort_result(result)
    return [code for code, total in result[:K]]
def get_records(journal, order, L=None, R=None):
    records = []
    for id in order:
        if id in journal:
            t, record = journal[id]
            if L is None or L <= t < R:
                records.append(record)
    return records
def process(commands, K):
    journal = {}
    order = []
    used = set()
    answers = []
    for command in commands:
        action = command[0]
        if action == "ADD":
            id, t, record = command[1:]
            if id in used:
                answers.append(False)
            else:
                journal[id] = (t, record)
                order.append(id)
                used.add(id)
                answers.append(True)
        elif action == "EDIT":
            id, t, record = command[1:]
            if id not in journal:
                answers.append(False)
            else:
                journal[id] = (t, record)
                answers.append(True)
        elif action == "DROP":
            id = command[1]
            if id not in journal:
                answers.append(False)
            else:
                del journal[id]
                answers.append(True)
        elif action in ("REPORT", "CHECK"):
            L = None
            R = None
            if len(command) == 3:
                L, R = command[1], command[2]
                if L >= R:
                    answers.append(None)
                    continue
            records = get_records(journal, order, L, R)
            result = report1(records, K)
            assert result == report2(records, K)
            if action == "REPORT":
                answers.append(result)
            elif result:
                answers.append(result[-1])
            else:
                answers.append(None)
    return answers
def all_tests():
    test_a = [
        ("ADD", 1, 1, ("A", 2)),
        ("ADD", 2, 2, ("C", 4)),
        ("ADD", 3, 3, ("B", 4)),
        ("ADD", 4, 1, ("A", 3)),
        ("REPORT",),
        ("REPORT", 1, 3),
        ("CHECK",),
        ("CHECK", 1, 3)
    ]
    test_b = [
        ("ADD", 1, 1, ("A", 2)),
        ("ADD", 2, 2, ("B", 1)),
        ("REPORT",),
        ("EDIT", 2, 2, ("B", 5)),
        ("REPORT",),
        ("DROP", 1),
        ("REPORT",)
    ]
    test_c = [
        ("ADD", 1, 1, ("A", 2)),
        ("REPORT",),
        ("ADD", 1, 2, ("A", 100)),
        ("EDIT", 99, 1, ("B", 5)),
        ("REPORT",),
        ("ADD", 2, 2, ("B", 3)),
        ("REPORT",)
    ]
    test_d = [
        ("ADD", 1, 1, ("A", 1)),
        ("ADD", 2, 2, ("B", 2)),
        ("ADD", 3, 3, ("C", 2)),
        ("REPORT",),
        ("CHECK",),
        ("REPORT", 5, 5),
        ("CHECK", 5, 2)
    ]
    tests = [
        ("Тест А", test_a, 2),
        ("Тест Б", test_b, 2),
        ("Тест В", test_c, 2),
        ("Тест Г", test_d, 5)
    ]
    for name, commands, K in tests:
        print(name)
        print(process(commands, K))
if __name__ == "__main__":
    all_tests()