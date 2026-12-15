# =========================================================
# Copyright (c) 2026 Sasty Hijiriahni. All Rights Reserved.
# Developed independently for commercial digital product.
# Product: CircuitLab Mini Pro (Web Simulation & Calculator)
# =========================================================

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# Konfigurasi Halaman Web
st.set_page_config(
    page_title="CircuitLab Mini Pro",
    page_icon="⚡",
    layout="wide"
)


# =========================================================
# SISTEM AKUN PENGGUNA CIRCUITLAB MINI PRO
# =========================================================

import sqlite3
import hashlib
import secrets
import os

# Database akun
DATABASE_AKUN = "circuitlab_accounts.db"

def koneksi_akun():
    return sqlite3.connect(DATABASE_AKUN)

def buat_database_akun():
    conn = koneksi_akun()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS akun (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            username TEXT NOT NULL UNIQUE,
            salt TEXT NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def buat_hash_password(password, salt):
    hasil = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        200000
    )
    return hasil.hex()

def daftar_akun(nama, username, password):
    salt = secrets.token_hex(16)
    password_hash = buat_hash_password(password, salt)

    try:
        conn = koneksi_akun()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO akun
            (nama, username, salt, password_hash)
            VALUES (?, ?, ?, ?)
        """, (nama, username, salt, password_hash))

        conn.commit()
        conn.close()
        return True

    except sqlite3.IntegrityError:
        return False

def periksa_login(username, password):
    conn = koneksi_akun()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT nama, username, salt, password_hash
        FROM akun
        WHERE username = ?
    """, (username,))

    data = cursor.fetchone()
    conn.close()

    if data is None:
        return None

    nama, username_db, salt, hash_db = data
    hash_masuk = buat_hash_password(password, salt)

    if secrets.compare_digest(hash_masuk, hash_db):
        return {
            "nama": nama,
            "username": username_db
        }

    return None

# Membuat database jika belum tersedia
buat_database_akun()

# Status login
if "clmp_user" not in st.session_state:
    st.session_state["clmp_user"] = None

# Tampilan saat belum login
if st.session_state["clmp_user"] is None:

    st.markdown("---")
    st.title("🔐 CircuitLab Mini Pro")
    st.subheader("Selamat Datang!")
    st.write(
        "Silakan masuk ke akun atau buat akun baru "
        "untuk menggunakan aplikasi."
    )

    tab_login, tab_daftar = st.tabs([

        
# ==========================================================
# DESAIN MODERN HALAMAN LOGIN CIRCUITLAB MINI PRO
# ==========================================================

st.markdown(""")

<style>

/* Latar belakang area utama */
.stApp {
    background: linear-gradient(135deg, #F2F7FF 0%, #E8F1FF 100%);
}

/* Judul halaman login */
.login-header {
    background: linear-gradient(120deg, #102A43, #2457A7, #087EAB);
    padding: 30px;
    border-radius: 18px;
    margin: 10px 0 25px 0;
    color: white;
    box-shadow: 0 8px 25px rgba(16, 42, 67, 0.18);
    text-align: center;
}

.login-header h1 {
    color: white;
    font-size: 30px;
    margin-bottom: 8px;
}

.login-header p {
    color: #E5EEFF;
    font-size: 15px;
}

/* Kotak formulir */
div[data-testid="stForm"] {
    background: white;
    padding: 25px;
    border: 1px solid #D9E5F5;
    border-radius: 16px;
    box-shadow: 0 5px 18px rgba(20, 60, 110, 0.08);
}

/* Kotak input */
div[data-testid="stTextInput"] input {
    border-radius: 9px;
    border: 1px solid #B8CCE5;
    background-color: #F8FAFD;
    color: #17345F;
}

/* Tombol */
.stButton > button,
div[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(120deg, #2457A7, #087EAB);
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: bold;
    padding: 10px 18px;
    transition: 0.2s;
}

.stButton > button:hover,
div[data-testid="stFormSubmitButton"] button:hover {
    background: #17345F;
    color: white;
    border: none;
}

/* Tab login dan daftar */
button[data-baseweb="tab"] {
    color: #17345F;
    font-weight: bold;
}

/* Teks */
.stApp, .stApp p, .stApp label {
    color: #17345F;
}

</style>

<div class="login-header">
    <h1>⚡ CircuitLab Mini Pro</h1>
    <p>Interactive Physics & Electrical Circuit Learning Platform</p>
    <p>Belajar • Simulasi • Eksperimen • Pahami Fisika</p>
</div>
""", unsafe_allow_html=True)

        "🔑 Login",
        "📝 Daftar Akun"
    ])

    with tab_login:

        st.markdown("### Masuk ke Akun")

        with st.form("clmp_form_login"):

            username_login = st.text_input(
                "Username",
                key="clmp_username_login"
            )

            password_login = st.text_input(
                "Password",
                type="password",
                key="clmp_password_login"
            )

            tombol_login = st.form_submit_button(
                "Masuk",
                use_container_width=True
            )

        if tombol_login:

            pengguna = periksa_login(
                username_login.strip(),
                password_login
            )

            if pengguna:
                st.session_state["clmp_user"] = pengguna
                st.rerun()
            else:
                st.error(
                    "Username atau password tidak sesuai."
                )

    with tab_daftar:

        st.markdown("### Buat Akun Baru")

        with st.form("clmp_form_daftar"):

            nama_baru = st.text_input(
                "Nama lengkap",
                key="clmp_nama_baru"
            )

            username_baru = st.text_input(
                "Buat username",
                key="clmp_username_baru"
            )

            password_baru = st.text_input(
                "Buat password",
                type="password",
                key="clmp_password_baru"
            )

            konfirmasi_password = st.text_input(
                "Ulangi password",
                type="password",
                key="clmp_konfirmasi_password"
            )

            tombol_daftar = st.form_submit_button(
                "Daftar Sekarang",
                use_container_width=True
            )

        if tombol_daftar:

            if not nama_baru.strip() or not username_baru.strip():
                st.warning(
                    "Nama dan username harus diisi."
                )

            elif len(username_baru.strip()) < 4:
                st.warning(
                    "Username minimal 4 karakter."
                )

            elif len(password_baru) < 8:
                st.warning(
                    "Password minimal 8 karakter."
                )

            elif password_baru != konfirmasi_password:
                st.error(
                    "Konfirmasi password tidak sama."
                )

            else:

                berhasil = daftar_akun(
                    nama_baru.strip(),
                    username_baru.strip(),
                    password_baru
                )

                if berhasil:
                    st.success(
                        "Akun berhasil dibuat. "
                        "Silakan masuk melalui menu Login."
                    )
                else:
                    st.error(
                        "Username sudah digunakan. "
                        "Silakan gunakan username lain."
                    )

    st.caption(
        "Jaga kerahasiaan password akun kamu."
    )

    # Menghentikan aplikasi sampai pengguna login
    st.stop()

# Tampilan pengguna yang sudah login
else:

    st.sidebar.markdown("---")
    st.sidebar.success(
        "👤 Pengguna: "
        + st.session_state["clmp_user"]["nama"]
    )

    if st.sidebar.button(
        "🚪 Logout",
        key="clmp_tombol_logout"
    ):
        st.session_state["clmp_user"] = None
        st.rerun()

    st.sidebar.caption(
        "Akun CircuitLab Mini Pro"
    )

# =========================================================
# PILIHAN BAHASA (LANGUAGE SELECTION)
# =========================================================
lang = st.sidebar.selectbox("🌐 Choose Language / Pilih Bahasa:", ["Bahasa Indonesia", "English"])

# Kamus Teks 2 Bahasa
text = {
    "Bahasa Indonesia": {
        "title": "⚡ CircuitLab Mini Pro",
        "subtitle": "Alat Bantu Hitung & Analisis Rangkaian Listrik Interaktif",
        "menu_label": "Pilih Menu Kalkulator:",
        "menu_options": [
            "1. Hukum Ohm (V-I-R)",
            "2. Rangkaian Seri & Paralel Resistor",
            "3. Daya & Energi Listrik",
            "4. Simulasi Gelombang AC Sederhana"
        ],
        "ohm_header": "🔌 Kalkulator Hukum Ohm",
        "ohm_desc": "Menghitung hubungan antara Tegangan (V), Arus (I), dan Hambatan (R). Rumus: $V = I \\times R$",
        "ohm_cari": "Apa yang ingin dicari?",
        "ohm_opt": ["Tegangan (V)", "Kuat Arus (I)", "Hambatan (R)"],
        "res_header": "🔗 Kalkulator & Diagram Resistor Seri & Paralel",
        "res_type": "Pilih Jenis Rangkaian:",
        "res_types": ["Seri", "Paralel"],
        "res_input_label": "Nilai Resistor (Ohm):",
        "res_input_tip": "Masukkan nilai resistor (pisahkan dengan koma, contoh: 10, 20, 30)",
        "power_header": "💡 Kalkulator Daya Listrik",
        "power_desc": "Menghitung besar daya listrik ($P$) menggunakan rumus $P = V \\times I$ atau $P = I^2 \\times R$.",
        "power_method": "Metode Hitung Daya:",
        "power_opts": ["Berdasarkan V dan I", "Berdasarkan I dan R"],
        "ac_header": "📈 Visualisasi Gelombang Arus Bolak-Balik (AC)",
        "ac_desc": "Menampilkan grafik tegangan sinusoidal terhadap waktu $v(t) = V_{max} \\sin(2\\pi f t)$.",
        "ac_vmax": "Tegangan Maksimum ($V_{max}$ - Volt):",
        "ac_freq": "Frekuensi ($f$ - Hz):"
    },
    "English": {
        "title": "⚡ CircuitLab Mini Pro",
        "subtitle": "Interactive Electrical Circuit & Physics Simulator",
        "menu_label": "Select Calculator Menu:",
        "menu_options": [
            "1. Ohm's Law (V-I-R)",
            "2. Series & Parallel Resistors",
            "3. Electrical Power & Energy",
            "4. AC Waveform Simulation"
        ],
        "ohm_header": "🔌 Ohm's Law Calculator",
        "ohm_desc": "Calculate Voltage (V), Current (I), and Resistance (R). Formula: $V = I \\times R$",
        "ohm_cari": "What do you want to calculate?",
        "ohm_opt": ["Voltage (V)", "Current (I)", "Resistance (R)"],
        "res_header": "🔗 Series & Parallel Resistor Calculator & Diagram",
        "res_type": "Select Circuit Type:",
        "res_types": ["Series", "Parallel"],
        "res_input_label": "Resistor Values (Ohm):",
        "res_input_tip": "Enter resistor values separated by commas (e.g., 10, 20, 30)",
        "power_header": "💡 Electrical Power Calculator",
        "power_desc": "Calculate electrical power ($P$) using formula $P = V \\times I$ or $P = I^2 \\times R$.",
        "power_method": "Power Calculation Method:",
        "power_opts": ["Based on V and I", "Based on I and R"],
        "ac_header": "📈 AC Waveform Visualization",
        "ac_desc": "Display sinusoidal voltage graph over time $v(t) = V_{max} \\sin(2\\pi f t)$.",
        "ac_vmax": "Maximum Voltage ($V_{max}$ - Volts):",
        "ac_freq": "Frequency ($f$ - Hz):"
    }
}

t = text[lang]


# =========================================================
# HEADER UTAMA - CIRCUITLAB MINI PRO
# =========================================================
st.markdown("""
<style>
.main-header {
    background: linear-gradient(120deg, #102A43, #2457A7);
    padding: 28px 30px;
    border-radius: 16px;
    margin-bottom: 25px;
    color: white;
    box-shadow: 0 5px 18px rgba(16, 42, 67, 0.15);
}
.main-header h1 {
    color: white;
    font-size: 32px;
    margin: 0;
}
.main-header p {
    color: #E5EEFF;
    font-size: 16px;
    margin: 10px 0 0 0;
}
</style>

<div class="main-header">
    <h1>⚡ CircuitLab Mini Pro</h1>
    <p>Interactive Electrical Circuit & Physics Learning Platform</p>
</div>
""", unsafe_allow_html=True)



# =========================================================
# SIDEBAR - NAVIGASI CIRCUITLAB MINI PRO
# =========================================================
st.markdown("""
<style>
/* Latar sidebar */
[data-testid="stSidebar"] {
    background-color: #EAF2FC;
}

/* Warna tulisan sidebar */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #17345F !important;
}

/* Judul sidebar */
[data-testid="stSidebar"] h2 {
    font-weight: 800;
}

/* Kotak pilihan menu */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #FFFFFF;
    border: 1px solid #B7CCE8;
    border-radius: 8px;
}

/* Tulisan pilihan menu */
[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #17345F !important;
}

/* Warna menu saat diarahkan */
[data-testid="stSidebar"] [data-baseweb="select"] > div:hover {
    border-color: #2457A7;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.markdown("## ⚡ CircuitLab")
st.sidebar.caption("Physics Learning & Simulation")
st.sidebar.markdown("---")

menu = st.sidebar.selectbox(
    t["menu_label"],
    t["menu_options"]
)

st.sidebar.markdown("---")
st.sidebar.caption("© 2026 CircuitLab Mini Pro")

# =========================================================
# MENU 1: HUKUM OHM
# =========================================================
if menu == t["menu_options"][0]:
    st.header(t["ohm_header"])
    st.write(t["ohm_desc"])
    
    col1, col2 = st.columns(2)
    with col1:
        pilihan_cari = st.radio(t["ohm_cari"], t["ohm_opt"])
    with col2:
        if pilihan_cari == t["ohm_opt"][0]:
            arus = st.number_input("Kuat Arus / Current (A):", min_value=0.0, value=2.0, step=0.1)
            hambatan = st.number_input("Hambatan / Resistance (Ω):", min_value=0.0, value=10.0, step=0.5)
            if st.button("Hitung / Calculate"):
                tegangan = arus * hambatan
                st.success(f"Tegangan / Voltage ($V$) = **{tegangan:.2f} V**")
                
        elif pilihan_cari == t["ohm_opt"][1]:
            tegangan = st.number_input("Tegangan / Voltage (V):", min_value=0.0, value=12.0, step=0.5)
            hambatan = st.number_input("Hambatan / Resistance (Ω):", min_value=0.0, value=4.0, step=0.5)
            if hambatan > 0:
                if st.button("Hitung / Calculate"):
                    arus = tegangan / hambatan
                    st.success(f"Kuat Arus / Current ($I$) = **{arus:.2f} A**")
            else:
                st.error("Resistance cannot be 0! / Hambatan tidak boleh 0!")
                
        elif pilihan_cari == t["ohm_opt"][2]:
            tegangan = st.number_input("Tegangan / Voltage (V):", min_value=0.0, value=24.0, step=0.5)
            arus = st.number_input("Kuat Arus / Current (A):", min_value=0.0, value=3.0, step=0.1)
            if arus > 0:
                if st.button("Hitung / Calculate"):
                    hambatan = tegangan / arus
                    st.success(f"Hambatan / Resistance ($R$) = **{hambatan:.2f} Ω**")
            else:
                st.error("Current cannot be 0! / Arus tidak boleh 0!")

# =========================================================
# MENU 2: RANGKAIAN SERI & PARALEL + DIAGRAM VISUAL
# =========================================================
elif menu == t["menu_options"][1]:
    st.header(t["res_header"])
    
    col_input, col_view = st.columns([1, 1])
    
    with col_input:
        tipe_rangkaian = st.selectbox(t["res_type"], t["res_types"])
        st.write(t["res_input_tip"])
        input_nilai = st.text_input(t["res_input_label"], "10, 20, 30")
        
    try:
        resistor_list = [float(x.strip()) for x in input_nilai.split(",") if x.strip()]
        
        if resistor_list:
            is_series = (tipe_rangkaian == "Seri" or tipe_rangkaian == "Series")
            if is_series:
                r_total = sum(resistor_list)
                with col_input:
                    st.success(f"Total Resistance ($R_{{tot}}$) = **{r_total:.2f} Ω**")
                
                fig, ax = plt.subplots(figsize=(6, 2.5))
                ax.set_title("Series Resistor Diagram", fontsize=10, fontweight='bold')
                x_pos = 0
                ax.plot([x_pos, x_pos + 0.5], [0, 0], color='black', lw=2)
                x_pos += 0.5
                
                for idx, r in enumerate(resistor_list):
                    rect = plt.Rectangle((x_pos, -0.2), 0.8, 0.4, facecolor='#4CAF50', edgecolor='black', lw=1.5)
                    ax.add_patch(rect)
                    ax.text(x_pos + 0.4, 0.3, f"R{idx+1}\n{r} Ω", ha='center', va='bottom', fontsize=8, fontweight='bold')
                    x_pos += 0.8
                    ax.plot([x_pos, x_pos + 0.5], [0, 0], color='black', lw=2)
                    x_pos += 0.5
                    
                ax.set_xlim(-0.2, x_pos + 0.2)
                ax.set_ylim(-0.8, 0.8)
                ax.axis('off')
                
                with col_view:
                    st.pyplot(fig)
                
            else:
                inv_sum = sum(1.0 / r for r in resistor_list if r > 0)
                if inv_sum > 0:
                    r_total = 1.0 / inv_sum
                    with col_input:
                        st.success(f"Total Resistance ($R_{{tot}}$) = **{r_total:.2f} Ω**")
                    
                    num_r = len(resistor_list)
                    fig, ax = plt.subplots(figsize=(6, max(2.5, num_r * 0.8)))
                    ax.set_title("Parallel Resistor Diagram", fontsize=10, fontweight='bold')
                    
                    y_positions = np.linspace(num_r - 1, 0, num_r)
                    ax.plot([0, 0], [y_positions[0], y_positions[-1]], color='black', lw=2)
                    ax.plot([2, 2], [y_positions[0], y_positions[-1]], color='black', lw=2)
                    ax.plot([-0.4, 0], [(y_positions[0] + y_positions[-1])/2, (y_positions[0] + y_positions[-1])/2], color='black', lw=2)
                    ax.plot([2, 2.4], [(y_positions[0] + y_positions[-1])/2, (y_positions[0] + y_positions[-1])/2], color='black', lw=2)
                    
                    for idx, (r, y) in enumerate(zip(resistor_list, y_positions)):
                        ax.plot([0, 0.6], [y, y], color='black', lw=1.5)
                        rect = plt.Rectangle((0.6, y - 0.15), 0.8, 0.3, facecolor='#2196F3', edgecolor='black', lw=1.5)
                        ax.add_patch(rect)
                        ax.text(1.0, y + 0.2, f"R{idx+1} = {r} Ω", ha='center', va='bottom', fontsize=8, fontweight='bold')
                        ax.plot([1.4, 2], [y, y], color='black', lw=1.5)
                        
                    ax.set_xlim(-0.6, 2.6)
                    ax.set_ylim(-0.5, num_r)
                    ax.axis('off')
                    
                    with col_view:
                        st.pyplot(fig)
                else:
                    st.error("Resistor values cannot be 0!")
        else:
            st.warning("Please enter valid resistor values.")
    except ValueError:
        st.error("Invalid input format! Use numbers separated by commas (e.g., 10, 20, 30).")

# =========================================================
# MENU 3: DAYA & ENERGI LISTRIK
# =========================================================
elif menu == t["menu_options"][2]:
    st.header(t["power_header"])
    st.write(t["power_desc"])
    
    pilihan_daya = st.radio(t["power_method"], t["power_opts"])
    
    if pilihan_daya == t["power_opts"][0]:
        v_val = st.number_input("Voltage (V):", min_value=0.0, value=220.0)
        i_val = st.number_input("Current (A):", min_value=0.0, value=2.0)
        if st.button("Calculate Power"):
            p_val = v_val * i_val
            st.success(f"Power ($P$) = **{p_val:.2f} Watts**")
            
    else:
        i_val = st.number_input("Current (A):", min_value=0.0, value=2.0)
        r_val = st.number_input("Resistance (Ω):", min_value=0.0, value=50.0)
        if st.button("Calculate Power"):
            p_val = (i_val ** 2) * r_val
            st.success(f"Power ($P$) = **{p_val:.2f} Watts**")

# =========================================================
# MENU 4: SIMULASI GELOMBANG AC
# =========================================================
elif menu == t["menu_options"][3]:
    st.header(t["ac_header"])
    st.write(t["ac_desc"])
    
    v_max = st.slider(t["ac_vmax"], min_value=10, max_value=380, value=220)
    frekuensi = st.slider(t["ac_freq"], min_value=1, max_value=100, value=50)
    
    t_axis = np.linspace(0, 0.05, 500)
    v_t = v_max * np.sin(2 * np.pi * frekuensi * t_axis)
    
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(t_axis * 1000, v_t, color='blue', linewidth=2, label=f'V(t) = {v_max} sin(2π {frekuensi} t)')
    ax.set_title("AC Sinusoidal Voltage Graph", fontsize=12, fontweight='bold')
    ax.set_xlabel("Time (milliseconds / ms)")
    ax.set_ylabel("Voltage (V)")
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.legend()
    
    st.pyplot(fig)


# =========================================================
# TAMBAHAN: PUSAT MATERI PEMBELAJARAN FISIKA
# CircuitLab Mini Pro
# =========================================================

st.markdown("---")
st.header("📚 Pusat Materi Pembelajaran Fisika")
st.write(
    "Pelajari konsep dasar listrik, rumus, simbol, "
    "satuan, dan contoh perhitungan."
)

materi_pilihan = st.selectbox(
    "Pilih materi yang ingin dipelajari:",
    [
        "Hukum Ohm",
        "Rangkaian Seri dan Paralel",
        "Daya dan Energi Listrik",
        "Gelombang Arus Bolak-Balik (AC)"
    ],
    key="pilihan_materi_fisika"
)

if materi_pilihan == "Hukum Ohm":
    st.subheader("1. Hukum Ohm")
    st.write(
        "Hukum Ohm menjelaskan hubungan antara tegangan, "
        "kuat arus, dan hambatan listrik. Arus yang mengalir "
        "akan semakin besar jika tegangan meningkat, dengan "
        "hambatan tetap."
    )

    st.latex(r"V = I \times R")

    st.markdown("""
    **Keterangan simbol:**
    - V = Tegangan listrik (Volt)
    - I = Kuat arus listrik (Ampere)
    - R = Hambatan listrik (Ohm)

    **Contoh soal:**

    Sebuah resistor memiliki hambatan 10 Ω dan dialiri
    arus sebesar 2 A. Berapakah tegangannya?
    """)

    st.latex(r"V = 2 \times 10 = 20\ \text{Volt}")
    st.success("Jadi, tegangan listrik adalah 20 Volt.")

elif materi_pilihan == "Rangkaian Seri dan Paralel":
    st.subheader("2. Rangkaian Seri dan Paralel")

    st.markdown("""
    **Rangkaian Seri**

    Resistor disusun secara berurutan dalam satu jalur.
    Arus yang mengalir melalui setiap resistor sama.

    Rumus hambatan total:
    """)
    st.latex(r"R_{total} = R_1 + R_2 + R_3 + \cdots")

    st.markdown("""
    **Rangkaian Paralel**

    Resistor disusun pada beberapa cabang.
    Tegangan pada setiap cabang sama.
    
    Rumus hambatan total:
    """)
    st.latex(
        r"\frac{1}{R_{total}} = "
        r"\frac{1}{R_1} + \frac{1}{R_2} + "
        r"\frac{1}{R_3} + \cdots"
    )

    st.markdown("""
    **Keterangan simbol:**
    - R_total = Hambatan total (Ω)
    - R₁, R₂, R₃ = Hambatan masing-masing resistor (Ω)

    **Contoh soal:**

    Tiga resistor 10 Ω, 20 Ω, dan 30 Ω disusun seri.
    """)
    st.latex(r"R_{total} = 10 + 20 + 30 = 60\ \Omega")
    st.success("Hambatan total rangkaian seri adalah 60 Ω.")

elif materi_pilihan == "Daya dan Energi Listrik":
    st.subheader("3. Daya dan Energi Listrik")

    st.write(
        "Daya listrik adalah laju penggunaan atau perubahan "
        "energi listrik setiap satuan waktu."
    )

    st.markdown("**Rumus daya listrik:**")
    st.latex(r"P = V \times I")
    st.latex(r"P = I^2 \times R")
    st.latex(r"P = \frac{V^2}{R}")

    st.markdown("**Rumus energi listrik:**")
    st.latex(r"E = P \times t")

    st.markdown("""
    **Keterangan simbol:**
    - P = Daya listrik (Watt)
    - V = Tegangan (Volt)
    - I = Kuat arus (Ampere)
    - R = Hambatan (Ohm)
    - E = Energi listrik (Joule)
    - t = Waktu (sekon)

    **Contoh soal:**

    Sebuah alat listrik menggunakan tegangan 220 V
    dan arus 2 A. Berapakah dayanya?
    """)

    st.latex(r"P = 220 \times 2 = 440\ \text{Watt}")
    st.success("Daya listrik alat tersebut adalah 440 Watt.")

elif materi_pilihan == "Gelombang Arus Bolak-Balik (AC)":
    st.subheader("4. Gelombang Arus Bolak-Balik (AC)")

    st.write(
        "Arus bolak-balik atau Alternating Current (AC) "
        "adalah arus listrik yang arah dan nilainya berubah "
        "secara periodik terhadap waktu."
    )

    st.markdown("**Persamaan tegangan AC sinusoidal:**")
    st.latex(r"v(t) = V_{max}\sin(2\pi f t)")

    st.markdown("**Hubungan frekuensi dan periode:**")
    st.latex(r"T = \frac{1}{f}")

    st.markdown("""
    **Keterangan simbol:**
    - v(t) = Tegangan sesaat (Volt)
    - V_max = Tegangan maksimum (Volt)
    - f = Frekuensi (Hertz)
    - T = Periode (sekon)
    - t = Waktu (sekon)

    **Contoh soal:**

    Jika frekuensi gelombang AC adalah 50 Hz,
    berapakah periodenya?
    """)

    st.latex(r"T = \frac{1}{50} = 0{,}02\ \text{s}")
    st.success("Periode gelombang AC adalah 0,02 sekon.")

st.info(
    "Materi ini merupakan ringkasan konsep dasar untuk "
    "mendampingi penggunaan kalkulator dan simulasi "
    "CircuitLab Mini Pro."
)


# =========================================================
# TAMBAHAN: PENJELASAN OTOMATIS HASIL PERHITUNGAN
# CircuitLab Mini Pro
# =========================================================

st.markdown("---")
st.header("🧠 Analisis dan Penjelasan Otomatis")
st.write(
    "Masukkan nilai pada simulasi berikut untuk mendapatkan "
    "hasil perhitungan dan penjelasan konsep fisikanya."
)

jenis_analisis = st.selectbox(
    "Pilih jenis perhitungan:",
    [
        "Hukum Ohm",
        "Hambatan Seri dan Paralel",
        "Daya Listrik",
        "Gelombang Arus AC"
    ],
    key="clmp_jenis_analisis"
)

# ---------------------------------------------------------
# 1. ANALISIS HUKUM OHM
# ---------------------------------------------------------

if jenis_analisis == "Hukum Ohm":

    st.subheader("⚡ Analisis Hukum Ohm")

    tegangan_ohm = st.number_input(
        "Masukkan tegangan (Volt):",
        min_value=0.0,
        value=12.0,
        step=1.0,
        key="clmp_tegangan_ohm"
    )

    hambatan_ohm = st.number_input(
        "Masukkan hambatan (Ohm):",
        min_value=0.1,
        value=6.0,
        step=1.0,
        key="clmp_hambatan_ohm"
    )

    arus_ohm = tegangan_ohm / hambatan_ohm

    st.latex(r"I = \frac{V}{R}")

    st.metric("Kuat Arus Listrik", f"{arus_ohm:.2f} A")

    st.info(
        f"Tegangan sebesar {tegangan_ohm:.2f} V "
        f"diberikan pada hambatan {hambatan_ohm:.2f} Ω."
    )

    st.success(
        f"Hasilnya, arus yang mengalir adalah "
        f"{arus_ohm:.2f} Ampere."
    )

    st.write(
        "Artinya, setiap detik terdapat muatan listrik "
        "yang mengalir melalui penghantar. Semakin besar "
        "tegangan, arus akan semakin besar jika hambatan tetap."
    )

# ---------------------------------------------------------
# 2. ANALISIS RANGKAIAN SERI DAN PARALEL
# ---------------------------------------------------------

elif jenis_analisis == "Hambatan Seri dan Paralel":

    st.subheader("🔌 Analisis Hambatan Rangkaian")

    jenis_rangkaian = st.radio(
        "Pilih susunan resistor:",
        ["Seri", "Paralel"],
        horizontal=True,
        key="clmp_jenis_rangkaian"
    )

    r1 = st.number_input(
        "Hambatan pertama (Ω):",
        min_value=0.1,
        value=10.0,
        step=1.0,
        key="clmp_r1"
    )

    r2 = st.number_input(
        "Hambatan kedua (Ω):",
        min_value=0.1,
        value=20.0,
        step=1.0,
        key="clmp_r2"
    )

    r3 = st.number_input(
        "Hambatan ketiga (Ω):",
        min_value=0.1,
        value=30.0,
        step=1.0,
        key="clmp_r3"
    )

    if jenis_rangkaian == "Seri":

        total_r = r1 + r2 + r3

        st.latex(
            r"R_{total} = R_1 + R_2 + R_3"
        )

        st.metric("Hambatan Total", f"{total_r:.2f} Ω")

        st.success(
            f"Hambatan total rangkaian seri adalah "
            f"{total_r:.2f} Ohm."
        )

        st.write(
            "Pada rangkaian seri, hambatan total merupakan "
            "jumlah seluruh hambatan. Arus yang mengalir "
            "pada setiap resistor memiliki nilai yang sama."
        )

    else:

        total_r = 1 / (
            (1 / r1) + (1 / r2) + (1 / r3)
        )

        st.latex(
            r"\frac{1}{R_{total}} = "
            r"\frac{1}{R_1} + "
            r"\frac{1}{R_2} + "
            r"\frac{1}{R_3}"
        )

        st.metric("Hambatan Total", f"{total_r:.2f} Ω")

        st.success(
            f"Hambatan total rangkaian paralel adalah "
            f"{total_r:.2f} Ohm."
        )

        st.write(
            "Pada rangkaian paralel, arus terbagi ke beberapa "
            "cabang. Tegangan pada setiap cabang memiliki "
            "nilai yang sama. Hambatan totalnya lebih kecil "
            "daripada hambatan terkecil pada cabang."
        )

# ---------------------------------------------------------
# 3. ANALISIS DAYA LISTRIK
# ---------------------------------------------------------

elif jenis_analisis == "Daya Listrik":

    st.subheader("💡 Analisis Daya Listrik")

    tegangan_daya = st.number_input(
        "Masukkan tegangan (Volt):",
        min_value=0.0,
        value=220.0,
        step=10.0,
        key="clmp_tegangan_daya"
    )

    arus_daya = st.number_input(
        "Masukkan kuat arus (Ampere):",
        min_value=0.0,
        value=2.0,
        step=0.5,
        key="clmp_arus_daya"
    )

    daya = tegangan_daya * arus_daya

    st.latex(r"P = V \times I")

    st.metric("Daya Listrik", f"{daya:.2f} Watt")

    st.success(
        f"Daya listrik yang digunakan adalah "
        f"{daya:.2f} Watt."
    )

    st.write(
        "Artinya, alat listrik menggunakan atau mengubah "
        "energi sebesar nilai daya tersebut setiap detik. "
        "Semakin besar daya, semakin besar energi yang "
        "digunakan dalam waktu yang sama."
    )

    waktu_daya = st.number_input(
        "Masukkan lama penggunaan (sekon):",
        min_value=0.0,
        value=10.0,
        step=1.0,
        key="clmp_waktu_daya"
    )

    energi = daya * waktu_daya

    st.latex(r"E = P \times t")

    st.metric("Energi Listrik", f"{energi:.2f} Joule")

    st.write(
        f"Selama {waktu_daya:.2f} sekon, energi yang "
        f"digunakan adalah {energi:.2f} Joule."
    )

# ---------------------------------------------------------
# 4. ANALISIS GELOMBANG ARUS AC
# ---------------------------------------------------------

elif jenis_analisis == "Gelombang Arus AC":

    st.subheader("〰️ Analisis Gelombang Arus AC")

    frekuensi_ac = st.number_input(
        "Masukkan frekuensi (Hz):",
        min_value=0.1,
        value=50.0,
        step=1.0,
        key="clmp_frekuensi_ac"
    )

    tegangan_maks = st.number_input(
        "Masukkan tegangan maksimum (Volt):",
        min_value=0.0,
        value=311.0,
        step=10.0,
        key="clmp_tegangan_maks"
    )

    periode_ac = 1 / frekuensi_ac
    tegangan_efektif = tegangan_maks / (2 ** 0.5)

    st.latex(r"T = \frac{1}{f}")

    st.metric("Periode Gelombang", f"{periode_ac:.4f} sekon")

    st.latex(r"V_{rms} = \frac{V_{max}}{\sqrt{2}}")

    st.metric(
        "Tegangan Efektif (RMS)",
        f"{tegangan_efektif:.2f} Volt"
    )

    st.success(
        f"Frekuensi {frekuensi_ac:.2f} Hz menghasilkan "
        f"periode {periode_ac:.4f} sekon."
    )

    st.write(
        f"Tegangan efektif gelombang tersebut adalah "
        f"{tegangan_efektif:.2f} Volt."
    )

    st.write(
        "Artinya, satu gelombang menyelesaikan satu siklus "
        "dalam waktu sesuai nilai periodenya. Tegangan RMS "
        "merupakan nilai tegangan AC yang setara dengan "
        "tegangan DC dalam menghasilkan daya pada beban resistif."
    )

st.caption(
    "Catatan: Hasil perhitungan menggunakan model dan "
    "persamaan dasar fisika. Hasil dapat berbeda pada "
    "rangkaian nyata karena toleransi komponen dan kondisi "
    "pengukuran."
)


# =========================================================
# TAMBAHAN: SIMULASI RANGKAIAN LISTRIK INTERAKTIF
# CircuitLab Mini Pro
# =========================================================

st.markdown("---")
st.header("🔋 Virtual Lab: Simulasi Rangkaian Listrik")
st.write(
    "Ubah nilai tegangan baterai dan hambatan resistor "
    "untuk melihat pengaruhnya terhadap arus listrik."
)

col_sim1, col_sim2 = st.columns(2)

with col_sim1:
    tegangan_baterai = st.slider(
        "Tegangan Baterai (Volt)",
        min_value=1,
        max_value=24,
        value=12,
        key="clmp_sim_baterai"
    )

with col_sim2:
    hambatan_resistor = st.slider(
        "Hambatan Resistor (Ohm)",
        min_value=1,
        max_value=100,
        value=10,
        key="clmp_sim_resistor"
    )

# Menghitung arus berdasarkan Hukum Ohm
arus_simulasi = tegangan_baterai / hambatan_resistor

# Menghitung daya resistor
daya_simulasi = (
    tegangan_baterai * arus_simulasi
)

st.markdown("### Diagram Rangkaian")

st.markdown(
    f"""
    <div style="
        background-color:#EAF2FC;
        padding:20px;
        border-radius:14px;
        text-align:center;
        border:1px solid #B8CCE8;
        color:#17345F;
    ">
        <div style="font-size:20px;font-weight:bold;">
            🔋 BATERAI
        </div>
        <div style="font-size:17px;margin:8px;">
            {tegangan_baterai} Volt
        </div>
        <div style="font-size:28px;">
            ↓
        </div>
        <div style="
            background-color:white;
            padding:15px;
            border-radius:10px;
            display:inline-block;
            min-width:180px;
            border:2px solid #2457A7;
        ">
            <div style="font-size:22px;">▭</div>
            <b>RESISTOR</b>
            <div>{hambatan_resistor} Ω</div>
        </div>
        <div style="font-size:28px;">↓</div>
        <div style="font-size:18px;font-weight:bold;">
            🔄 ARUS LISTRIK
        </div>
        <div style="font-size:17px;">
            {arus_simulasi:.2f} Ampere
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("### Hasil Simulasi")

hasil1, hasil2, hasil3 = st.columns(3)

hasil1.metric(
    "Tegangan",
    f"{tegangan_baterai} V"
)

hasil2.metric(
    "Arus Listrik",
    f"{arus_simulasi:.2f} A"
)

hasil3.metric(
    "Daya Resistor",
    f"{daya_simulasi:.2f} W"
)

st.markdown("### Persamaan yang Digunakan")

st.latex(r"I = \frac{V}{R}")

st.latex(r"P = V \times I")

st.markdown("### Penjelasan Hasil")

if arus_simulasi >= 2:
    st.success(
        "Arus listrik yang mengalir relatif besar "
        "dibandingkan rentang simulasi ini. "
        "Hal ini terjadi karena tegangan cukup besar "
        "atau hambatan relatif kecil."
    )
else:
    st.info(
        "Arus listrik yang mengalir relatif kecil "
        "dibandingkan rentang simulasi ini. "
        "Hal ini dapat terjadi karena tegangan kecil "
        "atau hambatan cukup besar."
    )

st.write(
    f"Dengan tegangan {tegangan_baterai} Volt dan "
    f"hambatan {hambatan_resistor} Ohm, arus yang "
    f"dihasilkan adalah {arus_simulasi:.2f} Ampere."
)

st.caption(
    "Simulasi ini menggunakan model rangkaian DC "
    "sederhana dengan satu resistor ideal."
)


# =========================================================
# TAMBAHAN: GRAFIK HUBUNGAN TEGANGAN, ARUS, DAN HAMBATAN
# CircuitLab Mini Pro
# =========================================================

st.markdown("---")
st.header("📈 Grafik Hubungan Besaran Listrik")

st.write(
    "Amati bagaimana perubahan tegangan dan hambatan "
    "memengaruhi kuat arus berdasarkan Hukum Ohm."
)

jenis_grafik = st.selectbox(
    "Pilih hubungan yang ingin diamati:",
    [
        "Tegangan terhadap Arus",
        "Hambatan terhadap Arus"
    ],
    key="clmp_pilihan_grafik"
)

fig_grafik, ax_grafik = plt.subplots(figsize=(9, 4.5))

if jenis_grafik == "Tegangan terhadap Arus":

    hambatan_grafik = st.slider(
        "Atur hambatan tetap (Ω):",
        min_value=1,
        max_value=100,
        value=10,
        key="clmp_grafik_hambatan"
    )

    daftar_tegangan = np.linspace(0, 24, 100)
    daftar_arus = daftar_tegangan / hambatan_grafik

    ax_grafik.plot(
        daftar_tegangan,
        daftar_arus,
        linewidth=2.5,
        label="I = V/R"
    )

    ax_grafik.set_xlabel("Tegangan (Volt)")
    ax_grafik.set_ylabel("Arus (Ampere)")
    ax_grafik.set_title(
        "Hubungan Tegangan terhadap Arus"
    )

    ax_grafik.grid(True, alpha=0.3)
    ax_grafik.legend()

    st.pyplot(fig_grafik)
    plt.close(fig_grafik)

    st.latex(r"I = \frac{V}{R}")

    st.info(
        f"Pada hambatan tetap {hambatan_grafik} Ω, "
        "arus bertambah secara sebanding dengan tegangan. "
        "Grafik berbentuk garis lurus."
    )

else:

    tegangan_grafik = st.slider(
        "Atur tegangan tetap (V):",
        min_value=1,
        max_value=24,
        value=12,
        key="clmp_grafik_tegangan"
    )

    daftar_hambatan = np.linspace(1, 100, 100)
    daftar_arus = tegangan_grafik / daftar_hambatan

    ax_grafik.plot(
        daftar_hambatan,
        daftar_arus,
        linewidth=2.5,
        label="I = V/R"
    )

    ax_grafik.set_xlabel("Hambatan (Ohm)")
    ax_grafik.set_ylabel("Arus (Ampere)")
    ax_grafik.set_title(
        "Hubungan Hambatan terhadap Arus"
    )

    ax_grafik.grid(True, alpha=0.3)
    ax_grafik.legend()

    st.pyplot(fig_grafik)
    plt.close(fig_grafik)

    st.latex(r"I = \frac{V}{R}")

    st.info(
        f"Pada tegangan tetap {tegangan_grafik} V, "
        "semakin besar hambatan maka semakin kecil "
        "arus listrik yang mengalir."
    )

st.caption(
    "Grafik dibuat berdasarkan persamaan Hukum Ohm "
    "untuk rangkaian DC sederhana."
)


# =========================================================
# TAMBAHAN: KUIS INTERAKTIF DAN PENILAIAN OTOMATIS
# CircuitLab Mini Pro
# =========================================================

st.markdown("---")
st.header("📝 Kuis Interaktif Fisika")
st.write(
    "Uji pemahamanmu tentang Hukum Ohm, rangkaian listrik, "
    "daya listrik, dan arus bolak-balik."
)

soal_kuis = [
    {
        "soal": "1. Sebuah resistor memiliki hambatan 5 Ω dan dialiri arus 2 A. Berapakah tegangannya?",
        "opsi": [
            "A. 2 Volt",
            "B. 5 Volt",
            "C. 10 Volt",
            "D. 15 Volt"
        ],
        "jawaban": "C. 10 Volt",
        "pembahasan": "Hukum Ohm: V = I × R = 2 × 5 = 10 Volt."
    },
    {
        "soal": "2. Bagaimana sifat arus pada rangkaian seri?",
        "opsi": [
            "A. Arus berbeda pada setiap resistor",
            "B. Arus sama pada setiap resistor",
            "C. Tegangan selalu nol",
            "D. Hambatan total selalu nol"
        ],
        "jawaban": "B. Arus sama pada setiap resistor",
        "pembahasan": "Rangkaian seri hanya memiliki satu jalur arus, sehingga arus yang melewati setiap komponen sama."
    },
    {
        "soal": "3. Dua resistor 10 Ω dan 20 Ω disusun seri. Berapa hambatan totalnya?",
        "opsi": [
            "A. 5 Ω",
            "B. 10 Ω",
            "C. 20 Ω",
            "D. 30 Ω"
        ],
        "jawaban": "D. 30 Ω",
        "pembahasan": "Hambatan seri dijumlahkan: Rtotal = 10 + 20 = 30 Ω."
    },
    {
        "soal": "4. Sebuah alat menggunakan tegangan 12 V dan arus 3 A. Berapa dayanya?",
        "opsi": [
            "A. 4 Watt",
            "B. 15 Watt",
            "C. 36 Watt",
            "D. 48 Watt"
        ],
        "jawaban": "C. 36 Watt",
        "pembahasan": "Daya listrik: P = V × I = 12 × 3 = 36 Watt."
    },
    {
        "soal": "5. Jika frekuensi arus AC adalah 50 Hz, berapa periodenya?",
        "opsi": [
            "A. 0,01 sekon",
            "B. 0,02 sekon",
            "C. 0,5 sekon",
            "D. 50 sekon"
        ],
        "jawaban": "B. 0,02 sekon",
        "pembahasan": "Periode: T = 1/f = 1/50 = 0,02 sekon."
    },
    {
        "soal": "6. Apa yang terjadi pada arus jika hambatan diperbesar dan tegangan tetap?",
        "opsi": [
            "A. Arus semakin besar",
            "B. Arus semakin kecil",
            "C. Arus selalu tetap",
            "D. Tegangan menjadi nol"
        ],
        "jawaban": "B. Arus semakin kecil",
        "pembahasan": "Berdasarkan I = V/R, jika tegangan tetap dan hambatan meningkat, arus akan menurun."
    },
    {
        "soal": "7. Satuan SI untuk kuat arus listrik adalah ...",
        "opsi": [
            "A. Volt",
            "B. Ohm",
            "C. Watt",
            "D. Ampere"
        ],
        "jawaban": "D. Ampere",
        "pembahasan": "Kuat arus listrik memiliki satuan SI Ampere (A)."
    },
    {
        "soal": "8. Pada rangkaian paralel, besaran yang sama pada setiap cabang adalah ...",
        "opsi": [
            "A. Tegangan",
            "B. Arus",
            "C. Hambatan",
            "D. Daya"
        ],
        "jawaban": "A. Tegangan",
        "pembahasan": "Pada rangkaian paralel, setiap cabang terhubung pada dua titik yang sama sehingga tegangannya sama."
    },
    {
        "soal": "9. Energi listrik dapat dihitung menggunakan persamaan ...",
        "opsi": [
            "A. E = P × t",
            "B. E = V/R",
            "C. E = I/R",
            "D. E = R × t"
        ],
        "jawaban": "A. E = P × t",
        "pembahasan": "Energi listrik adalah daya dikalikan waktu, yaitu E = P × t."
    },
    {
        "soal": "10. Bentuk gelombang tegangan AC sinusoidal berubah terhadap ...",
        "opsi": [
            "A. Massa dan gaya",
            "B. Waktu",
            "C. Luas permukaan",
            "D. Volume benda"
        ],
        "jawaban": "B. Waktu",
        "pembahasan": "Tegangan AC sinusoidal berubah secara periodik terhadap waktu."
    }
]

# Form agar jawaban dikirim sekaligus
with st.form("clmp_form_kuis"):

    jawaban_pengguna = []

    for nomor, soal in enumerate(soal_kuis):
        st.markdown(f"**{soal['soal']}**")

        jawaban = st.radio(
            "Pilih jawaban:",
            soal["opsi"],
            index=None,
            key=f"clmp_jawaban_kuis_{nomor}"
        )

        jawaban_pengguna.append(jawaban)
        st.markdown("---")

    tombol_kuis = st.form_submit_button(
        "📊 Periksa Jawaban dan Lihat Nilai",
        use_container_width=True
    )

if tombol_kuis:

    jumlah_benar = 0

    for nomor, soal in enumerate(soal_kuis):
        if jawaban_pengguna[nomor] == soal["jawaban"]:
            jumlah_benar += 1

    nilai_kuis = jumlah_benar * 10

    st.markdown("## 📋 Hasil Kuis")

    hasil_kolom1, hasil_kolom2 = st.columns(2)

    hasil_kolom1.metric(
        "Nilai Akhir",
        f"{nilai_kuis}/100"
    )

    hasil_kolom2.metric(
        "Jawaban Benar",
        f"{jumlah_benar}/10"
    )

    if nilai_kuis >= 80:
        st.success(
            "Sangat baik! Kamu sudah memahami sebagian besar "
            "materi kelistrikan."
        )
    elif nilai_kuis >= 60:
        st.info(
            "Cukup baik! Pelajari kembali beberapa materi "
            "yang masih belum dikuasai."
        )
    else:
        st.warning(
            "Ayo belajar kembali. Baca materi pembelajaran "
            "dan coba kerjakan kuis sekali lagi."
        )

    st.markdown("### Pembahasan Setiap Soal")

    for nomor, soal in enumerate(soal_kuis):

        st.markdown(f"**{soal['soal']}**")

        if jawaban_pengguna[nomor] == soal["jawaban"]:
            st.success(
                f"Jawaban kamu benar: {soal['jawaban']}"
            )
        else:
            st.error(
                f"Jawaban kamu: "
                f"{jawaban_pengguna[nomor] or 'Belum dijawab'}"
            )
            st.info(
                f"Jawaban yang benar: {soal['jawaban']}"
            )

        st.write(f"Pembahasan: {soal['pembahasan']}")
        st.markdown("---")

    st.caption(
        "Nilai dihitung berdasarkan jumlah jawaban benar. "
        "Setiap soal memiliki bobot 10 poin."
    )


# =========================================================
# TAMBAHAN: RIWAYAT HASIL BELAJAR DAN DASHBOARD PENGGUNA
# CircuitLab Mini Pro
# =========================================================

import csv
import os
from datetime import datetime

st.markdown("---")
st.header("📊 Dashboard dan Riwayat Hasil Belajar")

# Menyimpan hasil kuis sementara ke session
if tombol_kuis:
    st.session_state["clmp_pending_score"] = nilai_kuis
    st.session_state["clmp_pending_correct"] = jumlah_benar
    st.session_state["clmp_pending_username"] = st.session_state["clmp_user"]["username"]
    st.session_state["clmp_pending_nama"] = st.session_state["clmp_user"]["nama"]

# Lokasi file penyimpanan
file_riwayat = "riwayat_kuis_circuitlab.csv"

# Membuat file jika belum tersedia
if not os.path.exists(file_riwayat):
    with open(file_riwayat, "w", newline="", encoding="utf-8") as file:
        penulis = csv.writer(file)
        penulis.writerow([
            "Nama Peserta",
            "Nilai",
            "Jawaban Benar",
            "Tanggal dan Waktu"
        ])

# Form penyimpanan nilai
if "clmp_pending_score" in st.session_state:

    st.subheader("💾 Simpan Hasil Kuis")

    with st.form("clmp_simpan_riwayat"):

        nama_peserta = st.text_input(
            "Masukkan nama peserta:",
            placeholder="Contoh: Andi"
        )

        simpan_hasil = st.form_submit_button(
            "Simpan Hasil Kuis",
            use_container_width=True
        )

    if simpan_hasil:

        if nama_peserta.strip() == "":
            st.warning("Silakan masukkan nama terlebih dahulu.")

        else:
            tanggal_sekarang = datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            )

            with open(
                file_riwayat,
                "a",
                newline="",
                encoding="utf-8"
            ) as file:

                penulis = csv.writer(file)

                penulis.writerow([
                    nama_peserta.strip(),
                    st.session_state["clmp_pending_score"],
                    st.session_state["clmp_pending_correct"],
                    tanggal_sekarang
                ])

            del st.session_state["clmp_pending_score"]
            del st.session_state["clmp_pending_correct"]

            st.success("Hasil kuis berhasil disimpan!")

# Membaca data riwayat
data_riwayat = []

with open(
    file_riwayat,
    "r",
    newline="",
    encoding="utf-8"
) as file:

    pembaca = csv.DictReader(file)
    data_riwayat = list(pembaca)

st.markdown("### 📚 Riwayat Pengerjaan Kuis")

if len(data_riwayat) > 0:

    # Menghitung statistik nilai
    semua_nilai = [
        int(data["Nilai"]) for data in data_riwayat
    ]

    rata_rata = sum(semua_nilai) / len(semua_nilai)
    nilai_tertinggi = max(semua_nilai)

    kolom1, kolom2, kolom3 = st.columns(3)

    kolom1.metric(
        "Jumlah Pengerjaan",
        len(data_riwayat)
    )

    kolom2.metric(
        "Rata-rata Nilai",
        f"{rata_rata:.1f}"
    )

    kolom3.metric(
        "Nilai Tertinggi",
        nilai_tertinggi
    )

    st.markdown("#### Daftar Hasil Peserta")

    st.dataframe(
        data_riwayat[::-1],
        use_container_width=True,
        hide_index=True
    )

    st.markdown("#### Grafik Perkembangan Nilai")

    nama_grafik = [
        data["Nama Peserta"] + " (" + str(i + 1) + ")"
        for i, data in enumerate(data_riwayat)
    ]

    nilai_grafik = [
        int(data["Nilai"]) for data in data_riwayat
    ]

    fig_riwayat, ax_riwayat = plt.subplots(figsize=(9, 4))

    ax_riwayat.bar(nama_grafik, nilai_grafik)

    ax_riwayat.set_xlabel("Peserta")
    ax_riwayat.set_ylabel("Nilai")
    ax_riwayat.set_title("Riwayat Nilai Kuis")

    ax_riwayat.set_ylim(0, 100)
    ax_riwayat.grid(axis="y", alpha=0.3)

    plt.xticks(rotation=30, ha="right")
    st.pyplot(fig_riwayat)
    plt.close(fig_riwayat)

else:

    st.info(
        "Belum ada hasil kuis yang tersimpan. "
        "Kerjakan kuis terlebih dahulu, kemudian simpan hasilnya."
    )

st.caption(
    "Penyimpanan versi ini menggunakan file CSV lokal. "
    "Data pada aplikasi online dapat hilang ketika server "
    "diatur ulang. Untuk penyimpanan permanen dan banyak "
    "pengguna, diperlukan database atau layanan penyimpanan cloud."
)


# ==========================================================
# TAHAP 12 - DASHBOARD PENGGUNA CIRCUITLAB MINI PRO
# ==========================================================

st.markdown("---")
st.header("🏠 Dashboard Pengguna")

# Mengambil nama pengguna yang sedang login
pengguna_aktif = st.session_state.get("clmp_user", {})
nama_pengguna = pengguna_aktif.get("nama", "Pengguna")

st.markdown(f"""
<div style="
    background: linear-gradient(120deg, #102A43, #2457A7);
    padding: 25px;
    border-radius: 15px;
    color: white;
    margin-bottom: 20px;
">
    <h2 style="color:white;">Selamat Datang, {nama_pengguna}!</h2>
    <p style="color:#E5EEFF;">
        Selamat belajar dan bereksperimen dengan CircuitLab Mini Pro.
    </p>
</div>
""", unsafe_allow_html=True)

# Ringkasan fitur
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Kalkulator", "4 Fitur")

with col2:
    st.metric("Materi", "4 Topik")

with col3:
    st.metric("Kuis", "10 Soal")

st.subheader("📚 Fitur Pembelajaran")

fitur = [
    ("⚡ Kalkulator Hukum Ohm", "Menghitung tegangan, arus, dan hambatan listrik."),
    ("🔌 Rangkaian Resistor", "Mempelajari rangkaian seri dan paralel."),
    ("💡 Daya dan Energi", "Menghitung daya serta energi listrik."),
    ("〰️ Gelombang AC", "Melihat bentuk gelombang arus bolak-balik."),
    ("📖 Materi Fisika", "Mempelajari konsep dasar kelistrikan."),
    ("🧪 Virtual Lab", "Melakukan simulasi sederhana rangkaian listrik."),
    ("📊 Grafik", "Mengamati hubungan antarbesaran listrik."),
    ("📝 Kuis", "Menguji pemahaman materi kelistrikan.")
]

for nama_fitur, deskripsi in fitur:
    with st.expander(nama_fitur):
        st.write(deskripsi)

st.info(
    "Gunakan menu navigasi aplikasi untuk membuka kalkulator, "
    "materi pembelajaran, simulasi, grafik, dan kuis."
)

st.caption("CircuitLab Mini Pro | Interactive Physics Learning Platform")

# Footer Informasi Hak Cipta
st.markdown("---")
st.markdown("<p style='text-align: center; color: gray;'>© 2026 Sasty Hijiriahni. All Rights Reserved. Independent Commercial Application.</p>", unsafe_allow_html=True)
