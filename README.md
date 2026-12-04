# Programmēšanas kursa projekti

## Iesniegtie darbi

Atjaunots 2026-12-03 17:06. **X** — darba faili ir repozitorijā, **–** — nav iesniegts,
tukšs lauks — darbs vēl nav uzdots.
Tabula rāda tikai to, vai darbs ir iesniegts, nevis tā vērtējumu.
Piezīmēs zem tabulas norādīti arī liekie faili un tas, kas vēl jāizlabo.

| Students | Game of Life | Labirints | Tic-Tac-Toe | Blackjack | IMDB | Ceļa zīmes | Čūska |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| [Martins Vaivods](https://github.com/meridian2016) | – ¹ | X ² | – | X | – | – |  |
| [Pēteris Puniņš](https://github.com/pteris-biz) | – | X ³ | X | X | – | – |  |
| [Pauls Niklavs](https://github.com/EgyptPhantom) | – | X | X | X | – | – |  |
| [Nikita Kotovs](https://github.com/Barmennk) | – | X | X ⁴ | X | – | – |  |
| [Ervīns Zalva](https://github.com/erviins64) | – | – | X | X | – | – |  |
| [Kristers Kalniņš](https://github.com/kristersk25) | – | X | X | X ⁵ | – | – |  |
| [Gundars Vaivads](https://github.com/Guncha361) | – | X | X ⁶ | X | – | – |  |
| [Enrijs](https://github.com/EnrijsS) | – | X | – | – | – | – |  |
| [Emīls Aivars](https://github.com/emilsaivars-web) | – | – | – | – | – | – |  |
| [Sabīne](https://github.com/sabinjev) | – | X | X | X | – | – |  |
| [Valters Kudiņš](https://github.com/vafuks) | – | X | – | – | – | – |  |
| [Darja Lipatova](https://github.com/DarjaLipatova) | – | – | – | – | – | – |  |

¹ Mapē `life/Martins/` nav Game of Life programmas. Liekie faili: `IDEJAS.md` un `blackjack.py` (cita versija nekā `blackjack/martins/bot.py`; jāatstāj viena).

² Darbs ir `pacman.py`. Lieks fails: `solve_maze.py`, identisks Gundara failam.

³ Darbs ir `maze_game.py` un `maze_game_25x41.py`. Liekie faili mapē `maze/Peteris/`: `kara-spele.py` (cita spēle), `pirmais.py` un `Untitled-1.py` (citi uzdevumi).

⁴ Liekie faili: mape `assets/` ar attēliem; bots tos neizmanto.

⁵ `play_gui.py` atkārto vecu turnīra kļūdu: ja pēc `SPLIT` pirmajā rokā ir 21, aizveras arī otrā. Turnīrs ir izlabots, tāpēc jāizlabo arī šeit.

⁶ Bots ir failā `Gundars.py`, tāpēc turnīrs to neatrod. Jāpārsauc par `bot.py` (un jāizlabo imports failā `gui_gundars.py`). Lieks fails: `Knight_bot_learning.json`, ko bots izveido pats.

Ja tavs darbs ir gatavs, bet tabulā nav atzīmēts, iesūti to ar Pull Request.

## Darbi

- **Game of Life** — Konveja šūnu simulācija ar grafisko saskarni un paša izdomātiem papildinājumiem. [Noteikumi](life/RULES.md) · [Apraksts](life/README.md)
- **Labirints** — programma, kas nolasa labirintu no teksta faila, atrod un parāda ceļu no sākuma līdz mērķim. [Noteikumi](maze/RULES.md) · [Apraksts](maze/README.md)
- **Tic-Tac-Toe** — bots 15 × 15 laukumam: uzvar 5 simboli pēc kārtas, atklātne Swap2. [Noteikumi](tic-tac-toe/RULES.md) · [Apraksts](tic-tac-toe/README.md)
- **Blackjack** — bots, kas izvēlas likmi un gājienus un sacenšas turnīrā ar citiem botiem. [Noteikumi](blackjack/RULES.md) · [Apraksts](blackjack/README.md)
- **IMDB** — modelis, kas pēc filmas atsauksmes teksta nosaka, vai tā ir pozitīva vai negatīva. [Noteikumi](imdb/RULES.md) · [Apraksts](imdb/README.md)
- **Ceļa zīmes** — neironu tīkls, kas attēlā atpazīst vienu no 43 ceļa zīmju klasēm. [Noteikumi](signs/RULES.md) · [Apraksts](signs/README.md)
- **Čūska** — čūska, kas spēlē pati un mācās no atalgojuma (Q-learning) kartēs ar sienām. [Noteikumi](snake/RULES.md) · [Apraksts](snake/README.md)
