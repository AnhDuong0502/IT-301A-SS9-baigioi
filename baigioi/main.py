from quay_thu_ngan import make_store, join, serve, merge_v2, benchmark


SIZES = (500, 1000, 2000)


def show_menu():
    print()
    print("===== CO.OPMART - QUẦY THU NGÂN =====")
    print("1. Xem hai quầy")
    print("2. Khách vào quầy")
    print("3. Đóng quầy 2, chuyển khách sang quầy 1")
    print("4. Phục vụ khách")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    store = make_store()
    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()
        try:
            if choice == "1":
                print("Quầy 1:", store.lanes[0].to_text())
                print("Quầy 2:", store.lanes[1].to_text())
            elif choice == "2":
                lane_text = input("Chọn quầy (1 hoặc 2): ")
                number = join(store, lane_text)
                print(f"Khách số {number} vào quầy {lane_text.strip()}.")
            elif choice == "3":
                moved = merge_v2(store.lanes[0], store.lanes[1])
                print(f"Đã chuyển {moved} khách sang quầy 1.")
            elif choice == "4":
                lane_text = input("Chọn quầy (1 hoặc 2): ")
                number = serve(store, lane_text)
                print(f"Quầy {lane_text.strip()} phục vụ khách số {number}.")
            elif choice == "5":
                rows = benchmark(SIZES)
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for n, ms1, ms2 in rows:
                    print(f"{n} | {ms1:.3f} | {ms2:.3f}")
            elif choice == "6":
                print("Co.opmart cảm ơn quý khách!")
                break
            else:
                print("Lựa chọn không hợp lệ.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
