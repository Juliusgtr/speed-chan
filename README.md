# Speed-chan♪

Speed test ringan tanpa iklan, cuma ±350 KB, Android 7 ke atas.
Dibuat oleh Young Jerry ❤️ Airis-chan.

## Fitur

- Ping, jitter, download, upload, ping saat beban + nilai bufferbloat A–D
- Nilai Gaming / Video call / Streaming
- Mode Hemat Kuota untuk data seluler
- 3 tema imut 🌸 Sakura 🌙 Bulan 🌊 Laut, Airis-chan beda pose & baju tiap tema
- Sapaan Airis di menu utama, dialog update kawaii (Airis ngambek kalau ditolak 💕)
- Bagikan hasil jadi gambar 1080×1080, grafik riwayat, bandingkan hasil vs tes lalu
- Nama ISP & kota server Cloudflare, tanpa akun, izin seperlunya saja

## Unduh

Ambil APK terbaru dari halaman **Releases**. Ketuk berkasnya, lalu bila
Play Protect bertanya pilih Detail selengkapnya > Tetap instal.
Play Protect jangan dimatikan ya.

Hasil bisa beda dari speed test lain karena servernya beda
(Speed-chan memakai server Cloudflare terdekat).

## Bangun dari source

Butuh JDK 17 + Android SDK build-tools 34 di `~/workspace/tools/`
(sesuaikan path di `android/build.sh` bila beda), lalu:

```bash
export KEYSTORE_PASSWORD='kata-sandi-keystore-kamu'
bash android/build.sh
bash tests/run_tests.sh
```

Lisensi MIT.
