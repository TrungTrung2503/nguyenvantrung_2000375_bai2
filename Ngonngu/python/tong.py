try:
    N = int(input("Nhap vao so nguyen duong N: "))
    if N <= 0:
        print("Vui long nhap mot so nguyen duong lon hon 0!")
    else:
        tong_chan = sum(i for i in range(1, N + 1) if i % 2 == 0)
        print(f"Tong cac so chan tu 1 den {N} la: {tong_chan}")
except ValueError:
    print("Du lieu nhap vao phai la so nguyen!")
