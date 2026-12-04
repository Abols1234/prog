# Tic-tac-toe (Gomoku) bota v2 izstrāde — darba piezīmes

Pēdējoreiz atjaunots: 2026-11-27. Darbs **apturēts pēc lietotāja lūguma**, nav pabeigts.

## Uzdevums
Uztaisīt stiprāku botu nekā `../bot.py` (vecais bots), kuru nevarētu uzveikt. Jāpieņem,
ka kursa biedri ir pētījuši veco botu un izmantojuši tā vājības. Kristersa botā
(`../../kristers_kalnins/bot.py`) ir komentārs: atklātne pret Peteri uzvarēja "4 no 4".

**`../bot.py` (turnīrā lietotais fails) vēl NAV mainīts.** Jaunais bots ir `v2.py` šajā mapē.

## Atrastie caurumi vecajā botā
1. Nav piespiedu uzvaru meklēšanas (VCF — tikai četrinieki, VCT — četrinieki + atvērti trijnieki).
2. Neizmet gājienus, pēc kuriem pretiniekam ir piespiedu uzvara.
3. Novērtējums neņem vērā, kuram ir gājiens (iniciatīva).
4. Pilnīgi deterministisks, ar fiksētu atklātni, tātad partiju var iepriekš sagatavot.
5. Nav transpozīciju tabulas. Swap2 nekad neizmanto PLACE_TWO, un krāsas izvēle ir `v >= 0`.
6. Sīkums: docstring raksta "88 līnijas", bet patiesībā to ir 72.

## Kas ir v2.py
- Tie paši figūru/līniju keši (no vecā bota) + `hot` līniju kopa + Zobrist hash.
- VCF/VCT meklēšana (`forced`), kas kešo uzvaras (`_WINM`) un neveiksmes (`_FAIL`).
- `threat_cells`: ja pretiniekam draud piespiedu uzvara, kandidātiem pievieno visas tās virknes rūtiņas.
- Saknē izmet gājienus, pēc kuriem pretiniekam ir VCF, pēc tam VCT.
- PVS alfa-beta + TT + killer gājieni + iteratīvā padziļināšana.
- Iniciatīva lapās: `T_THREE, T_FOUR, T_DEFEND`.
- **GC labojums**: `_think_safe` izslēdz `gc` domāšanas laikā. Lielo kešu dēļ GC pauzes bija 20–50 ms, kas izraisīja 1 s limita risku.
- Laika pārbaude katrā alfa-beta mezglā un ik pēc 8 VCF mezgliem.
- Parametri ir konstantes: `TIME_BUDGET=0.75`, `BEAM_HI/LO=11/8`, `ROOT_BEAM=18`, laika daļas `F_VCF..F_FILT2`.
- Swap2: `OPENINGS` (pagaidām viena) + nejauša simetrija; respond un final_choice ir `_o_value > OPENING_BIAS`.

## Rīki (šajā mapē)
- `arena.py` — īsti turnīra noteikumi (`tournament.play_match`, ar Swap2), saglabā gājienus JSON.
  `PYTHONIOENCODING=utf-8 python arena.py v2 kristers,test4,test1,nikita,test3,pauls,test2,peteris_old 1 6 out.json`
  (bota nosaukums = fails šajā mapē vai atslēga `BOTS` vārdnīcā.)
- `suite.py` — tīra spēka mērījums: N fiksētas atklātnes × abas krāsas, bez Swap2.
  `PYTHONIOENCODING=utf-8 python suite.py v2 kristers 24 5`
- Viena spēle aizņem ~10–50 s. Nedarbini vairāk par ~10 paralēliem procesiem (12 kodoli), citādi laika limits kļūst negodīgs.

## Rezultāti līdz šim
| Tests | Rezultāts |
|---|---|
| Vecais bots pret visiem (arena, 2 spēles katram) | zaudē tikai Kristersam 0–2, pārējiem 12–0 |
| v2 pret veco botu (arena) | 2–0 |
| v2 pret Kristersu (arena, 6 spēles) | 5–1 (bet rezultātu stipri ietekmē troksnis) |
| v2 pret Kristersu (suite, 24 atklātnes × 2) | **31–17 (65%)**, ar X 22/24, ar O 9/24 |
| v2b (bez iniciatīvas novērtējuma) | 24–24 (50%), tātad iniciatīva palīdz |
| v2 pret Test4 (suite, 12 × 2) | 19–5 (79%) |
| v2c (mazāk laika VCF filtriem), v2d (plašāks stars 14/10) | **pārtraukti, nav rezultātu** |

## Svarīgi atklājumi
- **X uzvar lielākajā daļā partiju** (abi boti), tātad Swap2 krāsas izvēle ir izšķiroša.
- **Nejauša atklātnes simetrija neko nedod**: dzinēji ir simetriski, tāpēc spēlē to pašu partiju pagrieztu.
  Lai pretinieki nevarētu sagatavoties, vajag dažādas atklātņu formas un/vai nejaušu izvēli starp gandrīz vienādiem gājieniem.
- Kristersa atklātne `(6,6)X (7,7)O (8,8)X` ir slazds: O izskatās labi, tāpēc pretinieki izvēlas O, bet X ir stiprāks.
- Kristersa krāsas izvēle mainās atkarībā no CPU slodzes (laika atkarīgs dziļums).
- Sliktākais gājiena laiks 10 paralēlu procesu slodzē bija līdz 0,88 s ar budžetu 0,75. Pirms turnīra jāsamazina uz ~0,70–0,72 un jāpārbauda.

## Nākamie soļi
1. Palaist v2c un v2d suite pret Kristersu (variantu faili jāģenerē no jauna no v2.py, nomainot konstantes) un paturēt labāko.
2. Swap2:
   - respond: priekšroka X (O ņemt tikai tad, ja `_o_value` ir skaidri pozitīvs), slieksni noskaņot pēc suite datiem;
   - propose: atrast atklātnes, kurās pretinieku `swap2_respond` izvēlas O, bet X uzvar (pārbaudīt, ko katrs pretinieka bots izvēlas);
   - vairākas atklātņu formas pret sagatavošanos.
3. Nejauša izvēle starp gandrīz vienādiem saknes gājieniem (pret iepriekš sagatavotām partijām).
4. Ātrdarbība: `_set` un `threats` ir karstākās vietas (profils).
5. Samazināt `TIME_BUDGET`, pārkopēt v2 uz `../bot.py`, palaist pilnu arena pret visiem un pārbaudīt sliktāko laiku un `__main__` pašpārbaudi.
