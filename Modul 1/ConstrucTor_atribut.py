class Kendaraan:
   # Class attribute
    bahan_bakar = "Bensin"

   #Constructor
    def __init__(self, merk, warna, tahun):
        self.merk = merk
        self.warna = warna
        self.tahun = tahun

    def info_kendaraan(self):
        return f"{self.merk} warna {self.warna} tahun {self.tahun}"
    

# Instance object
kendaraan1 = Kendaraan("Honda Beat", "Merah", 2020)
kendaraan2 = Kendaraan("Yamaha NMAX", "Hitam", 2023)

# Intasce atribut
print(kendaraan1.info_kendaraan())
print(kendaraan2.info_kendaraan())


print("Bahan Bakar:", Kendaraan.bahan_bakar)


print("Bahan Bakar (via objek 1):", kendaraan1.bahan_bakar)
print("Bahan Bakar (via objek 2):", kendaraan2.bahan_bakar)

