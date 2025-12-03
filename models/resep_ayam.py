class ResepAyam:
    def __init__(self, id_resep, nama, rasa, cara_masak, bahan, langkah):
        self._id_resep = id_resep
        self._nama = nama
        self._rasa = rasa
        self._cara_masak = cara_masak
        self._bahan = bahan      
        self._langkah = langkah  
    
    def cocok_dengan(self, rasa: str, cara_masak: str) -> bool:

        return (
            self._rasa.strip().lower() == rasa.strip().lower()
            and self._cara_masak.strip().lower() == cara_masak.strip().lower()
        )

    # helper singkat
    def tampil_singkat(self):
        return f"[{self._id_resep}] {self._nama} ({self._rasa} - {self._cara_masak})"

    # helper detail
    def tampil_detail(self):
        teks_bahan = "\n".join(f"- {b}" for b in self._bahan)
        teks_langkah = "\n".join(f"{i+1}. {l}" for i, l in enumerate(self._langkah))

        return (
            f"Nama : {self._nama}\n"
            f"Rasa : {self._rasa}\n"
            f"Cara : {self._cara_masak}\n\n"
            f"Bahan:\n{teks_bahan}\n\n"
            f"Langkah:\n{teks_langkah}"
        )
