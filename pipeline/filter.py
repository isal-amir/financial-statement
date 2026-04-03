KEYWORDS_PAGE = [
    "Laporan Posisi Keuangan Konsolidasian",
    "Consolidated Statements of Financial Position",
    "Laporan Laba Rugi",
    "Consolidated Statements of Profit or Loss",
    'LAPORAN POSISI KEUANGAN KONSOLIDASIAN', 
    'CONSOLIDATED STATEMENTS OF FINANCIAL POSITION', 
    'LAPORAN LABA RUGI', 
    'CONSOLIDATED STATEMENTS OF PROFIT OR LOSS'
]

# Filter halaman mana saja yang cocok dan memuat keywords
def is_relevant_page(text):
    #text_lower = text.lower()
    return any(k in text for k in KEYWORDS_PAGE)

# Mengambil teks dalam satu halaman penuh dari halaman pilihan
def filter_pages(pages):
    return [p for p in pages if is_relevant_page(p["text"])]