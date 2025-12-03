from typing import List
from models.resep_ayam import ResepAyam
from models.rasa import MAP_RASA, Rasa
from repository.resep_repository import ResepRepository
from utils.stack import HistoryStack
from utils.queue import RekomendasiQueue


class ResepController:
    def __init__(self, path_excel: str = "resep_ayam_fix.xlsx"):
        self._repo = ResepRepository()
        self._repo.load_dari_excel(path_excel)
        self._history = HistoryStack()
        self._antrian = RekomendasiQueue()

    # akses ke data dasar
    def get_semua_resep(self) -> List[ResepAyam]:
        return self._repo.get_semua_resep()

    def get_teks_semua_resep_singkat(self) -> str:
        data = self.get_semua_resep()
        if not data:
            return "Belum ada resep yang dimuat."

        return "\n".join(resep.tampil_singkat() for resep in data)

    # gui pilih rasa, cara masak
    def get_daftar_rasa(self) -> List[str]:
        return list(MAP_RASA.keys())

    def get_cara_masak_untuk_rasa(self, nama_rasa: str) -> List[str]:
        rasa_obj: Rasa | None = MAP_RASA.get(nama_rasa)
        if rasa_obj is None:
            return []
        return rasa_obj.cara_masak_tersedia()

    # rekomendasi
    def tampilkan_semua_resep_ke_queue(self):
        self._antrian.reset()
        for resep in self._repo.get_semua_resep():
            self._antrian.enqueue(resep)

    def cari_rekomendasi(self, nama_rasa: str, cara_masak: str) -> List[ResepAyam]:
        # history
        self._history.push((nama_rasa, cara_masak))

        # cari resep di repo
        hasil = self._repo.cari_by_rasa_cara(nama_rasa, cara_masak)

        # isi ulang queue
        self._antrian.reset()
        for resep in hasil:
            self._antrian.enqueue(resep)

        return hasil

    def get_teks_rekomendasi_detail(self) -> str:
        if self._antrian.is_empty():
            return "Tidak ada rekomendasi untuk kombinasi rasa dan cara masak tersebut."

        lines: list[str] = []
        for resep in self._antrian.semua():
            lines.append(resep.tampil_detail())
            lines.append("\n" + "-" * 40 + "\n")

        return "\n".join(lines)

    # stack history
    def get_history_pencarian(self) -> List[tuple]:
        try:
            return list(self._history._data)
        except AttributeError:
            return []
