from abc import ABC, abstractmethod

class Rasa(ABC):
    def __init__(self, nama_rasa: str):
        self._nama_rasa = nama_rasa 

    def get_nama(self) -> str:
        return self._nama_rasa

    @abstractmethod
    def cara_masak_tersedia(self) -> list[str]:
        pass


# rasa pedas
class RasaPedas(Rasa):
    def __init__(self):
        super().__init__("Pedas")

    def cara_masak_tersedia(self) -> list[str]:
        return ["Goreng", "Tumis", "Rebus"]

# rasa gurih
class RasaGurih(Rasa):
    def __init__(self):
        super().__init__("Gurih")

    def cara_masak_tersedia(self) -> list[str]:
        return ["Tumis", "Goreng", "Panggang",]

# rasa smokey
class RasaSmokey(Rasa):
    def __init__(self):
        super().__init__("Smokey")

    def cara_masak_tersedia(self) -> list[str]:
        return ["Bakar", "Panggang", "Goreng"]

# rasa creamy
class RasaCreamy(Rasa):
    def __init__(self):
        super().__init__("Creamy")

    def cara_masak_tersedia(self) -> list[str]:
        return ["Kuah", "Panggang", "Tumis"]

# rasa asin
class RasaAsin(Rasa):
    def __init__(self):
        super().__init__("Asin")

    def cara_masak_tersedia(self) -> list[str]:
        return ["Rebus", "Tumis", "Goreng"]

# rasa manis
class RasaManis(Rasa):
    def __init__(self):
        super().__init__("Manis")

    def cara_masak_tersedia(self) -> list[str]:
        return ["Panggang", "Goreng", "Rebus"]

# map nama rasa ke objek Rasa
MAP_RASA: dict[str, Rasa] = {
    "Pedas": RasaPedas(),
    "Gurih": RasaGurih(),
    "Smokey": RasaSmokey(),
    "Creamy": RasaCreamy(),
    "Asin": RasaAsin(),
    "Manis": RasaManis(),
}
