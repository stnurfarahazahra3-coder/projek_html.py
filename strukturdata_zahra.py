def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid   # posisi ditemukan
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1  # tidak ditemukan

# Nama yang akan dicari huruf 'a'
nama = "st.nurfarah azahra"

# Ubah menjadi list huruf dan urutkan
huruf_list = sorted(list(nama))

print("List huruf terurut:", huruf_list)

# Cari huruf 'a'
posisi = binary_search(huruf_list, 'a')

if posisi != -1:
    print(f"Huruf 'a' ditemukan pada indeks {posisi} dalam list terurut.")
else:
    print("Huruf 'a' tidak ditemukan.")
