"""
==========================================================
  PROXY DESIGN PATTERN — Caching Proxy
  Kelompok 6 | Software Design Pattern | Informatika A 23
==========================================================

Skenario:
  Kita punya layanan YouTube (ThirdPartyYouTubeService) yang lambat
  karena setiap request harus ke server. Dengan Caching Proxy, hasil
  request disimpan di cache — request berikutnya langsung dari cache
  tanpa hit ke server lagi.

Tiga komponen utama:
  1. Interface (YouTubeLib)          → kontrak yang harus dipatuhi semua class
  2. Real Service (ThirdPartyYouTubeService) → objek asli, akses berat/lambat
  3. Proxy (CachedYouTubeProxy)      → perantara yang menambahkan caching
  4. Client (YouTubeManager)         → pengguna, tidak tahu apakah pakai proxy atau asli
"""

import time
from abc import ABC, abstractmethod


# ==============================================================
# 1. INTERFACE — kontrak yang diimplementasikan Service & Proxy
# ==============================================================
class YouTubeLib(ABC):
    """
    Interface bersama antara Real Service dan Proxy.
    Client hanya berinteraksi lewat interface ini,
    sehingga tidak perlu tahu apakah dia pakai proxy atau objek asli.
    """

    @abstractmethod
    def list_videos(self) -> list:
        pass

    @abstractmethod
    def get_video_info(self, video_id: str) -> dict:
        pass

    @abstractmethod
    def download_video(self, video_id: str) -> str:
        pass


# ==============================================================
# 2. REAL SERVICE — objek asli yang "berat" (simulasi lambat)
# ==============================================================
class ThirdPartyYouTubeService(YouTubeLib):
    """
    Implementasi nyata yang mengirim request ke YouTube.
    Setiap pemanggilan membutuhkan waktu (simulasi dengan time.sleep).
    """

    def list_videos(self) -> list:
        print("  [SERVICE] Mengirim API request ke YouTube untuk daftar video...")
        time.sleep(1.5)  # simulasi network latency
        return [
            {"id": "v001", "title": "Belajar Python Dasar"},
            {"id": "v002", "title": "Design Pattern: Flyweight"},
            {"id": "v003", "title": "Design Pattern: Proxy"},
        ]

    def get_video_info(self, video_id: str) -> dict:
        print(f"  [SERVICE] Mengambil metadata video '{video_id}' dari YouTube...")
        time.sleep(1.0)  # simulasi network latency
        data = {
            "v001": {"title": "Belajar Python Dasar", "durasi": "10:30", "views": 12000},
            "v002": {"title": "Design Pattern: Flyweight", "durasi": "08:45", "views": 5400},
            "v003": {"title": "Design Pattern: Proxy", "durasi": "09:20", "views": 7800},
        }
        return data.get(video_id, {"error": "Video tidak ditemukan"})

    def download_video(self, video_id: str) -> str:
        print(f"  [SERVICE] Mendownload video '{video_id}' dari YouTube...")
        time.sleep(2.0)  # simulasi download besar
        return f"video_{video_id}.mp4"


# ==============================================================
# 3. PROXY — perantara dengan logika caching
# ==============================================================
class CachedYouTubeProxy(YouTubeLib):
    """
    Caching Proxy: menyimpan hasil request agar request berikutnya
    tidak perlu memanggil service asli lagi.

    Poin kunci dari slide:
    - Mengimplementasikan interface yang SAMA dengan Real Service
    - Client tidak tahu apakah dia pakai proxy atau objek asli
    - Menambahkan logika (caching) TANPA mengubah class asli
    """

    def __init__(self, service: YouTubeLib):
        self._service = service          # referensi ke objek asli
        self._list_cache = None          # cache untuk daftar video
        self._video_cache = {}           # cache untuk info per video
        self._downloaded = set()         # set video yang sudah didownload
        self.need_reset = False          # flag untuk invalidate cache

    def list_videos(self) -> list:
        if self._list_cache is None or self.need_reset:
            print("  [PROXY] Cache kosong/expired. Meneruskan ke service asli...")
            self._list_cache = self._service.list_videos()
            self.need_reset = False
        else:
            print("  [PROXY] Cache HIT! Mengembalikan dari cache (tidak hit service).")
        return self._list_cache

    def get_video_info(self, video_id: str) -> dict:
        if video_id not in self._video_cache or self.need_reset:
            print(f"  [PROXY] Cache miss untuk '{video_id}'. Meneruskan ke service asli...")
            self._video_cache[video_id] = self._service.get_video_info(video_id)
        else:
            print(f"  [PROXY] Cache HIT untuk '{video_id}'! Mengembalikan dari cache.")
        return self._video_cache[video_id]

    def download_video(self, video_id: str) -> str:
        if video_id not in self._downloaded or self.need_reset:
            print(f"  [PROXY] '{video_id}' belum didownload. Meneruskan ke service asli...")
            filename = self._service.download_video(video_id)
            self._downloaded.add(video_id)
            return filename
        else:
            print(f"  [PROXY] '{video_id}' sudah didownload sebelumnya. Skip download ulang.")
            return f"video_{video_id}.mp4"


# ==============================================================
# 4. CLIENT — hanya tahu interface, tidak peduli proxy atau asli
# ==============================================================
class YouTubeManager:
    """
    Client yang menggunakan service lewat interface YouTubeLib.
    Bisa menerima Real Service ATAU Proxy — tidak ada bedanya bagi client.
    Ini adalah inti dari Proxy Pattern: transparansi total ke client.
    """

    def __init__(self, service: YouTubeLib):
        self._service = service  # bisa proxy atau real service

    def render_video_page(self, video_id: str):
        info = self._service.get_video_info(video_id)
        print(f"  >>> Menampilkan halaman video: {info}")

    def render_list_panel(self):
        videos = self._service.list_videos()
        print(f"  >>> Menampilkan daftar {len(videos)} video:")
        for v in videos:
            print(f"       - [{v['id']}] {v['title']}")

    def handle_user_input(self, video_id: str):
        self.render_list_panel()
        self.render_video_page(video_id)


# ==============================================================
# 5. MAIN — konfigurasi dan demonstrasi
# ==============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("       DEMO PROXY PATTERN — Caching Proxy")
    print("=" * 60)

    # Setup: real service dibungkus proxy, proxy dikirim ke client
    real_service = ThirdPartyYouTubeService()
    proxy = CachedYouTubeProxy(real_service)
    manager = YouTubeManager(proxy)  # client menerima proxy, bukan service asli

    # --- Request Pertama ---
    print("\n[REQUEST 1] Ambil daftar video (pertama kali):")
    start = time.time()
    manager.render_list_panel()
    print(f"  Waktu: {time.time() - start:.2f} detik\n")

    # --- Request Kedua (dari cache) ---
    print("[REQUEST 2] Ambil daftar video lagi (dari cache):")
    start = time.time()
    manager.render_list_panel()
    print(f"  Waktu: {time.time() - start:.4f} detik (jauh lebih cepat!)\n")

    # --- Info Video Pertama ---
    print("[REQUEST 3] Ambil info video 'v002' (pertama kali):")
    start = time.time()
    manager.render_video_page("v002")
    print(f"  Waktu: {time.time() - start:.2f} detik\n")

    # --- Info Video dari Cache ---
    print("[REQUEST 4] Ambil info video 'v002' lagi (dari cache):")
    start = time.time()
    manager.render_video_page("v002")
    print(f"  Waktu: {time.time() - start:.4f} detik (jauh lebih cepat!)\n")

    # --- Download Video ---
    print("[REQUEST 5] Download video 'v003' (pertama kali):")
    result = proxy.download_video("v003")
    print(f"  Tersimpan sebagai: {result}\n")

    print("[REQUEST 6] Download video 'v003' lagi (sudah ada):")
    result = proxy.download_video("v003")
    print(f"  Tersimpan sebagai: {result}\n")

    # --- Reset Cache ---
    print("[REQUEST 7] Reset cache, lalu ambil daftar video lagi:")
    proxy.need_reset = True
    start = time.time()
    manager.render_list_panel()
    print(f"  Waktu: {time.time() - start:.2f} detik (hit service lagi setelah reset)\n")

    print("=" * 60)
    print("  Selesai. Proxy berhasil menghemat multiple request ke service!")
    print("=" * 60)