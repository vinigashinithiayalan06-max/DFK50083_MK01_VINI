from datetime import datetime

def sahkan_input(nama, nokp):
    if nama.strip() == "":
        return False, "Nama tidak boleh kosong."

    if len(nokp) != 12 or not nokp.isdigit():
        return False, "Nombor kad pengenalan mestilah 12 digit angka."

    tarikh_str = nokp[:6]

    try:
        datetime.strptime(tarikh_str, "%y%m%d")
    except ValueError:
        return False, "6 digit pertama No. KP mestilah tarikh yang sah (YYMMDD)."

    return True, ""


def dapatkan_nama_berformat(nama, nokp):
    digit_akhir = int(nokp[-1])

    if digit_akhir % 2 == 1:
        gelaran = "Encik"
    else:
        gelaran = "Cik"

    return f"{gelaran} {nama}"


def kira_umur(nokp):
    tahun_lahir_2digit = int(nokp[:2])
    bulan_lahir = int(nokp[2:4])

    sekarang = datetime.now()
    tahun_semasa = sekarang.year
    bulan_semasa = sekarang.month

    dua_digit_tahun_semasa = tahun_semasa % 100

    if tahun_lahir_2digit <= dua_digit_tahun_semasa:
        tahun_lahir = 2000 + tahun_lahir_2digit
    else:
        tahun_lahir = 1900 + tahun_lahir_2digit

    jumlah_bulan_semasa = tahun_semasa * 12 + bulan_semasa
    jumlah_bulan_lahir = tahun_lahir * 12 + bulan_lahir

    beza_bulan = jumlah_bulan_semasa - jumlah_bulan_lahir

    tahun = beza_bulan // 12
    bulan = beza_bulan % 12

    return f"Anda berumur {tahun} tahun {bulan} bulan"