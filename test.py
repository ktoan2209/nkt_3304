from main import tinh_tong
// Test nhanh cho hàm tinh_tong//

def chay_test_nhanh() -> None:
    print("Test 1:", tinh_tong(2, 3))
    print("Test 2:", tinh_tong(10.5, 4.5))

    try:
        tinh_tong("a", 1)
    except TypeError as error:
        print("Test 3: Bat loi dung nhu du kien ->", error)


if __name__ == "__main__":
    chay_test_nhanh()
