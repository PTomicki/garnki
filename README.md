# Strona „Krystyna Czaplińska-Rybaczek — ceramika”: paczka do zakodowania

Ten folder zawiera projekt czterech podstron z płótna projektowego. Są tu źródła stron, zdjęcia, logo i opis systemu wizualnego. Wystarczą, żeby zbudować prawdziwą stronę w Claude Code albo innym narzędziu.

## Zawartość

| Folder / plik | Co to jest |
| --- | --- |
| `projekt/strona-glowna.dc.html` | Strona główna (wersja wybrana) |
| `projekt/o-mnie.dc.html` | O mnie, z karuzelą „Z mojej pracowni” |
| `projekt/galeria.dc.html` | Galeria z filtrami i pełnoekranowym podglądem zdjęć |
| `projekt/kontakt.dc.html` | Kontakt z formularzem (walidacja i stany wysyłki) |
| `projekt/tokens-system-wizualny.json` | Tokeny wcześniejszego systemu wizualnego. Kolory w stronach są nowsze, liczy się tabela niżej |
| `zdjecia/` | Wszystkie zdjęcia użyte w projekcie |
| `logo/logo-wstepne.svg` | Logo wstępne od klientki (znak + napis) |
| `logo/znak-wazon.svg` | Sam znak (wazon) |

## Ważne: format plików `.dc.html`

To nie jest gotowy, statyczny HTML. Pliki pochodzą z edytora projektów i używają jego składni:

- `{{nazwa}}` to wartość podstawiana z klasy JS na dole pliku (`renderVals()`);
- `<sc-for list="{{items}}" as="item">` to pętla, a `<sc-if value="{{cond}}">` to warunek;
- `<x-dc>`, `<helmet>` i `<script src="./support.js">` to elementy edytora.

Treść, układ (style inline), CSS w `<helmet>` i logika interakcji w klasie `Component` są kompletne. Trzeba je przenieść na zwykły HTML, CSS i JS albo na wybrany framework.

## Gotowe polecenie dla Claude Code

> W folderze `projekt/` są cztery projekty stron w formacie szablonów (`.dc.html`). Zbuduj z nich statyczną stronę internetową (HTML + CSS + niewielki JS, bez frameworka albo w Astro). Zachowaj dokładnie treści, układ, kolory, kroje pisma, odstępy i zachowanie responsywne (punkty przełamania z `@media` w `<helmet>`). Przenieś interakcje z klas `Component`: karuzele (strona główna i O mnie), filtry i pełnoekranowy podgląd w galerii (klawiatura i gesty), walidację i stany formularza kontaktowego. Wspólny nagłówek z logo i stopkę zrób jako jeden komponent dla wszystkich podstron. Zdjęcia są w `zdjecia/`, logo w `logo/`. Formularz podłącz do usługi wysyłki (np. Formspree albo własny endpoint) — teraz wysyłka jest tylko symulowana.

## System wizualny

**Siatka:** treść ma maksymalnie 1280 px szerokości (1440 px z marginesami po 80 px). Kolumn jest 12, z odstępem 32 px. Na telefonie marginesy mają 20–24 px.

**Kroje pisma (Google Fonts):** Newsreader w tytułach (wagi 300 i 400, także kursywa) i Work Sans w tekście (400 i 500).

**Kolory**

| Rola | Strona główna | Podstrony |
| --- | --- | --- |
| Tło | #FAF6EF | #FAF8F5 |
| Tekst główny | #3B2B22 | #393735 (nagłówki #493C35) |
| Tekst pomocniczy | #6B5748 | #6B5E56 |
| Sekcja „O mnie” (róż) | #F8ECE8 → #F3E1DC | #F6EAE7 → #F1E0DC |
| Sekcja „Kontakt” (błękit) | #E9F0F2 → #DEE8EC | #E7EFF2 → #DCE7EC |
| Stopka (beż) | — | #EDE4D9 → #E7DDD0 |
| Akcent z logo (ceglasty) | #9F4932 | — |
| Linie | #E4D9CB | rgba(73, 60, 53, 0.14) |

Strona główna i podstrony różnią się minimalnie w odcieniach. Przy kodowaniu warto je ujednolicić do jednej palety, najlepiej tej z podstron, i zostawić ceglasty akcent z logo.

**Detale:**
- przyciski mają promień 6 px; główny jest wypełniony ciemnym brązem, drugi ma tylko cienkie obramowanie;
- cienie są miękkie, np. `0 28px 56px -30px rgba(73,60,53,.30)`;
- delikatna faktura papieru to filtr SVG `feTurbulence` o bardzo niskiej intensywności.

## Interakcje i animacje

- **Nagłówek strony głównej** przykleja się do góry. Przy przewijaniu zwęża się, dostaje jasne, rozmyte tło, a znak logo się zmniejsza (CSS `animation-timeline: scroll()`).
- **Pas z fakturą gliny** pod nagłówkiem: zdjęcie po otwarciu powoli się oddala, a przy przewijaniu przesuwa wolniej niż strona. Teksty pojawiają się po kolei.
- **Karuzele** działają na przewijaniu z `scroll-snap`. Mają przyciski, licznik i pasek postępu, a także obsługę klawiatury i przesuwania palcem.
- **Galeria:** filtry kategorii, przybliżenie zdjęcia do skali 1.03 po najechaniu i pełnoekranowy podgląd z licznikiem, poprzednim/następnym zdjęciem, Esc i strzałkami oraz gestem przesunięcia.
- **Formularz kontaktowy** ma stany: najechanie, aktywne pole, błędy walidacji, wysyłanie i podziękowanie.
- Wszystkie animacje wyłączają się przy `prefers-reduced-motion`.

## Do uzupełnienia przed publikacją

- Teksty w nawiasach: `[Miasto]`, `[rok]`, `[numer telefonu]`, `[nazwa profilu]`, `[wiek]`, metryczki prac `[technika, materiał, rok]`.
- **Zdjęcie pani Krysi** na stronie głównej. Teraz jest tam puste miejsce (`data-picture-slot`).
- **Sekcja „Wystawy i konkursy”** na podstronie O mnie zawiera tylko szablon wpisów. Wpisz tam wyłącznie potwierdzone wydarzenia albo usuń sekcję.
- **Zdjęcia:** większość to zdjęcia przykładowe, prawdopodobnie ze stocku. Przed publikacją zamień je na własne zdjęcia prac i pracowni, bo trzeba też sprawdzić ich licencje. Prace w karuzeli na stronie głównej (patery, wazony, kubki, dzbanki, miseczki) to wycinki jednego zdjęcia półki z przykładowymi nazwami. Docelowo powinny to być zdjęcia pojedynczych prac.
- **Pas z fakturą gliny** (`zdjecia/kolo-dzwon.jpg`) też jest zdjęciem przykładowym.
- **Logo:** w projekcie napis jest złożony krojem Newsreader, a sam znak pochodzi z `logo/znak-wazon.svg`. Przyda się wersja logo z napisem zamienionym na krzywe w kroju Newsreader.
