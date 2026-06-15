# (1) Phân tích lỗi

# 1.
# Vì có tuyển thủ ShowMaker có Deaths = 0, mà công thức là:
# (Kills + Assists) / Deaths
# → chia cho 0 → Python báo lỗi ZeroDivisionError.

# 2.
# Là ValueError
# Vì "ba" không phải số nên không ép được sang int().

# 3.Đánh giá tên biến
# ds, x, n, k, d, a → khó hiểu, không rõ nghĩa.
# Nên đổi:
# ds → player_stats
# x → player
# n → name
# k → kills
# d → deaths
# a → assists

# 4. Lợi ích tách hàm calculate_kda()
# Code rõ ràng hơn
# Dễ sửa, dễ dùng lại
# Tránh lặp code (DRY)

# (2) Code đã sửa
def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths


player_stats = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def tinh_toan(data):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player in data:
        name = player[0]

        try:
            kills = int(player[1])
            deaths = int(player[2])
            assists = int(player[3])

            kda = calculate_kda(kills, deaths, assists)
            print(name, "có KDA:", kda)

        except ZeroDivisionError:
            print(name, ": KDA Hoàn hảo!")

        except ValueError:
            print(name, ": Lỗi dữ liệu!")
            continue
    print("----HOÀN TẤT----")

tinh_toan(player_stats)