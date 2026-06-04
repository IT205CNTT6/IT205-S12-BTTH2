saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

    choice = int(input("Nhập lựa chọn: "))

    match choice:
        case 1:
            if len(saving_accounts) == 0:
                print("Danh sách sổ tiết kiệm hiện đang trống")
            else:
                print("\nDanh sách sổ tiết kiệm:")
                for index, account in enumerate(saving_accounts, start=1):
                    print(
                        f"{index}. Mã sổ: {account['account_id']} | "
                        f"Khách hàng: {account['customer_name']} | "
                        f"Số tiền gửi: {account['balance']} | "
                        f"Kỳ hạn: {account['term_months']} tháng | "
                        f"Lãi suất: {account['interest_rate']}%/năm | "
                        f"Trạng thái: {account['status']}")

        case 2:

            account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            duplicate = False
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    duplicate = True
                    break
            if duplicate:
                print("Mã sổ tiết kiệm đã tồn tại!")
                continue
            customer_name = input("Nhập tên khách hàng: ").strip()
            if customer_name == "":
                print("Tên khách hàng không được để trống")
                continue
            balance = input("Nhập số tiền gửi: ")
            term_months = input("Nhập kỳ hạn gửi theo tháng: ")

            if (not balance.isdigit()or not term_months.isdigit()or int(balance) <= 0 or int(term_months) <= 0):
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue

            interest_rate = input("Nhập lãi suất năm: ")
            try:
                interest_rate = float(interest_rate)
                if interest_rate <= 0:
                    print("Lãi suất không hợp lệ!")
                    continue

            except ValueError:
                print("Lãi suất không hợp lệ!")
                continue

            saving_accounts.append(
                {
                    "account_id": account_id,
                    "customer_name": customer_name,
                    "balance": int(balance),
                    "term_months": int(term_months),
                    "interest_rate": interest_rate,
                    "status": "active"
                }
            )
            print("Mở sổ tiết kiệm thành công!")


        case 3:

            account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
            found_account = None
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found_account = account
                    break
            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue
            if found_account["status"] == "closed":
                print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                continue
            customer_name = input("Nhập tên khách hàng mới: ").strip()

            if customer_name == "":
                print("Tên khách hàng không được để trống")
                continue

            balance = input("Nhập số tiền gửi mới: ")
            term_months = input("Nhập kỳ hạn mới theo tháng: ")

            if (not balance.isdigit()or not term_months.isdigit()or int(balance) <= 0 or int(term_months) <= 0):
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue

            interest_rate = input("Nhập lãi suất năm mới: ")

            try:
                interest_rate = float(interest_rate)
                if interest_rate <= 0:
                    print("Lãi suất không hợp lệ!")
                    continue
            except ValueError:
                print("Lãi suất không hợp lệ!")
                continue

            found_account["customer_name"] = customer_name
            found_account["balance"] = int(balance)
            found_account["term_months"] = int(term_months)
            found_account["interest_rate"] = interest_rate

            print("Cập nhật thành công!")


        case 4:

            account_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
            found_account = None
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found_account = account
                    break
            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue
            found_account["status"] = "closed"
            print("Tất toán sổ tiết kiệm thành công!")


        case 5:

            account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
            found_account = None
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found_account = account
                    break
            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue
            if found_account["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                continue
            interest = (found_account["balance"]* found_account["interest_rate"]/ 100* found_account["term_months"]/ 12)
            total = found_account["balance"] + interest

            print(f"Tiền lãi dự kiến: {interest:,.0f} VNĐ")
            print(f"Tổng tiền nhận khi đáo hạn: {total:,.0f} VNĐ")

        case 6:

            account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            found_account = None
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found_account = account
                    break
            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue
            if found_account["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                continue
            months_sent = input("Nhập số tháng thực gửi: ")
            if (not months_sent.isdigit()or int(months_sent) <= 0):
                print("Số tháng thực gửi không hợp lệ!")
                continue

            months_sent = int(months_sent)
            if months_sent < found_account["term_months"]:

                print("Khách hàng rút trước hạn")
                applied_rate = 0.5

            else:
                print("Khách hàng đủ điều kiện hưởng lãi đúng hạn")
                applied_rate = found_account["interest_rate"]

            interest = (found_account["balance"]* applied_rate/ 100* months_sent/ 12)

            total = found_account["balance"] + interest
            print(f"Lãi suất áp dụng: {applied_rate}%/năm")
            print(f"Tiền lãi thực nhận: {interest:,.0f} VNĐ")
            print(f"Tổng tiền thực nhận: {total:,.0f} VNĐ")

        case 7:

            print("Đã thoát chương trình!")
            break

        case _:

            print("Lựa chọn không hợp lệ, vui lòng nhập lại")