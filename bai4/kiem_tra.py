from lo_trinh import *
import subprocess
import sys
import time

# 1. Chen
r = make_route()
assert insert_stop(r, 2, 'X') == 4
assert r[1] == 'X' and r[2] == 'Cho Ben Thanh'
assert insert_stop(r, 7, 'Y') == 0
assert insert_stop(r, 1, 'Z') == 7
try:
    insert_stop(r, 1, ' ')
    assert False
except ValueError:
    assert len(r) == 8
print('1. Chen: DAT')

# 2. Xoa
r = make_route()
assert remove_stop(r, 3) == ('Nha tho Duc Ba', 2)
assert remove_stop(r, 4) == ('Thao Dien', 0)
try:
    remove_stop([], 1)
    assert False
except ValueError:
    pass
print('2. Xoa: DAT')

# 3. Dao
r = [1, 2, 3, 4, 5]
assert reverse_route(r) == 2
assert r == [5, 4, 3, 2, 1]
assert reverse_route([]) == 0
print('3. Dao: DAT')

# 4. Xoay
r = [1, 2, 3, 4, 5]
assert rotate_route(r, 3) == 4
assert r == [3, 4, 5, 1, 2]
assert rotate_route(r, 1) == 0
rotate_route(r, 5)
assert r == [2, 3, 4, 5, 1]
print('4. Xoay: DAT')

# 5. Xoay 200000 diem
r = list(range(200000))
start = time.perf_counter()
assert rotate_route(r, 100001) == 200000
elapsed = time.perf_counter() - start
assert r[0] == 100000 and r[-1] == 99999
assert elapsed < 2
print('5. Xoay lon: DAT', round(elapsed, 4), 'giay')

# 6. Menu
keys = '1\n2\n2\nVincom Dong Khoi\n2\n9\nX\n3\n0\n4\n2\n3\n1\n4\n1\n3\nabc\n2\n1\n\n4\n5\nx\n5\n'
result = subprocess.run([sys.executable, 'main.py'], input=keys, text=True, capture_output=True, timeout=10)
assert result.returncode == 0
out = result.stdout
for message in ['Da chen vao vi tri 2 (dich 4 diem).', 'Loi: Vi tri phai tu 1 den 7', 'Loi: Vi tri phai tu 1 den 6', 'Da xoay (6 lan doi cho).', 'Da dao nguoc (3 lan doi cho).', 'Loi: Vi tri phai la so nguyen', 'Loi: Ten diem dung phai co tu 1 den 40 ky tu', 'Lua chon khong hop le.', 'Lua chon khong hop le, vui long nhap so tu 1 den 5.', 'Chuc tai xe giao hang thuan loi!']:
    assert message in out, message
print('6. Menu: DAT')
print('Ket qua: 6/6 muc dat')
