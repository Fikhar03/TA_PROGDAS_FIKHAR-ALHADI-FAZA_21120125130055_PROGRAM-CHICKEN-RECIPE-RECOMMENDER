from typing import List
from models.resep_ayam import ResepAyam


class ResepRepository:
    def __init__(self):
        self._daftar_resep: List[ResepAyam] = []

    def load_dari_excel(self, path_file: str):
        import pandas as pd

        try:
            df = pd.read_excel(path_file)
        except Exception as e:
            print(f"[ERROR] Tidak bisa membaca file Excel: {e}")
            return

        self._daftar_resep.clear()

        for _, row in df.iterrows():
            try:
                id_resep = int(row["ID"])
                nama = str(row["Nama"]).strip()
                rasa = str(row["Rasa"]).strip()
                cara_masak = str(row["Cara Masak"]).strip()

                bahan_list = [b.strip() for b in str(row["Bahan"]).split(",")]
                langkah_list = [l.strip() for l in str(row["Langkah"]).split(";")]

                resep = ResepAyam(
                    id_resep=id_resep,
                    nama=nama,
                    rasa=rasa,
                    cara_masak=cara_masak,
                    bahan=bahan_list,
                    langkah=langkah_list
                )

                self._daftar_resep.append(resep)

            except Exception as e:
                print(f"[WARNING] Gagal proses baris: {e}")
                continue

        print(f"[INFO] Berhasil load {len(self._daftar_resep)} resep dari Excel.")

    def get_semua_resep(self) -> List[ResepAyam]:
        return self._daftar_resep

    def cari_by_rasa_cara(self, rasa: str, cara_masak: str) -> List[ResepAyam]:
        hasil = []
        for resep in self._daftar_resep:
            if resep.cocok_dengan(rasa, cara_masak):
                hasil.append(resep)
        return hasil
