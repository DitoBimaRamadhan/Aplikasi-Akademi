import os
import sys

# Make sure the local src directory is first on sys.path so we import our models
local_src = os.path.dirname(__file__)
if local_src not in sys.path:
    sys.path.insert(0, local_src)

from models.student import Student
from models.lecturer import Lecturer
from models.course import Course

def main():
    # Buat data contoh
    mahasiswa1 = Student(1, "Dito", "dito@student.com", "24360008", "Informatika")
    dosen1 = Lecturer(101, "Akhmad", "akhmad@lecturer.com", "D001", "Informatika")
    matkul1 = Course("AI101", "Pemrograman Agentik AI", 3)
    
    # Tampilkan informasi
    print("\nInformasi Mahasiswa:")
    print(mahasiswa1.display_info())
    print("\nInformasi Dosen:")
    print(dosen1.display_info())
    print("\nInformasi Mata Kuliah:")
    print(matkul1.display_info())

if __name__ == "__main__":
    main()
