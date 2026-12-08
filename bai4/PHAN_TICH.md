# PHAN TICH - AHAMOVE ROUTE CLI

## 1. Input, Output va luong chuong trinh

| Chuc nang | Input | Output binh thuong | Truong hop sai |
|---|---|---|---|
| Xem | Chon 1 | Danh sach diem theo thu tu | Lo trinh rong: khong co diem de in |
| Chen | Vi tri pos, ten | Chen dung vi tri, tra so diem dich | Vi tri ngoai 1..n+1, khong nguyen, ten rong hoac qua 40 ky tu: bao loi |
| Xoa | Vi tri pos | Ten diem da xoa va so diem dich | Lo trinh rong, vi tri ngoai 1..n hoac khong nguyen: bao loi |
| Dao | Chon 4, sau do 1 | Lo trinh dao nguoc va so lan doi cho | Lo trinh rong: 0 lan doi cho |
| Xoay | Chon 4, sau do 2, nhap k | Diem thu k len dau, tra so lan doi cho | k ngoai 1..n hoac khong nguyen: bao loi |
| Thoat | Chon 5 | Ket thuc chuong trinh | Menu sai: bao loi va hien lai menu |

Luong chuong trinh:
1. Tao lo trinh mau gom 5 diem.
2. In menu va nhan lua chon.
3. Nhan du lieu, kiem tra vi tri va ten neu can.
4. Goi ham nghiep vu, in ket qua. Neu ValueError thi in loi; khong thay doi lo trinh khi du lieu sai.
5. Quay lai menu cho den khi chon 5.

## 2. Chen va xoa diem dung

Goi n la so diem truoc thao tac; pos la vi tri tinh tu 1.

| Vi tri | Chen | Xoa |
|---|---:|---:|
| Dau (1) | n | n-1 |
| Giua (pos) | n-pos+1 | n-pos |
| Cuoi | 0 (pos=n+1) | 0 (pos=n) |

Khi chen, them mot o cuoi roi dich tu cuoi ve dau de khong ghi de diem chua dich. Khi xoa, dich tu trai sang phai, sau do pop() bo o cuoi.

- Chen va xoa o dau, giua: O(n) trong truong hop xau nhat.
- Chen cuoi: O(1) khau hao; co the O(n) neu list Python mo rong vung nho.
- Xoa cuoi: O(1) khau hao.
- Bo nho phu cua vong dich: O(1), khong tinh vung nho cua list.

## 3. Xoay lo trinh k = 3

Ban dau: [Kho Quan 1, Cho Ben Thanh, Nha tho Duc Ba, Landmark 81, Thao Dien]

| Buoc | Lo trinh | So lan doi cho |
|---|---|---:|
| Dao 2 diem dau | [Cho Ben Thanh, Kho Quan 1, Nha tho Duc Ba, Landmark 81, Thao Dien] | 1 |
| Dao 3 diem sau | [Cho Ben Thanh, Kho Quan 1, Thao Dien, Landmark 81, Nha tho Duc Ba] | 1 |
| Dao ca 5 diem | [Nha tho Duc Ba, Landmark 81, Thao Dien, Kho Quan 1, Cho Ben Thanh] | 2 |

Tong: 4 lan doi cho.

Chia lo trinh thanh A (k-1 diem dau) va B (cac diem con lai). Dao A va B, sau do dao ca list se thu duoc B + A, giu nguyen thu tu ben trong moi doan.

So lan doi cho khi k > 1: (k-1)//2 + (n-k+1)//2 + n//2. Tong khong qua n. Khi k=1, ham tra 0 va giu nguyen list. Khi k=n, diem cuoi len dau.

Dao nguoc va xoay co thoi gian O(n), bo nho phu O(1). Cach cat lat tao list moi can O(n) bo nho phu.

## 4. Kiem tra

- Chen dau: dich n diem; chen cuoi: dich 0 diem.
- Xoa cuoi: dich 0 diem; xoa list rong: ValueError.
- Ten rong, vi tri sai: ValueError, list giu nguyen.
- Xoay 5 diem voi k=3: [3, 4, 5, 1, 2], 4 lan doi cho.
- Xoay 200000 diem voi k=100001: diem dau 100000, diem cuoi 99999, 200000 lan doi cho. Thoi gian do trong moi truong kiem tra: 0.0192 giay.
- Menu sai: bao loi va tiep tuc.

Bo kiem tra rut gon khong dau dat 6/6 muc. Day khong phai bo kiem tra goc; thong bao va du lieu mau khong dau khac de goc.
