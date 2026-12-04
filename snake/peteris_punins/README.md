# Čūska, kas mācās: Pēteris Puniņš

Čūska sāk ar **tukšu Q tabulu** un spēlē nejauši. Visu, ko tā prot, tā iemācās no atalgojuma (+10 ābols, −10 nāve,
−0,01 solis) ar Q-learning. Aģentā nav ceļa meklēšanas (BFS, A*) un nav ar roku rakstītu noteikumu, kur iet:
`agent.py` tikai pārvērš laukumu stāvoklī un paskatās Q tabulā, kurš gājiens tur treniņā deva visvairāk.

Atskaite ar visiem grafikiem: **[report/report.html](report/report.html)**

## Rezultāts

Turnīrs (`python tournament.py`, 20 spēles katrā kartē, sēklas 42–61):

| Aģents | karte_1 | karte_2 | karte_3 | Vidēji |
|---|---:|---:|---:|---:|
| Nejaušais | 0,0 | 0,1 | 0,0 | 0,0 |
| Neapmācīta Q tabula (tās pašas pazīmes, 0 spēļu) | 0,15 | 0,15 | 0,15 | 0,15 |
| Bāze: `basic_features`, karte_1 (E1) | 19,9 | 7,5 | 1,7 | 9,7 |
| **Labākais (E10)** | **51,8** | **49,5** | **42,5** | **47,9** |

Pārnese uz savu karti `karte.txt` (20×14, nav trenēta): bāze 3,6 → labākais **24,4** ābolu.

## Faili

| Fails | Ko dara |
|---|---|
| `agent.py` | Turnīra aģents: `AGENT_NAME`, `act(view)`. Pazīmju funkcijas. Tabulu ielādē no `q_table.json` pirmajā gājienā |
| `train.py` | Q-learning kodols un pilnais treniņš (~45 s), saglabā `q_table.json` |
| `live.py` | Animēta mācīšanās (tkinter): laukums, līkne, ε, labākais, ātrums, kartes izvēle |
| `report.py` | Visi eksperimenti (paralēli, ~1,5 min) un `report/report.html` ar attēliem |
| `karte.txt` | Sava karte pārnesei |
| `q_table.json` | Iemācītā tabula (1259 stāvokļi × 3 gājieni) |

```
python live.py      # skaties, kā mācās (Turbo: viss treniņš ~1–2 min)
python train.py     # pilnais treniņš -> q_table.json
python report.py    # eksperimenti -> report/report.html
```

Vajag: Python 3.10+, `numpy`, `matplotlib`, `Pillow` (tikai `report.py`). `agent.py`, `train.py` un `live.py`
izmanto tikai standarta bibliotēku.

## Kā čūska mācās

1. **Stāvoklis** = pazīmes no `view` (`agent.py`, `features_blocked`), 11 skaitļi:
   - attālums līdz šķērslim taisni / pa labi / pa kreisi: 1, 2 vai 3+;
   - 3 strupceļa biti: vai pēc gājiena čūska nonāk kabatā, kurā ir mazāk brīvu šūnu nekā tās garums;
   - ābola puse pret čūskas skatu: priekšā/aizmugurē, pa labi/pa kreisi;
   - 2 biti: vai taisnā līnijā ābola virzienā ir siena vai ķermenis.

   Pazīmes tikai apraksta situāciju, gājienu tās neizvēlas. Neapmācīta tabula ar tām pašām pazīmēm apēd 0,15 ābolus.
2. **Izvēle:** ar varbūtību ε nejaušs gājiens, citādi `argmax Q(s, a)`. Turnīrā ε = 0.
3. **Atjaunošana:** `Q(s,a) ← Q(s,a) + α·(r + γ·max Q(s',a') − Q(s,a))`, spēles beigās bez `γ·max` locekļa.
4. **Labākā iestatījumi:** α 0,1 → 0,01, γ = 0,9, ε 1 → 0,01 pirmajās 60% spēļu, 6000 spēles pa kārtai trijās
   kartēs. Ik pēc 250 spēlēm tabulu pārbauda uz validācijas sēklām 500–509 un patur labāko (agrā apstāšanās).
5. **Sēklas:** visur `seed=42` (aģenta nejaušība). Treniņa spēles: env sēklas no 1000, validācija: 500–509.
   Turnīra sēklas 42–61 tikai vērtēšanai.

## Eksperimenti

Vidēji āboli 20 turnīra spēlēs katrā kartē (ε = 0). "Sava" ir pārnese, tur netrenēja neviens.

| # | Kas mainīts | Pazīmes | Kartes | Spēles | Stāvokļi | karte_1 | karte_2 | karte_3 | sava | Vid. 3 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| E1 | Bāze: `basic_features`, karte_1, ε = 0,1 | basic | 1 | 2000 | 252 | 19,9 | 7,5 | 1,7 | 3,6 | 9,7 |
| E2 | ε 1 → 0,01 | basic | 1 | 2000 | 254 | 20,4 | 5,8 | 5,5 | 3,2 | 10,6 |
| E3 | Briesmas + ābola puse pret skatu | relative | 1 | 2000 | 64 | 25,1 | 20,9 | 7,4 | 2,0 | 17,8 |
| E4 | Attālums līdz šķērslim + strupceļi | full | 1 | 2000 | 683 | 44,6 | 22,9 | 4,0 | 4,2 | 23,9 |
| E5 | Treniņš 3 kartēs | full | 3 | 3000 | 700 | 42,4 | 44,0 | 14,4 | 21,2 | 33,6 |
| E6 | + "aizšķērsots ābols" | blocked | 3 | 3000 | 1128 | 40,8 | 34,9 | 18,9 | 5,8 | 31,5 |
| E7 | + cits atalgojums treniņā (±0,1 par tuvošanos ābolam) | blocked | 3 | 3000 | 1096 | 37,1 | 34,4 | 14,9 | 12,3 | 28,8 |
| E8 | E10 treniņš bez "aizšķērsots ābols" | full | 3 | 6000 | 554 | 35,2 | 24,4 | 18,9 | 6,4 | 26,2 |
| E9 | E10 ar γ = 0,95 | blocked | 3 | 6000 | 1074 | 42,9 | 39,6 | 30,9 | 18,4 | 37,8 |
| **E10** | **E6 + α 0,1 → 0,01, 6000 spēles, kontrolpunkti** | blocked | 3 | 6000 | 1259 | **51,8** | **49,5** | **42,5** | **24,4** | **47,9** |

## Secinājumi

- **Kāpēc bāze krītas sienu kartēs** (karte_1 19,9 → karte_2 7,5 → karte_3 1,7). `basic_features` redz tikai
  1 šūnu uz priekšu un ābola pusi, tāpēc stāvoklis "ābols pa labi" izskatās vienādi, vai pa vidu ir siena vai ne.
  Tabula abos gadījumos iesaka iet uz ābolu, un aiz sienas tas noved cilpā: kartē karte_2 70% un kartē karte_3
  86% spēļu bāze nomirst no riņķošanas (atskaites 4. attēls). Pazīmēs ir arī absolūtais virziens, tāpēc vienā
  kartes vietā iemācītais neder citā.
- **Kas palīdzēja:** relatīvās pazīmes (E3), attālums un strupceļi (E4), treniņš visās kartēs (E5). Pazīmei
  "aizšķērsots ābols" vajag ilgāku treniņu: pie 3000 spēlēm (E6) tā vēl nepalīdz, bet ar to pašu ilgo treniņu bez
  tās (E8) ir 26,2, ar to (E10) 47,9.
- **Kas nepalīdzēja:** papildu atalgojums par tuvošanos ābolam (E7) un γ = 0,95 (E9).
- **Labākais aģents** visvairāk nomirst no sava ķermeņa (72–90% spēļu), tātad tad, kad jau ir garš. Riņķošana
  turnīra kartēs gandrīz pazūd (1–2%).
- **Pārnese:** savā kartē 24,4 ābolu, jo pazīmes ir relatīvas pret čūsku un nav atkarīgas no kartes izmēra. Tur
  70% spēļu beidzas ar riņķošanu ap garajām sienām: tādas situācijas treniņā bija retas.

## Atbildes aizstāvēšanai

1. **Formulas locekļi:** `Q(s,a)` ir pašreizējais novērtējums, cik labs ir gājiens `a` stāvoklī `s`. `r` ir tūlītējais
   atalgojums. `γ·max Q(s',a')` ir labākais, ko var sagaidīt no nākamā stāvokļa: γ nosaka, cik svarīga ir
   nākotne. Iekavās ir kļūda starp jauno un veco novērtējumu. α nosaka, cik lielu daļu no šīs kļūdas izlabo.
2. **ε = 0 visu laiku:** čūska izmēģina tikai to, kas jau šķiet labākais (sākumā visi Q = 0, tātad vienmēr taisni),
   un neatrod labākus gājienus. **ε = 1 visu laiku:** tabula gan mācās, bet čūska spēlē nejauši un rezultāts ir kā
   nejaušajam (0,0).
3. **Kāpēc bāze sliktāka ar sienām:** skat. secinājumus: stāvoklis neatšķir "ceļš brīvs" no "starp mani un ābolu
   ir siena", tāpēc vienam stāvoklim vajag divas dažādas darbības.
4. **Viss laukums kā stāvoklis:** 14×14 laukumam ar čūskas un ābola novietojumu ir astronomiski daudz stāvokļu.
   Tabula nekad netiktu aizpildīta, katrs stāvoklis būtu redzēts ~0 reižu, un zināšanas nepārnestos uz līdzīgām
   situācijām. Tad vajag aproksimāciju (neironu tīklu, DQN).
5. **Atšķirība no BFS:** BFS katrā gājienā izrēķina ceļu līdz ābolam pēc zināmiem noteikumiem, tam nav jāmācās. Q-
   learning čūska ceļu nerēķina: tā atceras, kurš gājiens līdzīgā situācijā agrāk deva vairāk atalgojuma, un var
   kļūdīties situācijās, kuras nav redzējusi.

**Piezīme par strupceļa pazīmi:** to aprēķina, saskaitot brīvās šūnas aiz nākamā gājiena, bet ne vairāk kā čūskas
garums. Tā ir RULES.md 5.4 ieteiktā pazīme "vai aiz stūra ir strupceļš". Tā nemeklē ceļu un neizvēlas gājienu, tikai
dod Q tabulai 1 bitu par katru virzienu.
