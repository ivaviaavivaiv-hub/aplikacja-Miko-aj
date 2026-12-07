import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

emoji_santa = "\\U0001f385"
emoji_tree = "\\U0001f384"

# Ustawienia strony Streamlit
st.set_page_config(page_title="Swiateczna Aplikacja", page_icon=emoji_santa)
st.title("Interaktywny Swiety Mikolaj!")

# 1. PANELE KONTROLNE (WIDGETY)
st.sidebar.header("Ustawienia swiateczne")
imie = st.sidebar.text_input("Podaj swoje imie:", "Przyjacielu")
liczba_platkow = st.sidebar.slider("Liczba platkow sniegu:", min_value=10, max_value=300, value=100)
kolor_tla = st.sidebar.color_picker("Wybierz kolor tla:", "#0d1b2a")

# OPCJE PREZENTU
typ_prezentu = st.sidebar.selectbox("Wybierz prezent dla Mikolaja:", ["Tablet", "Telefon", "Ksiazka"])
kolor_prezentu = st.sidebar.color_picker("Wybierz kolor prezentu:", "#023e8a")
kolor_skory = st.sidebar.color_picker("Wybierz kolor skory Mikolaja:", "#ffdbac")

# 2. FUNKCJA RYSOWANIA PLATKA SNIEGU
def narysuj_platek(ax, x, y, rozmiar=0.02):
    liczba_ramion = 6
    for i in range(liczba_ramion):
        kat = i * (2 * np.pi / liczba_ramion)
        dx = rozmiar * np.cos(kat)
        dy = rozmiar * np.sin(kat)
        ax.plot([x - dx, x + dx], [y - dy, y + dy], color='white', linewidth=1.5)

# 3. TWORZENIE RYSUNKU
fig, ax = plt.subplots(figsize=(8, 8))
fig.patch.set_facecolor(kolor_tla)
ax.set_facecolor(kolor_tla)

# Generowanie platkow sniegu
np.random.seed(42)
for _ in range(liczba_platkow):
    x_pos = np.random.rand()
    y_pos = np.random.rand()
    if y_pos > 0.15:
        narysuj_platek(ax, x_pos, y_pos, rozmiar=0.01 + np.random.rand() * 0.015)

# RYSOWANIE WYBRANEGO PREZENTU W MIEJSCU WORKA / W RECE
if typ_prezentu == "Tablet":
    # Obudowa tabletu
    prezent = patches.Rectangle((0.65, 0.15), 0.16, 0.22, angle=15, color=kolor_prezentu, zorder=2)
    ax.add_patch(prezent)
    # Ekran tabletu
    ekran = patches.Rectangle((0.665, 0.165), 0.13, 0.19, angle=15, color='#caf0f8', zorder=3)
    ax.add_patch(ekran)
    # Przycisk home
    przycisk = patches.Circle((0.73, 0.175), 0.01, color='black', zorder=4)
    ax.add_patch(przycisk)
elif typ_prezentu == "Telefon":
    # Obudowa telefonu (mniejsza i bardziej podluzna)
    prezent = patches.Rectangle((0.68, 0.18), 0.10, 0.18, angle=10, color=kolor_prezentu, zorder=2)
    ax.add_patch(prezent)
    # Ekran telefonu
    ekran = patches.Rectangle((0.69, 0.19), 0.08, 0.15, angle=10, color='#e0f2fe', zorder=3)
    ax.add_patch(ekran)
    # Glosnik u gory
    glosnik = patches.Rectangle((0.72, 0.33), 0.02, 0.005, angle=10, color='black', zorder=4)
    ax.add_patch(glosnik)
else:  # Ksiazka
    # Grzbiet ksiazki
    prezent = patches.Rectangle((0.65, 0.15), 0.15, 0.22, angle=5, color=kolor_prezentu, zorder=2)
    ax.add_patch(prezent)
    # Strony z boku
    strony = patches.Rectangle((0.67, 0.16), 0.12, 0.20, angle=5, color='#fffdf0', zorder=3)
    ax.add_patch(strony)
    # Paski udajace tekst
    ax.plot([0.69, 0.77], [0.30, 0.31], color='#4a4a4a', linewidth=2, zorder=4)
    ax.plot([0.69, 0.75], [0.26, 0.27], color='#4a4a4a', linewidth=2, zorder=4)
    ax.plot([0.69, 0.76], [0.22, 0.23], color='#4a4a4a', linewidth=2, zorder=4)

# Pozycjonowanie Mikolaja
mikolaj_x = 0.5
mikolaj_y = 0.3

# Nogi
but_lewy = patches.Rectangle((0.38, 0.02), 0.08, 0.06, color='black', zorder=2)
noga_lewa = patches.Rectangle((0.39, 0.08), 0.06, 0.12, color='#d90429', zorder=2)
ax.add_patch(but_lewy)
ax.add_patch(noga_lewa)

but_prawy = patches.Rectangle((0.54, 0.02), 0.08, 0.06, color='black', zorder=2)
noga_prawa = patches.Rectangle((0.55, 0.08), 0.06, 0.12, color='#d90429', zorder=2)
ax.add_patch(but_prawy)
ax.add_patch(noga_prawa)

# Czerwony stroj (Korpus)
korpus = patches.Polygon([[0.30, 0.18], [0.70, 0.18], [0.60, 0.48], [0.40, 0.48]], color='#d90429', zorder=2)
ax.add_patch(korpus)

# Pas Mikolaja
pas = patches.Rectangle((0.34, 0.26), 0.32, 0.05, color='black', zorder=3)
ax.add_patch(pas)
klamra = patches.Rectangle((0.46, 0.24), 0.08, 0.09, edgecolor='#ffd700', facecolor='none', linewidth=4, zorder=4)
ax.add_patch(klamra)

# Rece
reka_lewa = patches.Polygon([[0.35, 0.38], [0.25, 0.28], [0.29, 0.25], [0.38, 0.34]], color='#d90429', zorder=3)
rekawica_lewa = patches.Circle((0.26, 0.26), 0.03, color='#2a9d8f', zorder=4)
ax.add_patch(reka_lewa)
ax.add_patch(rekawica_lewa)

reka_prawa = patches.Polygon([[0.65, 0.38], [0.75, 0.45], [0.72, 0.49], [0.62, 0.42]], color='#d90429', zorder=3)
rekawica_prawa = patches.Circle((0.74, 0.47), 0.03, color='#2a9d8f', zorder=4)
ax.add_patch(reka_prawa)
ax.add_patch(rekawica_prawa)

# Broda i wlosy
wlosy_lewe = patches.Circle((mikolaj_x - 0.08, mikolaj_y + 0.21), 0.04, color='#f8f9fa', zorder=3)
wlosy_prawe = patches.Circle((mikolaj_x + 0.08, mikolaj_y + 0.21), 0.04, color='#f8f9fa', zorder=3)
ax.add_patch(wlosy_lewe)
ax.add_patch(wlosy_prawe)

broda = patches.Wedge((mikolaj_x, mikolaj_y + 0.21), 0.14, 180, 360, color='#f8f9fa', zorder=3)
ax.add_patch(broda)

# Twarz (z dynamicznym kolorem skory)
twarz = patches.Circle((mikolaj_x, mikolaj_y + 0.21), 0.09, color=kolor_skory, zorder=4)
ax.add_patch(twarz)

# Oczy i nos
oko_lewe = patches.Circle((mikolaj_x - 0.03, mikolaj_y + 0.23), 0.01, color='black', zorder=5)
oko_prawe = patches.Circle((mikolaj_x + 0.03, mikolaj_y + 0.23), 0.01, color='black', zorder=5)
nos = patches.Circle((mikolaj_x, mikolaj_y + 0.20), 0.015, color='#e05a47', zorder=5)
ax.add_patch(oko_lewe)
ax.add_patch(oko_prawe)
ax.add_patch(nos)

# Policzki
policzek_lewy = patches.Circle((mikolaj_x - 0.05, mikolaj_y + 0.19), 0.012, color='#ffb3c1', alpha=0.6, zorder=5)
policzek_prawy = patches.Circle((mikolaj_x + 0.05, mikolaj_y + 0.19), 0.012, color='#ffb3c1', alpha=0.6, zorder=5)
ax.add_patch(policzek_lewy)
ax.add_patch(policzek_prawy)

# Wasy
was_lewy = patches.Wedge((mikolaj_x - 0.02, mikolaj_y + 0.17), 0.035, 160, 340, color='white', zorder=5)
was_prawy = patches.Wedge((mikolaj_x + 0.02, mikolaj_y + 0.17), 0.035, 200, 380, color='white', zorder=5)
ax.add_patch(was_lewy)
ax.add_patch(was_prawy)

# Czapka i futerko
czapka = patches.Polygon([[0.41, mikolaj_y + 0.27], [0.59, mikolaj_y + 0.27], [0.5, mikolaj_y + 0.45]], color='#d90429', zorder=5)
ax.add_patch(czapka)

futerko = patches.Rectangle((0.40, mikolaj_y + 0.26), 0.20, 0.03, color='#f8f9fa', zorder=6)
ax.add_patch(futerko)

pompon = patches.Circle((0.5, mikolaj_y + 0.46), 0.025, color='#f8f9fa', zorder=6)
ax.add_patch(pompon)

# Wylaczenie osi
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis('off')

# Wyswietlanie rysunku w Streamlit
st.pyplot(fig)

# 4. SPERSONALIZOWANE ZYCZENIA
html_template = \'\'\'
<div style="text-align: center; background-color: rgba(255, 255, 255, 0.1); padding: 20px; border-radius: 10px;">
    <h2>Wesolych Swiat, {imie}! {emoji_tree}</h2>
    <p style="font-size: 1.2em;">Niech ten swiateczny czas przyniesie Ci mnostwo radosci, ciepla i wymarzonych prezentow od Swietego Mikolaja!</p>
</div>
\'\'\'
st.markdown(html_template.format(imie=imie, emoji_tree=emoji_tree), unsafe_allow_html=True)
"""

with open("app.py", "w", encoding="utf-8") as f:
    f.write(app_code)

requirements = """streamlit
matplotlib
numpy
"""

with open("requirements.txt", "w", encoding="utf-8") as f:
    f.write(requirements)

print("Pliki app.py oraz requirements.txt zostaly wygenerowane pomyslnie!")
