try:
    bagi = 5 / 0
except ZeroDivisionError as e:
    print("Terjadi kesalahan pembagian: ", e)

# Custom error handling
class CustomError(Exception):
    pass

def fungsi_yang_mungkin_gagal(param):
    if param < 0:
        raise CustomError("Parameter tidak boleh negatif")
    return param * 2

try:
    hasil = fungsi_yang_mungkin_gagal(-1)
except CustomError as e:
    print("Terjadi kesalahan khusus: ", e)

# Handling multiple exceptions
try:
    angka = int("abc")
    hasil = 10 / angka
except ValueError as e:
    print("Terjadi kesalahan konversi: ", e)
except ZeroDivisionError as e:
    print("Terjadi kesalahan pembagian: ", e)