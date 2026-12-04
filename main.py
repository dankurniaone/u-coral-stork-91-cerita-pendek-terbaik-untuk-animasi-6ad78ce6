"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one short story (max 1000 characters) to /output/entry.txt.
Python 3.13 standard library only, deterministic, no network.
"""

import os

STORY = (
    "Hujan turun, gang Nara banjir sebatas lutut. Dengan jas hujan kuning, "
    "Nara, sebelas tahun, duduk di ambang jendela, melipat perahu kertas "
    "dari surat-surat yang tak pernah dikirim tetangganya. Surat yang "
    "ujungnya basah: maaf karena menampar adik di depan warung. Ia menulis "
    "nama di tiap perahu, lalu melepaskannya ke air keruh yang mengalir ke "
    "selokan, lampu jalan berkedip di atasnya.\n\n"
    "Perahu terakhir adalah suratnya sendiri, dan tangannya gemetar saat "
    "melipatnya. Untuk ibu. 'Maaf, Bu. Aku kira Ibu yang membuat Ayah "
    "pergi.'\n\n"
    "Perahu itu tak mau hanyut. Ia berputar, lalu berlayar melawan arus, "
    "kembali ke kakinya. Nara mendongak. Di ujung gang, berdiri ibunya, "
    "roknya basah sebatas lutut, tangan kanannya masih terulur dari air.\n\n"
    "Di perahu itu, tulisan tangan ibu: 'Maaf juga, Nak. Besok kita lipat "
    "bersama.'\n\n"
    "Nara tertawa, air matanya jatuh ke air banjir, lalu ia berlari "
    "menuruni tangga, masuk ke air, ke arah ibu yang mengulurkan dua lembar "
    "kertas kosong."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(STORY)


if __name__ == "__main__":
    main()
