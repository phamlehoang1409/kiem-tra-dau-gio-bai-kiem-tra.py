# # Cau 1
# so_luong = int(input("Nhap so luong ton kho :"))
#
# if so_luong >= 50:
#     print("Tinh trang : Hang day kho")
# elif 10 <= so_luong < 50:
#     print("Tinh trang : Muc an toan")
# elif so_luong < 10:
#     print("Tinh trang : Sap het hang can bao cao nhap them")
# else:
#     print("Khong co hang")
#
# # Cau 2
# tong_so_hang_loi = 0
# while True :
#   hang_loi = int(input("Nhap hang loi :"))
#
#   if hang_loi == -1:
#       break
#   tong_so_hang_loi += hang_loi
# print("Tong so hang loi trong ngay ",tong_so_hang_loi)

# Cau 3
ton_kho = 100
while True :
    so_luong = int(input("Nhap so luong muon xuat :"))
    if so_luong < 0:
        print("Khong nhap so am")
    elif so_luong > ton_kho:
        print("Kho khong du hang,nhap lai")
