import json

ds_cau_thu = []

while True:
    print("\n===== QUAN LY CAU THU BONG DA =====")
    print("1. Hien thi danh sach cau thu")
    print("2. Them moi cau thu")
    print("3. Cap nhat thong tin cau thu")
    print("4. Xoa cau thu")
    print("5. Tim kiem cau thu")
    print("6. Sap xep danh sach cau thu")
    print("7. Thong ke danh hieu")
    print("8. Thong ke so luong cau thu theo danh hieu")
    print("9. Hien thi cau thu co nhieu va it danh hieu nhat")
    print("0. Thoat")

    chon = input("Nhap lua chon: ")

    if chon == "1":
        try:
            f = open("data.json", "r", encoding="utf-8")
            ds_cau_thu = json.load(f)
            f.close()

            print("\nDANH SACH CAU THU")
            print("-" * 90)
            print("MaCT\tTenCT\tSoTran\tBanThang\tKienTao\tDiem\tDanhHieu")

            for ct in ds_cau_thu:
                print(
                    ct["ma_ct"], "\t",
                    ct["ten_ct"], "\t",
                    ct["so_tran"], "\t",
                    ct["ban_thang"], "\t\t",
                    ct["kien_tao"], "\t\t",
                    ct["diem_thanh_tich"], "\t",
                    ct["danh_hieu"]
                )
        except:
            print("Khong doc duoc file!")

    elif chon == "2":
        ma = input("Nhap ma cau thu: ")

        trung = False
        for ct in ds_cau_thu:
            if ct["ma_ct"] == ma:
                trung = True
                break

        if trung:
            print("Ma cau thu da ton tai!")
        else:
            ten = input("Nhap ten cau thu: ")
            so_tran = int(input("Nhap so tran: "))
            ban_thang = int(input("Nhap ban thang: "))
            kien_tao = int(input("Nhap kien tao: "))

            if so_tran < 0 or ban_thang < 0 or kien_tao < 0:
                print("Du lieu khong hop le!")
            else:
                diem = ban_thang * 2 + kien_tao

                if diem > 40:
                    danh_hieu = "Vang"
                elif diem > 20:
                    danh_hieu = "Bac"
                else:
                    danh_hieu = "Dong"

                cau_thu = {
                    "ma_ct": ma,
                    "ten_ct": ten,
                    "so_tran": so_tran,
                    "ban_thang": ban_thang,
                    "kien_tao": kien_tao,
                    "diem_thanh_tich": diem,
                    "danh_hieu": danh_hieu
                }

                ds_cau_thu.append(cau_thu)
                print("Them thanh cong!")

    elif chon == "3":
        ma = input("Nhap ma cau thu can cap nhat: ")

        tim_thay = False

        for ct in ds_cau_thu:
            if ct["ma_ct"] == ma:
                tim_thay = True

                ct["ban_thang"] = int(input("Nhap ban thang moi: "))
                ct["kien_tao"] = int(input("Nhap kien tao moi: "))

                ct["diem_thanh_tich"] = ct["ban_thang"] * 2 + ct["kien_tao"]

                if ct["diem_thanh_tich"] > 40:
                    ct["danh_hieu"] = "Vang"
                elif ct["diem_thanh_tich"] > 20:
                    ct["danh_hieu"] = "Bac"
                else:
                    ct["danh_hieu"] = "Dong"

                print("Cap nhat thanh cong!")
                break

        if not tim_thay:
            print("Khong tim thay cau thu!")

    elif chon == "4":
        ma = input("Nhap ma cau thu can xoa: ")

        tim_thay = False

        for ct in ds_cau_thu:
            if ct["ma_ct"] == ma:
                tim_thay = True

                xac_nhan = input("Ban co chac muon xoa? (Y/N): ")

                if xac_nhan.upper() == "Y":
                    ds_cau_thu.remove(ct)
                    print("Da xoa!")
                break

        if not tim_thay:
            print("Khong tim thay cau thu!")

    elif chon == "5":
        tu_khoa = input("Nhap ma hoac ten can tim: ")

        print("\nKET QUA TIM KIEM")

        for ct in ds_cau_thu:
            if tu_khoa.lower() in ct["ten_ct"].lower() or tu_khoa.lower() == ct["ma_ct"].lower():
                print(ct)

    elif chon == "6":
        print("1. Sap xep theo diem thanh tich giam dan")
        print("2. Sap xep theo ban thang giam dan")

        lc = input("Chon: ")

        if lc == "1":
            ds_cau_thu.sort(key=lambda x: x["diem_thanh_tich"], reverse=True)
            print("Da sap xep!")
        elif lc == "2":
            ds_cau_thu.sort(key=lambda x: x["ban_thang"], reverse=True)
            print("Da sap xep!")

    elif chon == "7":
        vang = 0
        bac = 0
        dong = 0

        for ct in ds_cau_thu:
            if ct["danh_hieu"] == "Vang":
                vang += 1
            elif ct["danh_hieu"] == "Bac":
                bac += 1
            else:
                dong += 1

        print("Vang:", vang)
        print("Bac:", bac)
        print("Dong:", dong)

    elif chon == "8":
        vang = 0
        bac = 0
        dong = 0

        for ct in ds_cau_thu:
            if ct["danh_hieu"] == "Vang":
                vang += 1
            elif ct["danh_hieu"] == "Bac":
                bac += 1
            else:
                dong += 1

        print("\nSO LUONG CAU THU THEO DANH HIEU")
        print("Vang:", vang)
        print("Bac:", bac)
        print("Dong:", dong)

    elif chon == "9":
        if len(ds_cau_thu) > 0:
            max_diem = ds_cau_thu[0]["diem_thanh_tich"]
            min_diem = ds_cau_thu[0]["diem_thanh_tich"]

            for ct in ds_cau_thu:
                if ct["diem_thanh_tich"] > max_diem:
                    max_diem = ct["diem_thanh_tich"]

                if ct["diem_thanh_tich"] < min_diem:
                    min_diem = ct["diem_thanh_tich"]

            print("\nCAU THU CO THANH TICH CAO NHAT")
            for ct in ds_cau_thu:
                if ct["diem_thanh_tich"] == max_diem:
                    print(ct)

            print("\nCAU THU CO THANH TICH THAP NHAT")
            for ct in ds_cau_thu:
                if ct["diem_thanh_tich"] == min_diem:
                    print(ct)
        else:
            print("Danh sach rong!")

    elif chon == "0":
        f = open("data.json", "w", encoding="utf-8")
        json.dump(ds_cau_thu, f, ensure_ascii=False, indent=4)
        f.close()

        print("Da luu du lieu. Tam biet!")
        break

    else:
        print("Lua chon khong hop le!")