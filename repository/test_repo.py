import os
from repository.resep_repository import ResepRepository

print("Working dir:", os.getcwd())
print("Isi folder saat ini:", os.listdir())

repo = ResepRepository()
repo.load_dari_excel("resep_ayam_fix.xlsx")

print("Total resep:", len(repo.get_semua_resep()))
for resep in repo.get_semua_resep():
    print(resep.tampil_singkat())
