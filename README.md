# Programmēšanas kursa projekti

## Iesniegtie darbi

Atjaunots 2026-12-04 13:41. **X** — darba faili ir repozitorijā, **–** — nav iesniegts,
tukšs lauks — darbs vēl nav uzdots.
Tabula rāda tikai to, vai darbs ir iesniegts, nevis tā vērtējumu.
Piezīmēs zem tabulas norādīts, kas vēl jāizlabo, un faili, kas nepieder pie šī darba (cits projekts vai cits uzdevums).

| Students | Game of Life | Labirints | Tic-Tac-Toe | Blackjack | IMDB | Ceļa zīmes | Čūska |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| [Martins Vaivods](https://github.com/meridian2016) | – ¹ | X | X | X | X ² | – |  |
| [Pēteris Puniņš](https://github.com/pteris-biz) | – | X ³ | X | X | X | X | X |
| [Pauls Niklavs](https://github.com/EgyptPhantom) | – | X | X | X | X | – | X |
| [Nikita Kotovs](https://github.com/Barmennk) | – | X | X | X | – | – |  |
| [Ervīns Zalva](https://github.com/erviins64) | – | – | X | X | – | – |  |
| [Kristers Kalniņš](https://github.com/kristersk25) | X | X | X | X | X | X | X |
| [Gundars Vaivads](https://github.com/Guncha361) | – | X | X ⁴ | X | X | – |  |
| [Enrijs](https://github.com/EnrijsS) | X | X | – | – | – | – |  |
| [Emīls Aivars](https://github.com/emilsaivars-web) | – | – | – | – | – | – |  |
| [Sabīne](https://github.com/sabinjev) | – | X | X | X | – | – |  |
| [Valters Kudiņš](https://github.com/vafuks) | – | X | – | – | X | X |  |
| [Darja Lipatova](https://github.com/DarjaLipatova) | X ⁵ | X ⁶ | – | – | – | – |  |
| [Arturs](https://github.com/Abols1234) | X | X | X | X | X | – | X |
| [Daniels](https://github.com/danielsdambis22) | X | X | X | X | X | – |  |
| [Eduards Smilga](https://github.com/smilgaeduards10-dot) | X | X | X | X | – | – |  |

¹ Mapē `life/Martins/` nav Game of Life programmas. Lieks fails: `blackjack.py` (cita versija nekā `blackjack/martins/bot.py`; jāatstāj viena).

² Atskaite ir ierakstīta arī ārpus savas mapes: `imdb/report/report.html` jāizdzēš. Mapē `imdb/Martins_Vaivods/` lieki ir `RULES.md` un `load_data.py` (kopijas no `imdb/`).

³ Liekie faili mapē `maze/Peteris/`: `kara-spele.py` (cita spēle), `pirmais.py` un `Untitled-1.py` (citi uzdevumi).

⁴ Bots ir failā `Gundars.py`, tāpēc turnīrs to neatrod. Jāpārsauc par `bot.py`.

⁵ Divas nedaudz atšķirīgas versijas: `life/game_of_life.py` un `uzdevumi/life/darja_ļipatova/game_of_life.py`. Jāatstāj viena, mapē `life/darja_lipatova/`.

⁶ Darbs ir fails `maze/Darja` bez paplašinājuma. Jāpārvieto uz `maze/darja_lipatova/` un jāpārsauc par `.py` failu.

Ja tavs darbs ir gatavs, bet tabulā nav atzīmēts, iesūti to ar Pull Request.

## Darbi

- **Game of Life** — Konveja šūnu simulācija ar grafisko saskarni un paša izdomātiem papildinājumiem. [Noteikumi](life/RULES.md) · [Apraksts](life/README.md)
- **Labirints** — programma, kas nolasa labirintu no teksta faila, atrod un parāda ceļu no sākuma līdz mērķim. [Noteikumi](maze/RULES.md) · [Apraksts](maze/README.md)
- **Tic-Tac-Toe** — bots 15 × 15 laukumam: uzvar 5 simboli pēc kārtas, atklātne Swap2. [Noteikumi](tic-tac-toe/RULES.md) · [Apraksts](tic-tac-toe/README.md)
- **Blackjack** — bots, kas izvēlas likmi un gājienus un sacenšas turnīrā ar citiem botiem. [Noteikumi](blackjack/RULES.md) · [Apraksts](blackjack/README.md)
- **IMDB** — modelis, kas pēc filmas atsauksmes teksta nosaka, vai tā ir pozitīva vai negatīva. [Noteikumi](imdb/RULES.md) · [Apraksts](imdb/README.md)
- **Ceļa zīmes** — neironu tīkls, kas attēlā atpazīst vienu no 43 ceļa zīmju klasēm. [Noteikumi](signs/RULES.md) · [Apraksts](signs/README.md)
- **Čūska** — čūska, kas spēlē pati un mācās no atalgojuma (Q-learning) kartēs ar sienām. [Noteikumi](snake/RULES.md) · [Apraksts](snake/README.md)
