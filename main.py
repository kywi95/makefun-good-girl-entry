"""Resep parfum dapur terinspirasi Good Girl, versi bahan pantry.

Peta aromanya sengaja diterjemahkan satu-satu: almond dan kopi sebagai
pembuka yang genit, melati dari teh melati plus orange-blossom water di
tengah, lalu kakao-vanila-kayu manis menggantikan tonka yang tidak aman
dimakan. Hasilnya pengharum jar ruangan di atas garam kasar, bukan
parfum kulit dan bukan untuk diminum.
"""

ENTRY = """Stiletto in the Pantry — a Good Girl-inspired kitchen scent (room jar, not for skin)
Top: 2 ml almond extract + zest of 1 lemon
Heart: 30 ml strong cooled coffee, 20 ml jasmine tea, 5 ml orange-blossom water
Base: 3 g cocoa powder, 2 ml vanilla extract, 1 g cinnamon, 20 ml vodka or witch hazel
Method: Stir coffee, tea and base in a clean jar. Whisk in cocoa until no dry pockets remain, then add almond, lemon zest and orange-blossom water. Rest 24 hours, strain through a coffee filter, and pour over 50 g coarse salt or uncooked rice in a small open jar. Refresh with 5 ml weekly.
Dark, sweet and flirtatious — heels on, apron still tied."""

assert len(ENTRY) <= 1000

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass

print(ENTRY)
