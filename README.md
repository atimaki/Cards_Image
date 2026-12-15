# Játékkártyák osztályozása CNN-nel

A projekt célja 53 játékkártya-kategória felismerése PyTorch segítségével.
A megoldás a `cards.ipynb` notebookban található. A készítéshez nagy nyelvi
modellt (GitHub Copilot) használtam, pontosan a Fusion (Standard): GPT-6.1 Terra-t.

## Futtatás

Helyezd a `Dataset` könyvtárat a notebook mellé, és használj olyan
Python-környezetet, amely tartalmazza a `torch`, `torchvision`, `numpy`,
`pandas`, `matplotlib`, `seaborn`, `scikit-learn`, `opencv-python`, `pillow`,
`ipykernel` és Jupyter csomagokat. A cellákat sorban futtasd le, majd mentsd
el a notebookot a kimenetekkel együtt. Az első futtatáskor az ImageNet-súlyok
letöltéséhez internetkapcsolat kell; CPU-n a tanítás hosszú lehet.

Az adatok saját tanító-, validációs és tesztbontását használjuk. A modell
előtanított MobileNetV3-Small hálózatra épül, az új képi jellemző pedig a
vöröses képpontok aránya. A Datasetben található kész `.h5` modelleket nem
használjuk: nem ismert, milyen adatokon tanultak, ezért a teszt függetlensége
nem lenne igazolható.

## Következtetés

A mentett futtatásban a tesztpontosság 79,62%, a makró F1 0,7856 volt;
54 képet sorolt tévesen a modell. Ez nem éri el a pontozásban szereplő 0,85-ös
és 0,90-es F1-küszöböt. A legkisebb validációs veszteségű modellt a
finomhangolás 9. korszakában választottuk; a későbbi validációs veszteségek
és a tovább javuló tanítási eredmények túlilleszkedés lehetőségére utalnak.
A további javításhoz például nagyobb előtanított hálózat és további
finomhangolás vizsgálható, modellválasztásra továbbra is csak a validációs
adatokat használva.

A vizsgálat nem talált sérült vagy túl kicsi képet. Két bitazonos, de eltérő
címkéjű tanítóképet kizártunk; a megmaradt tanítókészlet 7622 képet tartalmaz.
A validációs és tesztkészlet osztályonként csak öt képből áll, ezért a mért
eredmények bizonytalansága számottevő. A bitazonos duplikátumok vizsgálata
nem zárja ki a közel azonos képekből eredő adatszivárgást.

### Újabb futtatás

A VS Code-ban végzett újabb futtatás tesztpontossága 81,89%, makró F1 értéke
0,8111 volt; a 265 tesztképből 48-at sorolt tévesen. A legkisebb validációs
veszteségű modell a finomhangolás 15. korszakából származott.
Ez a futtatás a két, eltérő címkéjű bitazonos tanítóképet még nem zárta ki:
7624 tanítóképet használt, ezért nem teljesen azonos feltételek mellett
született, mint a korábbi eredmény.

***
```text
██████╗  █████╗ ██████╗ ██████╗ ███████╗
██╔════╝ ██╔══██╗██╔══██╗██╔══██╗██╔════╝
██║      ███████║██████╔╝██║  ██║███████╗
██║      ██╔══██║██╔══██╗██║  ██║╚════██║
╚██████╗ ██║  ██║██║  ██║██████╔╝███████║
 ╚═════╝ ╚═╝  ╚═╝╚══╝  ╚═╝╚═════╝ ╚══════╝

CARD RECOGNITION EXPERIMENT // SECOND RUN
SESSION : SAVED IN cards_v2.ipynb
STATUS  : TRANSFER LEARNING PRESENT — NOT VALID FOR THE FINAL SUBMISSION
```
Az első próbálkozás (`cards.ipynb`) nem érte el a pontozásban szereplő 0,85-ös és 0,90-es F1-küszöböt, ezért a
feladatot a `Beadando.docx` szempontjai szerint **újra, nulláról** elkészítettem egy új notebookban. A `cards.ipynb` változatlan,
az új megoldás a **`cards_v2.ipynb`** fájlban van, a futtatás eredményeivel (kimeneteivel) együtt. A készítéshez nagy nyelvi
modellt használtam (GitHub Copilot, Claude Sonnet 5.5).

> [!WARNING]
> **A második futás eredménye technikailag erős, de a végleges beadandó feltételének nem felel meg.**
> A fő modell ImageNeten előtanított EfficientNet-B0 súlyokkal indult. A következő változatnak véletlen inicializációból kell tanulnia, előtanított törzs vagy külső modell nélkül.

## Terminálállapot

```text
SYSTEM.INPUT.CLASSES      53
SYSTEM.INPUT.TRAIN        7624
SYSTEM.INPUT.VALID        265
SYSTEM.INPUT.TEST         265
SYSTEM.INPUT.RESOLUTION   224 x 224 RGB

MODEL.RUN.SELECTED        1
MODEL.RUN.NAME            EfficientNet-B0 + custom output head
MODEL.RUN.PRETRAINED      TRUE

TEST.ACCURACY             0.9849
TEST.PRECISION.MACRO      0.9874
TEST.RECALL.MACRO         0.9849
TEST.F1.MACRO             0.9848
TEST.MISCLASSIFIED        4 / 265

TARGET.F1.085             PASS
TARGET.F1.090             PASS
FINAL_SUBMISSION.STATUS   BLOCKED — TRANSFER LEARNING
```

## Futtatási napló röviden

A második próbálkozás teljes új notebookot kapott: [`cards_v2.ipynb`](cards_v2.ipynb). A notebook minden kódcellája lefutott, a 40 cella közül 21 kódcellát tartalmazó változat hibás kimenet nélkül, 11 beágyazott ábrával került mentésre.

```text
[OK] 8154 képet sikerült beolvasni
[OK] 0 sérült vagy dekódolhatatlan képfájl
[CUT] 2 azonos kép eltérő címkével
[CUT] 1 ismétlődő tanítókép
[OK]  0 tanító-validációs/teszt képazonosság
[CUT] 89 további, gyanús tanítókép
[RUN] tisztított tanítóhalmaz: 7532 kép
```

Az összehasonlító, véletlen súlyokról indított saját CNN validációs eredménye **0,3410 makró-F1** volt. Ez azt mutatta, hogy ennek a rövid futásnak az architektúrája és hossza kevés volt; nem bizonyítja, hogy nulláról nincs lehetőség jobb eredményt elérni.

## Bemeneti terület feltérképezése

```text
CLASS.COUNT                  53
CLASS.TRAIN.MIN              108
CLASS.TRAIN.MEDIAN           142
CLASS.TRAIN.MAX              181
VALID.EXAMPLES.PER_CLASS     5
TEST.EXAMPLES.PER_CLASS      5
```

Az adatok nem pusztán szabványos kártyaképek. Előfordulnak:

- fejjel lefelé forgatott lapok;
- kopott, sárgás vagy textúrás hátterek;
- régi, művészi, díszes és szokatlan dizájnok;
- különleges perspektívák és részleges takarások;
- olyan tanítóképek, amelyek a kártya helyett más tárgyat vagy illusztrációt mutatnak.

A notebook ezeket osztályeloszlással, véletlen mintaképekkel és feature-eloszlásokkal térképezi fel.

## Tisztító modul

Két ellenőrzési szint futott.

### Közvetlen fájlellenőrzés

| Ellenőrzés | Módszer | Eredmény |
|---|---|---:|
| Képstruktúra | Pillow `verify()` | 0 hibás |
| Dekódolás | OpenCV `imdecode` | 0 hibás |
| Méret | minimális oldalméret | 0 túl kicsi |
| Ellentmondó címke | SHA-256 | 2 kizárás |
| Ismétlés tanításon belül | SHA-256 | 1 kizárás |
| Halmazok közötti azonos kép | SHA-256 | 0 |

### Jellista-alapú anomáliafigyelés

Az OpenCV-jellemzőkre illesztett `IsolationForest` és egy rövid tanítás utáni modellbizalom együtt jelölte ki a leggyanúsabb tanítóképeket.

```text
SUSPECT.CONFIDENT_WRONG       45
SUSPECT.CV2_AND_UNCERTAIN     46
SUSPECT.TOTAL                 89
REMOVED.PERCENT               ~1.2%
VALIDATION.TOUCHED            NO
TEST.TOUCHED                  NO
```

A szűrés statisztikai módszer, nem tökéletes döntőbíró. Vannak olyan felbukkanó képek, amelyek helyes címkéjűek, csak szokatlan stílusúak; a README és a notebook ezt korlátként is feltünteti.

## Képi jellemzők

A CNN-en kívüli, külön kiszámított jelek:

| Jelölés | Tényleges feature |
|---|---|
| `COLOR.RED` | HSV piros pixelek aránya |
| `INK.DARK` | sötét pixelek aránya |
| `PAPER.WHITE` | világos, alacsony telítettségű pixelek aránya |
| `INK.COLOR` | telített, nem piros pixelek aránya |
| `SYMBOL.COUNT` | jel- és betűméretű komponensek száma |
| `DETAIL.EDGE` | Canny-élpixel arány |
| `IMAGE.SHARP` | Laplace-élesség logaritmusa |

Ezeket a hagyományos jellemzőket a háló konvolúciós kimenetéhez fűztük hozzá. A `rank` és `suit` címke segédkimenetként is szerepelt, hogy az érték és a szín több képből tanuljon.

## Csatornák és hálózat

### Kontrollháló

```text
[INPUT 224x224]
      |
[7 × CONV 3x3] ---> 32 > 64 > 128 > 256 filters
      |
[GLOBAL AVERAGE POOL]
      |
[DENSE 256]
      |
[OUTPUT 53]
```

A kontrollháló előtanított súlyok nélkül, véletlen inicializációból indult. Speciális elemei a BatchNorm, MaxPool, Dropout és Global Average Pooling. Rövid tanítás után a validációs pontossága 0,4000, a makró-F1 értéke 0,3410 lett.

### Teljesítményhez használt fő háló

```text
[INPUT + 7 OpenCV feature]
          |
[EfficientNet-B0 backbone — PRETRAINED ON IMAGENET]
          |
[CUSTOM CONV 1x1: 256] -> [CUSTOM CONV 3x3: 128]
          |
[GAP + FEATURE CONCAT]
          |
[DENSE 256 + BATCHNORM + SILU]
          |
          +--> CARD OUTPUT  53
          +--> SUIT OUTPUT   5
          +--> RANK OUTPUT  14
```

Ez az előtanított törzs miatt **transfer learninges megoldás**. A saját részletek: a két új konvolúciós réteg, a feature-feldolgozás, a Dense réteg és a három kimenet. A teljes notebook más, nulláról tanított architektúrára is tartalmaz alapmodellt, de a kiemelkedő eredményt a főháló adta.

## Tanítási vezérlés

| Paraméter | Beállítás |
|---|---|
| Optimalizáló | AdamW |
| Címkevékonyítás | 0,1 |
| Fő feladat | 53 kártya |
| Segédfeladatok | 14 érték, 5 szín-jel |
| Tanulási ráta | lineáris felfutás, majd koszinuszcsökkentés |
| Gradiensvágás | 2,0 |
| Megállás | 3 epoch javulás nélkül |
| Legjobb állapot | B szakasz, 5. epoch |
| Teljes futási idő | kb. 67 perc CPU-n |

### Adatbővítés

```text
ROTATE          +/- 15 fok
HALF_TURN       50% eséllyel +180 fok
ZOOM            0.87 ... 1.15
SHIFT           +/- 8%
BRIGHTNESS      0.75 ... 1.25
CONTRAST        0.75 ... 1.25
SATURATION      0.70 ... 1.30
RANDOM_ERASE    25% eséllyel, 2 ... 10% terület
FLIP            DISABLED
HUE_SHIFT       DISABLED
```

Az elfordítás itt fontosabb volt az átlagosnál, mert sok tanítóképen fejjel lefelé állt a lap. A tükrözést és a színárnyalat-változtatást nem használtuk, mert azok félreértelmezhetik a kártya betűit és színeit.

## Mérések

```text
SET              ACCURACY      MACRO F1
TRAIN SAMPLE     0.9887        0.9883
VALIDATION       0.9925        0.9924
TEST             0.9849        0.9848

GAP(TRAIN, TEST)               0.0035
VISIBLE OVERFIT                NO
VISIBLE UNDERFIT               NO
```

A kiértékelés nem áll meg az accuracy-nél. A notebook tartalmazza:

- makró és súlyozott F1-et;
- precisiont és recallt;
- osztályonkénti riportot;
- teljes 53×53-as tévesztési mátrixot;
- szín-jel és érték szintű mérést;
- tanító–validációs–teszt összevetést;
- tanulási görbét és osztályonkénti F1-ábrát.

## Hibakimenet

```text
ERROR.001  seven of clubs  ->  nine of clubs      TYPE: rank
ERROR.002  ten of diamonds ->  eight of diamonds  TYPE: rank
ERROR.003  three of hearts ->  three of diamonds  TYPE: suit
ERROR.004  two of spades   ->  two of diamonds    TYPE: suit

CONFIDENCE.ERROR.MEAN       0.57
CONFIDENCE.CORRECT.MEAN     0.91
```

A hibás képek többnyire kopott vagy textúrás hátterűek. A Grad-CAM képeken jól látszik, hogy a háló bizonyos esetekben a központi jeleket nézi, de a kicsi sarokindexet kevésbé használja. Ezek magyarázó jelek, nem bizonyított ok-okozati elemzések.

## Rendszerkorlátok

```text
[WARN] VALIDATION / TEST: csak 5 kép osztályonként
[WARN] 1 hiba kb. 0.4 százalékpontos különbséget jelent
[WARN] a validáció modellválasztásra használt, ezért kissé optimista lehet
[WARN] a hash-szűrés nem ismeri fel minden hasonló képet
[WARN] a szűrés néhány valódi, csak szokatlan stílusú lapot is elhagyhatott
[BLOCK] TRANSFER LEARNING: a fő modell nem alkalmas végleges megoldásnak
```

## Direkt gépészeti gyorsítás

A CPU-környezet mellett külön DirectML-es környezet is elkészült:

```powershell
uv venv .venv-dml310 --python 3.10
uv pip install --python .\.venv-dml310\Scripts\python.exe -r requirements-directml.txt
.\.venv-dml310\Scripts\python.exe directml_test.py
```

Jupyter-kernel:

```powershell
.\.venv-dml310\Scripts\python.exe -m ipykernel install --user --name cards-directml --display-name "Python 3.10 (Cards DirectML)"
```

A DirectML-teszt az AMD Radeon RX 6700-en működött. Bizonyos műveletek CPU-visszaesést jelezhetnek, ezért a teljes modell gyorsítását nem állapítható meg csak a kis teszt alapján.

## Helyi fájlnézet

```text
Cards_Image/
|-- cards.ipynb
|-- cards_v2.ipynb
|-- cards_v2_best.pt
|-- Dataset/
|-- directml_test.py
|-- requirements-directml.txt
`-- README.md
```

## Lezárási állapot

```text
SECOND_RUN.TECHNICAL_RESULT       SUCCESS
SECOND_RUN.SAVED_OUTPUTS          YES
SECOND_RUN.TEST_F1                0.9848
SECOND_RUN.OVERFITTING_SIGNAL     LOW
SECOND_RUN.TRANSFER_LEARNING      YES
SECOND_RUN.FINAL_USE              NOT ALLOWED

NEXT.RUN.REQUIREMENT
  - random initialization
  - no pretrained backbone
  - no external pretrained weights
  - original network definition
  - longer training
  - CPU / DirectML benchmark
```
