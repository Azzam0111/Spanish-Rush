# Spanish Rush

Spanish Rush adalah game tebak kata interaktif berbasis teks dan suara untuk melatih kosakata serta pelafalan bahasa Spanyol. Pemain ditantang untuk menerjemahkan kata dari bahasa Indonesia ke bahasa Spanyol dengan cara mengucapkannya langsung lewat mikrofon sebelum waktu habis.

## Fitur Utama

* **Empat Pilihan Level:** Tersedia tingkat kesulitan Mudah, Sedang, Sulit, dan Impossible dengan tantangan kata yang semakin kompleks.
* **Kontrol Suara (Voice Recognition):** Jawaban tidak diketik, melainkan diucapkan langsung menggunakan mikrofon dan sistem akan menilai ketepatan pelafalannya.
* **Fitur Bantuan (Hint):** Pemain bisa menukarkan poin yang sudah terkumpul untuk membuka petunjuk berupa huruf pertama dan jumlah huruf dari jawaban.
* **Sistem Streak dan Bonus Nyawa:** Menjawab benar secara beruntun akan memicu sistem kombo yang memberikan tambahan nyawa ekstra.

## Cara Bermain

1. Jalankan game di terminal dan pilih tingkat kesulitan yang diinginkan (`mudah`, `sedang`, `sulit`, atau `impossible`).
2. Layar akan menampilkan satu kata acak dalam bahasa Indonesia.
3. Tekan `ENTER` jika sudah siap menjawab, atau ketik `hint` untuk melihat petunjuk jawaban.
4. Tunggu hitungan mundur (`3... 2... 1...`), lalu ucapkan terjemahan kata tersebut dalam bahasa Spanyol ke mikrofon dalam waktu 4 detik.
5. Sistem akan mencocokkan suara dengan jawaban yang benar dan menghitung perolehan skor atau pengurangan nyawa.

## Aturan Permainan

* **Nyawa dan Poin:** Setiap level memiliki jumlah nyawa awal dan bobot poin yang berbeda per kata.
  * **Mudah:** 3 Nyawa | +10 Poin
  * **Sedang:** 3 Nyawa | +20 Poin
  * **Sulit:** 2 Nyawa | +30 Poin
  * **Impossible:** 1 Nyawa | +50 Poin
* **Penggunaan Hint:** Menggunakan hint akan mengurangi skor sebesar 5 poin (minimal harus memiliki 5 poin untuk menggunakannya).
* **Kombo Streak:** Setiap 3 kali menjawab benar berturut-turut, pemain akan mendapatkan bonus +1 nyawa.
* **Penalti:** Jika jawaban salah atau suara tidak terdengar jelas, nyawa berkurang 1 dan hitungan streak kembali ke 0.
* **Akhir Permainan:** Game selesai jika seluruh kata pada level tersebut berhasil ditebak atau jika nyawa habis (Game Over).

