SAMPLE = ['Kho Quan 1', 'Cho Ben Thanh', 'Nha tho Duc Ba', 'Landmark 81', 'Thao Dien']


def make_route():
    return SAMPLE.copy()


def check_name(name):
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError('Ten diem dung phai co tu 1 den 40 ky tu')
    return name


def insert_stop(route, pos, name):
    n = len(route)
    if pos < 1 or pos > n + 1:
        raise ValueError(f'Vi tri phai tu 1 den {n + 1}')
    name = check_name(name)
    route.append(None)
    # Dich tu cuoi ve dau
    for i in range(n, pos - 1, -1):
        route[i] = route[i - 1]
    route[pos - 1] = name
    return n - pos + 1


def remove_stop(route, pos):
    n = len(route)
    if pos < 1 or pos > n:
        raise ValueError(f'Vi tri phai tu 1 den {n}')
    name = route[pos - 1]
    # Dich cac diem phia sau sang trai
    for i in range(pos - 1, n - 1):
        route[i] = route[i + 1]
    route.pop()
    return name, n - pos


def reverse_range(route, i, j):
    swaps = 0
    while i < j:
        route[i], route[j] = route[j], route[i]
        i += 1
        j -= 1
        swaps += 1
    return swaps


def reverse_route(route):
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    n = len(route)
    if k < 1 or k > n:
        raise ValueError(f'Vi tri phai tu 1 den {n}')
    if k == 1:
        return 0
    # Dao doan dau, doan sau, roi ca lo trinh
    a = reverse_range(route, 0, k - 2)
    b = reverse_range(route, k - 1, n - 1)
    c = reverse_route(route)
    return a + b + c
