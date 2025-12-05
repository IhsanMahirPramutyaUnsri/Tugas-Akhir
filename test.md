# SKRIP NARASI VIDEO — Chess Tournament App
## Penjelasan Kode & Modul Pembelajaran (8–10 menit)

---

## BAGIAN 0: INTRO (0:00–0:30)

**[Tampilkan: Layar desktop, folder proyek]**

Halo semuanya! Nama saya [nama], hari ini saya akan menunjukkan bagaimana konsep-konsep pemrograman dasar yang Anda pelajari di kelas diterapkan dalam sebuah aplikasi nyata.

**[Tunjukkan banner konsol saat `python main.py` dijalankan]**

Aplikasi ini adalah **Chess Tournament Management System** — sebuah program untuk mengelola turnamen catur. Di sini Anda akan melihat semua modul yang telah dipelajari: dari tipe data dasar, kontrol alur, perulangan, fungsi, class, inheritance, polymorphism, struktur data, hingga GUI.
    
Mari kita mulai dari yang paling fundamental: **tipe data dan variabel**.

---

## BAGIAN 1: MODUL 1 — VARIABEL, TIPE DATA, ARRAY (0:30–1:45)

**[Buka file: `models/player.py`]**

Perhatikan bagian atas class `Player`:

```python
class Player:
    def __init__(self, name, rating):
        self.__name = name           # STRING
        self.__rating = rating       # FLOAT/INT
        self.__points = 0.0          # FLOAT
        self.__wins = 0              # INT
        self.__draws = 0             # INT
        self.__losses = 0            # INT
        self.__match_history = []    # ARRAY (list)
```

**Narasi:**

Di sini kita lihat **Modul 1: Variabel dan Tipe Data**. Setiap pemain memiliki:
- `name` → tipe **string** untuk menyimpan nama pemain
- `rating` → tipe **float** untuk nilai rating ELO (bisa desimal)
- `points`, `wins`, `draws`, `losses` → tipe **integer** untuk menghitung statistik
- `match_history` → tipe **array/list** untuk menyimpan riwayat pertandingan

**[Tunjukkan bagian method getter:]**

```python
def get_name(self):
    return self.__name

def get_rating(self):
    return self.__rating
```

Dengan **private attributes** (menggunakan `__`), kita belajar bahwa variabel punya **scope** — tidak bisa diakses langsung dari luar; harus lewat method. Ini adalah penerapan konsep **encapsulation** yang akan kita jelaskan nanti.

**[Tunjukkan match_history:]**

```python
def add_match_to_history(self, opponent_name, result, color):
    self.__match_history.append({
        'opponent': opponent_name,
        'result': result,
        'color': color,
        'timestamp': datetime.now().isoformat()
    })
```

Di sini **array** (list) digunakan untuk menyimpan **multiple records** dalam satu variabel. Setiap elemen adalah dictionary yang berisi string dan data lainnya.

**[Buka file: `utils/calculator.py` — tunjukkan perbandingan tipe data]**

```python
def calculate_elo_change(rating_a, rating_b, result, k_factor=32):
    expected_a = 1 / (1 + 10 ** ((rating_b - rating_a) / 400))
    change = k_factor * (result - expected_a)
    return change
```

Di sini: `rating_a` dan `rating_b` adalah **float**, `k_factor` adalah **int**, dan hasil `change` adalah **float**. Python secara otomatis **mengkonversi tipe** ketika diperlukan.

---

## BAGIAN 2: MODUL 2 — PENGKONDISIAN (1:45–3:15)

**[Buka file: `utils/calculator.py` — fungsi `update_player_rating`]**

```python
def update_player_rating(player, opponent, result):
    if result == 'win':
        score = 1.0
    elif result == 'draw':
        score = 0.5
    elif result == 'loss':
        score = 0.0
    else:
        raise ValueError("Result harus 'win', 'draw', atau 'loss'")
    
    rating_change = calculate_elo_change(
        player.get_rating(),
        opponent.get_rating(),
        score
    )
    new_rating = player.get_rating() + rating_change
    player.set_rating(new_rating)
    
    return rating_change
```

**Narasi:**

Ini adalah **Modul 2: Pengkondisian** — `if`, `elif`, `else`. Ketika pemain menginputkan hasil pertandingan, sistem perlu memutuskan:
- Jika result **win** → score = 1.0
- Jika result **draw** → score = 0.5
- Jika result **loss** → score = 0.0
- Jika tidak ada dari tiga itu → **error**

Tanpa pengkondisian, program tidak bisa membuat keputusan logis.

**[Tunjukkan function `calculate_match_result` — switch-case pattern]**

```python
def calculate_match_result(result, player_white, player_black):
    if result == "white_win":
        player_white.add_win()
        player_black.add_loss()
        update_player_rating(player_white, player_black, 'win')
        update_player_rating(player_black, player_white, 'loss')
        player_white.add_match_to_history(player_black.get_name(), 'win', 'white')
        player_black.add_match_to_history(player_white.get_name(), 'loss', 'black')
        
    elif result == "black_win":
        player_black.add_win()
        player_white.add_loss()
        update_player_rating(player_black, player_white, 'win')
        update_player_rating(player_white, player_black, 'loss')
        player_black.add_match_to_history(player_white.get_name(), 'win', 'black')
        player_white.add_match_to_history(player_black.get_name(), 'loss', 'white')
        
    elif result == "draw":
        player_white.add_draw()
        player_black.add_draw()
        update_player_rating(player_white, player_black, 'draw')
        update_player_rating(player_black, player_white, 'draw')
        player_white.add_match_to_history(player_black.get_name(), 'draw', 'white')
        player_black.add_match_to_history(player_white.get_name(), 'draw', 'black')
    
    else:
        raise ValueError("Result tidak valid!")
```

**Narasi:**

Di sini struktur **if-elif-else** diperluas untuk menangani beberapa hasil (white win, black win, draw). Meskipun Python tidak punya `switch-case` asli (sampai versi 3.10), pola **if-elif-else** berlaku seperti switch. Setiap cabang melakukan serangkaian aksi:
1. Increment win/loss/draw counter
2. Update rating kedua pemain
3. Catat ke riwayat pertandingan

Tanpa pengkondisian, kita tidak bisa membedakan antara hasil berbeda.

---

## BAGIAN 3: MODUL 3 — PERULANGAN (3:15–4:45)

**[Buka file: `utils/calculator.py` — fungsi `sort_standings` dan `generate_pairing`]**

```python
def sort_standings(players):
    sorted_players = sorted(
        players,
        key=lambda p: (-p.get_points(), -p.get_rating())
    )
    return sorted_players
```

**Narasi:**

Untuk menampilkan **papan klasemen**, kita perlu mengurutkan pemain berdasarkan poin dan rating. Python punya fungsi built-in `sorted()`, tapi mari lihat perulangan eksplisit.

**[Tunjukkan fungsi `generate_pairing` — while loop]**

```python
def generate_pairing(players):
    sorted_players = sort_standings(players)
    pairings = []
    paired = set()
    
    i = 0
    while i < len(sorted_players):
        if sorted_players[i] in paired:
            i += 1
            continue
        
        j = i + 1
        while j < len(sorted_players):
            if sorted_players[j] not in paired:
                pairings.append((sorted_players[i], sorted_players[j]))
                paired.add(sorted_players[i])
                paired.add(sorted_players[j])
                break
            j += 1
        
        i += 1
    
    return pairings
```

**Narasi:**

Ini adalah **Modul 3: Perulangan** — khususnya `while` loop. Untuk membuat pasangan pemain:
1. **`while i < len(sorted_players)`** — terus loop selama masih ada pemain yang belum dipasangkan
2. Di dalam loop, **`while j = i + 1`** — cari pemain kedua yang belum dipasangkan
3. Gunakan `break` untuk keluar dari inner loop saat pasangan ditemukan
4. Increment `i` dan `j` untuk lanjut ke pemain berikutnya

`while` loop digunakan di sini karena kami tidak tahu persis berapa iterasi yang diperlukan — tergantung jumlah pemain dan status pairing.

**[Tunjukkan fungsi `get_top_players` — for loop]**

```python
def get_top_players(players, n=5):
    sorted_players = sort_standings(players)
    
    top_players = []
    count = 0
    
    for player in sorted_players:
        if count >= n:
            break
        top_players.append(player)
        count += 1
    
    return top_players
```

**Narasi:**

Di sini **`for` loop** digunakan untuk iterasi melalui list `sorted_players`. Loop ini dijalankan untuk setiap `player` dalam list, dan kami increment counter. Ketika `count >= n` (misalnya 5 pemain top), kami break keluar dari loop.

---

## BAGIAN 4: MODUL 4 — FUNCTION / METHOD (4:45–5:45)

**[Buka file: `utils/calculator.py` — tunjukkan beberapa function]**

```python
def calculate_elo_change(rating_a, rating_b, result, k_factor=32):
    expected_a = 1 / (1 + 10 ** ((rating_b - rating_a) / 400))
    change = k_factor * (result - expected_a)
    return change

def update_player_rating(player, opponent, result):
    # ... (seperti sebelumnya)
    return rating_change

def sort_standings(players):
    # ... (seperti sebelumnya)
    return sorted_players
```

**Narasi:**

**Modul 4: Function / Method** adalah cara kami mengorganisir kode yang dapat digunakan kembali. Setiap function memiliki:
- **Input parameters**: `rating_a`, `rating_b`, `result`, `k_factor`
- **Logic**: perhitungan formula ELO
- **Return value**: nilai perubahan rating

Keuntungan function:
1. **Reusability** — `calculate_elo_change` dipanggil dari `update_player_rating`
2. **Readability** — nama function menjelaskan apa yang dilakukan
3. **Maintainability** — jika formula ELO berubah, kami hanya edit satu tempat

**[Tunjukkan file `models/player.py` — method dalam class]**

```python
class Player:
    def get_name(self):
        return self.__name
    
    def set_rating(self, new_rating):
        self.__rating = new_rating
    
    def add_win(self):
        self.__wins += 1
        self.__points += 1.0
    
    def add_draw(self):
        self.__draws += 1
        self.__points += 0.5
```

**Narasi:**

Di class, function disebut **method**. Method ini adalah cara kami berinteraksi dengan object `Player`. Method seperti `get_name()` dan `set_rating()` adalah getter dan setter yang akan kita jelaskan lebih detail di bagian OOP.

---

## BAGIAN 5: MODUL 5 — CLASS, CONSTRUCTOR, INHERITANCE (5:45–7:00)

**[Buka file: `models/player.py`]**

```python
class Player:
    def __init__(self, name, rating):
        self.__name = name
        self.__rating = rating
        self.__points = 0.0
        self.__wins = 0
        self.__draws = 0
        self.__losses = 0
        self.__match_history = []
```

**Narasi:**

**Modul 5: Class dan Constructor**. Class adalah blueprint untuk membuat object. `Player` adalah class yang mewakili seorang pemain catur.

`__init__` adalah **constructor** — method khusus yang dijalankan saat object dibuat. Constructor menginisialisasi semua attribute dengan nilai awal:
- `name` dan `rating` diset dari parameter
- Statistik (`wins`, `draws`, `losses`, `points`) dimulai dari nol
- `match_history` adalah list kosong

Kapan constructor dipanggil? **Saat kita membuat object:**

```python
player1 = Player("Alice", 1500)
player2 = Player("Bob", 1600)
```

**[Buka file: `models/titled_player.py` — inheritance]**

```python
class TitledPlayer(Player):
    def __init__(self, name, rating, title):
        super().__init__(name, rating)
        self.__title = title
        self._validate_title(title)
    
    def get_title(self):
        return self.__title
    
    def get_rating_with_title(self):
        return f"{self.__title} {self.get_name()}"
```

**Narasi:**

**Inheritance** — `TitledPlayer` adalah **subclass** dari `Player`. Artinya `TitledPlayer` **mewarisi** semua attribute dan method dari `Player`.

Di constructor `TitledPlayer`:
1. **`super().__init__(name, rating)`** — memanggil constructor parent class (`Player`) untuk menginisialisasi name dan rating
2. Kemudian **`self.__title = title`** — menambah attribute baru yang spesifik untuk `TitledPlayer`

Dengan inheritance, kami tidak perlu menulis ulang kode untuk name, rating, wins, dst. Kami hanya menambah fungsionalitas baru (title handling).

**[Tunjukkan bagaimana `TitledPlayer` digunakan di UI]**

```python
gm_john = TitledPlayer("John", 2100, "GM")
regular_alice = Player("Alice", 1500)
```

Kedua object bisa menyimpan di list yang sama karena keduanya adalah `Player` (polymorphism — akan dijelaskan selanjutnya).

---

## BAGIAN 6: MODUL 6 — POLYMORPHISM, ABSTRACTION, ENCAPSULATION, GETTER/SETTER (7:00–8:15)

**[Buka file: `models/participant.py` — abstract class]**

```python
from abc import ABC, abstractmethod

class Participant(ABC):
    @abstractmethod
    def get_name(self):
        pass
    
    @abstractmethod
    def get_rating(self):
        pass
    
    @abstractmethod
    def get_points(self):
        pass
    
    @abstractmethod
    def get_total_matches(self):
        pass
```

**Narasi:**

**Modul 6 Bagian 1: Abstraction**. Class `Participant` adalah **abstract class** — blueprint yang mendefinisikan interface tanpa implementasi detail. Setiap method ditandai `@abstractmethod`, artinya subclass **harus** mengimplementasikan method ini.

Keuntungan abstraction:
- **Kontrak**: kita tahu setiap `Participant` punya method `get_name()`, `get_rating()`, dst.
- **Flexibility**: berbagai jenis participant bisa mengimplementasikan method ini dengan cara berbeda

**[Buka file: `models/player.py` — implementasi dari abstract class]**

```python
class Player(Participant):
    def __init__(self, name, rating):
        self.__name = name
        self.__rating = rating
        # ...
    
    def get_name(self):
        return self.__name
    
    def get_rating(self):
        return self.__rating
```

**Narasi:**

**Modul 6 Bagian 2: Polymorphism**. `Player` adalah **concrete class** yang mengimplementasikan abstract class `Participant`. Ketika method `get_name()` dipanggil pada object `Player`, akan menjalankan implementasi dari `Player`.

Jika nanti ada class `Bot` yang juga extend `Participant`, dan memanggil `get_name()`, akan menjalankan implementasi dari `Bot`. **Method yang sama, behavior berbeda** — itulah **polymorphism**.

**[Tunjukkan penggunaan polymorphism di `calculator.py`]**

```python
def sort_standings(players):
    # players bisa berisi Player, TitledPlayer, atau jenis Participant lain
    sorted_players = sorted(
        players,
        key=lambda p: (-p.get_points(), -p.get_rating())
    )
    return sorted_players
```

Function `sort_standings` tidak peduli tipe Participant apa yang diterima — selama punya method `get_points()` dan `get_rating()`, function ini akan bekerja.

**[Tunjukkan private attributes dan getter/setter]**

```python
class Player(Participant):
    def __init__(self, name, rating):
        self.__name = name           # PRIVATE (__)
        self.__rating = rating       # PRIVATE
    
    def get_name(self):             # GETTER
        return self.__name
    
    def set_rating(self, new_rating):  # SETTER
        self.__rating = new_rating
    
    def add_win(self):
        self.__wins += 1
        self.__points += 1.0
```

**Narasi:**

**Modul 6 Bagian 3: Encapsulation**. Attribute `__name` dan `__rating` adalah **private** (prefix `__`). Itu berarti:
- Tidak bisa diakses langsung dari luar class: ❌ `player.name`
- Harus melalui method: ✅ `player.get_name()`

**Getter** (`get_name`, `get_rating`) digunakan untuk **membaca** value.
**Setter** (`set_rating`) digunakan untuk **mengubah** value.

Keuntungan encapsulation:
- **Kontrol**: jika setter ingin validasi sebelum set value, bisa tambahkan di method
- **Abstraction**: client code tidak perlu tahu bagaimana data disimpan, cukup pakai getter/setter
- **Maintenance**: jika internal representation berubah, client code tidak perlu berubah

---

## BAGIAN 7: MODUL 7 — STACK & QUEUE (8:15–9:00)

**[Buka file: `utils/queue_stack.py`]**

```python
class Queue:
    def __init__(self):
        self.items = []
    
    def enqueue(self, item):
        self.items.append(item)
    
    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return None
    
    def is_empty(self):
        return len(self.items) == 0

class Stack:
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def is_empty(self):
        return len(self.items) == 0
```

**Narasi:**

**Modul 7: Stack & Queue** adalah struktur data fundamental.

**Queue** — **FIFO (First In, First Out)**:
- `enqueue()` — tambah item ke belakang
- `dequeue()` — ambil item dari depan
- Analogi: antrian di kasir — orang pertama yang datang adalah orang pertama yang dilayani

**Stack** — **LIFO (Last In, First Out)**:
- `push()` — tambah item ke atas
- `pop()` — ambil item dari atas
- Analogi: tumpukan piring — piring yang paling atas diambil duluan

**[Tunjukkan penggunaan di GUI]**

```python
class MainWindow:
    def __init__(self):
        # ...
        self.match_history = Stack()  # Menyimpan match history untuk UNDO
    
    def input_match(self, ...):
        # ... (process match)
        self.match_history.push(match_object)  # Push match ke history
    
    def undo_last_match(self):
        if not self.match_history.is_empty():
            last_match = self.match_history.pop()  # Pop match dari history
            # ... (undo logic)
```

**Narasi:**

Stack digunakan untuk fitur **undo**. Setiap match yang diinput dipush ke stack. Ketika pengguna klik "Undo", kami pop match terbaru dari stack dan batalkan. Ini adalah use case klasik untuk Stack.

---

## BAGIAN 8: MODUL 8 — GUI (9:00–9:45)

**[Jalankan aplikasi: `python main.py`]**

Halo! Aplikasi sudah berjalan. Perhatikan window yang terbuka — ini adalah **Graphical User Interface (GUI)** yang dibuat dengan **Tkinter**.

**[Buka file: `gui/main_window.py` — struktur UI]**

```python
class MainWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Chess Tournament Management System")
        self.root.geometry("800x600")
        
        self.players = []
        self.matches = Match()
        self.match_history = Stack()
        
        self._build_menu_bar()
        self._build_buttons_panel()
        self._build_standings_view()
        self._build_status_bar()
        
        self.load_data()
```

**Narasi:**

**Modul 8: GUI** — Tkinter adalah library Python untuk membuat interface grafis. Di constructor:
1. **`self.root = tk.Tk()`** — membuat main window
2. **`self.root.geometry("800x600")`** — set ukuran window
3. Method `_build_*` — membangun berbagai komponen UI (menu bar, buttons, standings table, status bar)

**[Tunjukkan pembangunan buttons panel]**

```python
def _build_buttons_panel(self):
    button_frame = tk.Frame(self.root)
    button_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)
    
    add_player_btn = tk.Button(
        button_frame,
        text="➕ Tambah Pemain",
        command=self.add_player_dialog
    )
    add_player_btn.pack(side=tk.LEFT, padx=5)
    
    input_match_btn = tk.Button(
        button_frame,
        text="⚔️ Input Hasil Pertandingan",
        command=self.input_match_dialog
    )
    input_match_btn.pack(side=tk.LEFT, padx=5)
    
    save_btn = tk.Button(
        button_frame,
        text="💾 Simpan Data",
        command=self.save_data
    )
    save_btn.pack(side=tk.LEFT, padx=5)
```

**Narasi:**

Setiap button adalah object `tk.Button` dengan:
- **`text`** — label yang ditampilkan
- **`command`** — function yang dipanggil saat button diklik

Ketika pengguna klik "➕ Tambah Pemain", method `add_player_dialog()` dipanggil.

**[Tunjukkan method `add_player_dialog`]**

```python
def add_player_dialog(self):
    AddPlayerDialog(self.root, self.add_player)

def add_player(self, name, rating, is_titled=False, title=None):
    if not validate_name(name) or not validate_rating(rating):
        messagebox.showerror("Error", "Input tidak valid!")
        return
    
    try:
        if is_titled:
            player = TitledPlayer(name, float(rating), title)
        else:
            player = Player(name, float(rating))
        
        self.players.append(player)
        self.update_standings_view()
        self.update_status()
        messagebox.showinfo("Success", f"Pemain {name} berhasil ditambahkan!")
    except Exception as e:
        messagebox.showerror("Error", str(e))
```

**Narasi:**

Dialog UI membuka jendela input untuk nama, rating, dan title. Ketika user submit:
1. **Validation** — validasi input (nama tidak kosong, rating angka)
2. **Object creation** — buat object `Player` atau `TitledPlayer` dengan data yang diinput
3. **Add to list** — append ke list `self.players`
4. **Update UI** — refresh standings table dan status bar
5. **Feedback** — tampilkan pesan sukses atau error

**[Demo langsung — tambah pemain]**

**[Buka dialog "Add Player", input "Alice" dan "1500", klik Save]**

Perhatikan: standings table terupdate otomatis dengan pemain baru. Ini karena setiap aksi memanggil `update_standings_view()`.

**[Tunjukkan standings treeview]**

```python
def _build_standings_view(self):
    columns = ("Pos", "Nama", "Rating", "Poin", "W", "D", "L")
    self.standings_tree = tk.Treeview(self.root, columns=columns, height=15)
    
    for col in columns:
        self.standings_tree.heading(col, text=col)
        self.standings_tree.column(col, width=100)
    
    self.standings_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

def update_standings_view(self):
    for item in self.standings_tree.get_children():
        self.standings_tree.delete(item)
    
    sorted_players = sort_standings(self.players)
    
    for pos, player in enumerate(sorted_players, start=1):
        self.standings_tree.insert("", "end", values=(
            pos,
            player.get_name(),
            f"{player.get_rating():.0f}",
            f"{player.get_points():.1f}",
            player.get_wins(),
            player.get_draws(),
            player.get_losses()
        ))
```

**Narasi:**

**Treeview** adalah widget Tkinter untuk menampilkan data tabular. Kolom-kolom didefinisikan (`Pos`, `Nama`, `Rating`, dst), dan setiap row berisi data pemain.

`update_standings_view()` dipanggil setiap kali ada perubahan (tambah pemain, input match) untuk refresh tabel.

**[Demo langsung — input hasil pertandingan]**

**[Klik button "⚔️ Input Hasil Pertandingan"]**

Dialog muncul. Pilih Alice (White) vs Bob (Black), hasil "White Menang", Round 1, Save.

Perhatikan:
1. Standings terupdate — Alice dapat 1 poin, rating berubah
2. Bob dapat 0 poin, rating juga berubah (kalah ke pemain yang lebih rendah rating)
3. Match ditambah ke history

**[Tunjukkan file yang disimpan — `data/players_matches.json`]**

```json
{
  "players": [
    {
      "name": "Alice",
      "rating": 1504.2,
      "wins": 1,
      "draws": 0,
      "losses": 0,
      "points": 1.0,
      "match_history": [...]
    },
    ...
  ],
  "matches": [...]
}
```

**Narasi:**

Ketika user klik "💾 Simpan Data", semua data pemain dan match disimpan ke file JSON. Ini melibatkan **serialization** (konversi object ke format file) yang dihandle di `utils/file_handler.py`.

---

## BAGIAN 9: RECAP & KESIMPULAN (9:45–10:00)

**[Tampilkan ringkasan di slide atau narasi:]**

Jadi, kita telah melihat bagaimana 8 modul pembelajaran diterapkan:

1. **Variabel & Tipe Data** — mendefinisikan attribute pemain (string name, float rating, int wins)
2. **Pengkondisian** — if/elif/else untuk menentukan hasil match dan update rating
3. **Perulangan** — while/for loop untuk pairing, sorting, iterasi players
4. **Function** — organize kode reusable (calculate_elo_change, sort_standings, dst)
5. **Class & Constructor** — blueprint untuk Player, model untuk data
6. **Inheritance** — TitledPlayer extends Player, inherit name/rating
7. **Polymorphism & Encapsulation** — abstract Participant, private attributes, getter/setter
8. **Stack & Queue** — Stack untuk undo history
9. **GUI (Tkinter)** — interface untuk input, display, dan interact dengan sistem

Semua konsep saling terintegrasi. Tidak ada satu pun yang berdiri sendiri — semuanya bekerja sama untuk membangun aplikasi yang fungsional dan maintainable.

**[Penutup]**

Terima kasih telah menonton! Semoga video ini membantu Anda memahami bagaimana teori yang dipelajari di kelas diterapkan dalam praktik. Kode lengkap tersedia di repository ini. Sampai jumpa di video berikutnya!

---

## CATATAN TIMING & DEMO

| Bagian | Waktu | Aktivitas |
|--------|-------|----------|
| Intro | 0:00–0:30 | Banner, project overview |
| Modul 1 | 0:30–1:45 | Show Player class, tipe data, array/list |
| Modul 2 | 1:45–3:15 | Show if/elif/else, calculate_match_result flow |
| Modul 3 | 3:15–4:45 | Show while loop (pairing), for loop (top players) |
| Modul 4 | 4:45–5:45 | Show functions, method dalam class |
| Modul 5 | 5:45–7:00 | Show class Player, constructor, inheritance TitledPlayer |
| Modul 6 | 7:00–8:15 | Show abstract Participant, polymorphism, encapsulation, getter/setter |
| Modul 7 | 8:15–9:00 | Show Stack & Queue, undo usage |
| Modul 8 | 9:00–9:45 | Demo GUI — add player, input match, save |
| Recap | 9:45–10:00 | Summary & conclusion |

**Demo Commands:**
```cmd
cd c:\Users\Best\Documents\tugas akhir\TA_PRAKTIKUMPROGDAS_CHESS_TOURNAMENT
python main.py
```

---

**END OF SCRIPT**
