# Programmēšanas kursa projekti

## Iesniegtie darbi

Atjaunots 2026-12-04 12:03. **X** — darba faili ir repozitorijā, **–** — nav iesniegts,
tukšs lauks — darbs vēl nav uzdots.
**\*** — mapē ir arī papildu faili par to pašu tēmu (piemēram, grafiskā saskarne vai cits risinātājs). Tie drīkst būt;
piezīmē rakstīts, kas tie ir.
Tabula rāda tikai to, vai darbs ir iesniegts, nevis tā vērtējumu.
Piezīmēs zem tabulas norādīts arī tas, kas vēl jāizlabo, un faili, kas nepieder pie šī darba (cits projekts vai cits uzdevums).

| Students | Game of Life | Labirints | Tic-Tac-Toe | Blackjack | IMDB | Ceļa zīmes | Čūska |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| [Martins Vaivods](https://github.com/meridian2016) | – ¹ | X\* ² | X\* ³ | X | – | – |  |
| [Pēteris Puniņš](https://github.com/pteris-biz) | – | X\* ⁴ | X\* ⁵ | X\* ⁶ | X ⁷ | – | – ⁸ |
| [Pauls Niklavs](https://github.com/EgyptPhantom) | – | X | X\* ⁹ | X | – | – |  |
| [Nikita Kotovs](https://github.com/Barmennk) | – | X\* ¹⁰ | X\* ¹¹ | X | – | – |  |
| [Ervīns Zalva](https://github.com/erviins64) | – | – | X | X | – | – |  |
| [Kristers Kalniņš](https://github.com/kristersk25) | – | X | X\* ¹² | X\* ¹³ | – | – |  |
| [Gundars Vaivads](https://github.com/Guncha361) | – | X | X\* ¹⁴ | X | – | – |  |
| [Enrijs](https://github.com/EnrijsS) | – | X | – | – | – | – |  |
| [Emīls Aivars](https://github.com/emilsaivars-web) | – | – | – | – | – | – |  |
| [Sabīne](https://github.com/sabinjev) | – | X\* ¹⁵ | X | X | – | – |  |
| [Valters Kudiņš](https://github.com/vafuks) | – | X | – | – | X ¹⁶ | – |  |
| [Darja Lipatova](https://github.com/DarjaLipatova) | X ¹⁷ | – | – | – | – | – |  |
| [Arturs](https://github.com/Abols1234) | X | X\* ¹⁸ | – | – | X | – |  |
| [Daniels](https://github.com/danielsdambis22) | X | X | – | – | – | – |  |

¹ Mapē `life/Martins/` nav Game of Life programmas, ir tikai `IDEJAS.md` (ieteikumi autoram). Lieks fails: `blackjack.py` (cita versija nekā `blackjack/martins/bot.py`; jāatstāj viena).

² Darbs ir `pacman.py`. Papildus: `solve_maze.py` — labirinta risinātājs; tieši tāds pats kā `maze/Gundars/solve_maze.py`.

³ Papildus: `gui.py` — grafiskā saskarne spēlei ar botu.

⁴ Darbs ir `maze_game.py`. Papildus: `maze_game_25x41.py` — versija 25 × 41 labirintam. Liekie faili: `kara-spele.py` (cita spēle), `pirmais.py` un `Untitled-1.py` (citi uzdevumi).

⁵ Papildus: `gui.py` — grafiskā saskarne; mape `v2_izstrade/` — bota izstrāde (iepriekšējās versijas, arēna botu salīdzināšanai, testu rezultāti, darba piezīmes).

⁶ Papildus: mape `izstrade/` — stratēģijas simulācija, parametru pielāgošana un darba piezīmes.

⁷ Faili ir ielikti tieši mapē `imdb/` (`baseline.py`, `experiments.py`, `report.py`, `results.json`, `report/`). Jāpārvieto uz `imdb/peteris_punins/` un ceļam `sys.path` jāpievieno mape `imdb`, lai strādātu `load_data` imports.

⁸ Iesniegts tikai `agent.py`. Trūkst `q_table.json` (bez tās čūska vienmēr iet taisni), `train.py`, `live.py`, `karte.txt`, `README.md` un `report/`.

⁹ Papildus: `gui.py` un `game_engine.py` — grafiskā saskarne un spēles dzinējs tai.

¹⁰ Darbs ir `maze_visualizer.py`. Papildus: `solve_maze.py` — risinātājs komandrindā; `test_maze_visualizer.py` — testi.

¹¹ Papildus: mape `assets/` ar diviem attēliem; bots tos neizmanto.

¹² Papildus: `gui.py` — grafiskā saskarne.

¹³ Papildus: `play_gui.py` — grafiskā saskarne. Tā atkārto vecu turnīra kļūdu: ja pēc `SPLIT` pirmajā rokā ir 21, aizveras arī otrā. Turnīrs ir izlabots, tāpēc jāizlabo arī šeit.

¹⁴ Bots ir failā `Gundars.py`, tāpēc turnīrs to neatrod. Jāpārsauc par `bot.py` (un jāizlabo imports failā `gui_gundars.py`). Papildus: `gui_gundars.py` — grafiskā saskarne; `Knight_bot_learning.json` — dati, ko bots savāc par pretiniekiem.

¹⁵ Divas programmas: `sabine_15x25.py` un `sabine_25x41.py` — katra savam labirintam.

¹⁶ Darbs ir mapē `Valters K/` repozitorija saknē. Jāpārvieto uz `imdb/valters_kudins/` (un jāizlabo ceļš uz `load_data.py`). Liekie faili tajā pašā mapē: `maze_15x25.txt` un `maze_25x41.txt` (labirinta kartes).

¹⁷ Darbs ir mapē `uzdevumi/life/darja_ļipatova/`. Jāpārvieto uz `life/darja_lipatova/`.

¹⁸ Papildus: `salidzinajums.md` — meklēšanas algoritmu salīdzinājums.

Ja tavs darbs ir gatavs, bet tabulā nav atzīmēts, iesūti to ar Pull Request.

## Darbi

- **Game of Life** — Konveja šūnu simulācija ar grafisko saskarni un paša izdomātiem papildinājumiem. [Noteikumi](life/RULES.md) · [Apraksts](life/README.md)
- **Labirints** — programma, kas nolasa labirintu no teksta faila, atrod un parāda ceļu no sākuma līdz mērķim. [Noteikumi](maze/RULES.md) · [Apraksts](maze/README.md)
- **Tic-Tac-Toe** — bots 15 × 15 laukumam: uzvar 5 simboli pēc kārtas, atklātne Swap2. [Noteikumi](tic-tac-toe/RULES.md) · [Apraksts](tic-tac-toe/README.md)
- **Blackjack** — bots, kas izvēlas likmi un gājienus un sacenšas turnīrā ar citiem botiem. [Noteikumi](blackjack/RULES.md) · [Apraksts](blackjack/README.md)
- **IMDB** — modelis, kas pēc filmas atsauksmes teksta nosaka, vai tā ir pozitīva vai negatīva. [Noteikumi](imdb/RULES.md) · [Apraksts](imdb/README.md)
- **Ceļa zīmes** — neironu tīkls, kas attēlā atpazīst vienu no 43 ceļa zīmju klasēm. [Noteikumi](signs/RULES.md) · [Apraksts](signs/README.md)
- **Čūska** — čūska, kas spēlē pati un mācās no atalgojuma (Q-learning) kartēs ar sienām. [Noteikumi](snake/RULES.md) · [Apraksts](snake/README.md)
