# Лабораторная №4, вариант 05.
# Было: solve возвращала максимальную глубину скобок () и [],
# при ошибке в скобках None, если скобок нет, то 0.
# Стало: новый параметр limit (целое >= 0), это допустимая глубина.
# Если глубина больше limit, тоже None.
# Глубина ровно limit разрешена.
def solve(text, limit):
    opened = []
    max_open = 0
    for i in text:
        if i == "(" or i == "[":
            opened.append(i)
            if len(opened) > max_open:
                max_open = len(opened)
        elif i == ")":
            if len(opened) == 0 or opened[-1] != "(":
                return None
            opened.pop()
        elif i == "]":
            if len(opened) == 0 or opened[-1] != "[":
                return None
            opened.pop()
    if opened:
        return None
    if max_open > limit:
        return None
    return max_open

print(solve('a[()]b()', 100))
print(solve('a[()]b()', 1))
print(solve('()[]', 0))
print(solve('[()]', 2))
print(solve('Данные', 0))
print(solve('[()()]', 1))