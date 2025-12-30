
class Mahasiswa:
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim

    def perkenalan(self):
        return f"Halo, saya {self.nama} dengan NIM {self.nim}"



class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn

    def ajar_mata_kuliah(self, mata_kuliah):
        return f"Dosen {self.nama} (NIDN: {self.nidn}) mengajar mata kuliah {mata_kuliah}"


mhs1 = Mahasiswa("Aisyah Medina", "202412037")
mhs2 = Mahasiswa("Alya Saputri", "202412051")

print(mhs1.perkenalan())
print(mhs2.perkenalan())


dosen1 = Dosen("Dr. Fajar Widodo", "11223344")
dosen2 = Dosen("Rahma Putri, M.Kom", "55667788")

print(dosen1.ajar_mata_kuliah("Pemrograman Python"))
print(dosen2.ajar_mata_kuliah("Sistem Basis Data"))
