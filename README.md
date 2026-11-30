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

# Új, tiszta próbálkozás: `cards_v2.ipynb`

Az első próbálkozás (`cards.ipynb`) nem érte el a pontozásban szereplő 0,85-ös és 0,90-es F1-küszöböt, ezért a
feladatot a `Beadando.docx` szempontjai szerint **újra, nulláról** elkészítettem egy új notebookban. A `cards.ipynb` változatlan,
az új megoldás a **`cards_v2.ipynb`** fájlban van, a futtatás eredményeivel (kimeneteivel) együtt. A készítéshez nagy nyelvi
modellt használtam (GitHub Copilot, Fusion Standard: GPT-6.1 Terra).

## Eredmény

| modell | halmaz | pontosság | makró-F1 |
|---|---|---:|---:|
| 1. próbálkozás (MobileNetV3-Small, `cards.ipynb`) | teszt | 0,7962 | 0,7856 |
| Alapmodell: saját, nulláról tanított CNN (9 réteg) | valid | 0,4000 | 0,3410 |
| **Fő modell: EfficientNet-B0 + saját fej** | valid | 0,9925 | 0,9924 |
| **Fő modell: EfficientNet-B0 + saját fej** | **teszt** | **0,9849** | **0,9848** |

A teszthalmazon 265 képből 4 volt téves besorolás; a makró precision 0,9874, a makró recall 0,9849. Az F1 ≥ 0,85 és az
F1 ≥ 0,90 követelmény is teljesül. A teszthalmazt csak a legvégén, egyszer használtam; a modell- és beállításválasztás a validációs halmazon történt.

## Mi történik a notebookban

| lépés | tartalom |
|---|---|
| Sérült / duplikált képek | Pillow `verify()` + OpenCV-dekódolás, méretellenőrzés, SHA-256 alapú duplikátum-, adatszivárgás- és ellentmondásos címke-keresés (3 tanítókép kiesett) |
| Adatfeltárás | osztályeloszlás, mintaképek, feature-ábrák |
| Új feature-ök | 7 OpenCV-jellemző (piros/sötét/fehér/színes pixelarány, jel-foltok száma, élsűrűség, élesség); a hálóba külön bemenetként kerülnek |
| Hibás / megtévesztő képek | OpenCV-feature-ökre épülő `IsolationForest` + a modell magabiztos eltérése a címkétől; 89 tanítókép kiszűrve (a validációs és teszt képeket nem szűrjük) |
| Normalizálás, augmentáció | ImageNet-normalizálás; forgatás, 180°-os forgatás, nagyítás, eltolás, fény/kontraszt/telítettség, kitakarás; osztálykiegyensúlyozott mintavétel |
| Alapmodell | saját, nulláról tanított CNN (7 konvolúciós + 2 teljesen kapcsolt réteg), összehasonlításnak |
| Fő modell | előtanított EfficientNet-B0 törzs + saját konvolúciós fej (Conv 256 és 128 ablakkal), Dense 256, három kimenet (kártya, szín-jel, érték) |
| Speciális rétegek | BatchNorm, Dropout, reziduális kapcsolat + stochastic depth, Squeeze-and-Excitation, depthwise konvolúció, Global Average Pooling |
| Tanítás | AdamW, label smoothing, koszinuszos (dinamikus) tanulási ráta felfutással, **korai leállítás** (türelem: 3 epoch), a legjobb súlyok visszatöltése |
| Kiértékelés | pontosság, precision, recall, F1 (makró és súlyozott), osztályonkénti riport, **tévesztési mátrix**, tanító/valid/teszt összevetés, tanulási görbék |
| Hibaelemzés | a hibás képek és a **Grad-CAM** hőtérképek, hibatípusok, leggyakoribb tévesztések |

## Futtatás

Python-környezet: `torch`, `torchvision`, `numpy`, `pandas`, `matplotlib`, `seaborn`, `scikit-learn`, `opencv-python`, `pillow`,
`ipykernel`. A `Dataset` mappa a notebook mellett legyen. Az ImageNet-súlyok első használatkor letöltődnek (internet kell).
CPU-n (8 szál) a teljes futás kb. 67 percig tartott. A notebook elején a `QUICK_TEST = True` beállítás egy pár perces gyors próbát
ad kis adaton (hibakereséshez). A tanítás után a legjobb súlyok a `cards_v2_best.pt` fájlba mentődnek.

## Konklúzió

A kulcs az előtanított háló teljes finomhangolása volt: a nulláról tanított CNN ugyanezen az adaton csak 0,34 validációs F1-et ért el
(alulillesztés), az első próbálkozás részlegesen befagyasztott, kisebb hálója pedig 0,79–0,81-et. Az eredményt feltehetően a teljes finomhangolás mellett a zajos minták kiszűrése, az erős augmentáció (különösen a 180°-os forgatás, mert sok a fejjel lefelé álló lap), a szín-jel és érték segédkimenetek, valamint az OpenCV-feature-ök együtt hozták. Ezek hatását külön (ablációval) nem mértem, ezért pontos hozzájárulásukat nem tudom megadni.
A tanító, a validációs és a teszt F1 közel azonos (0,988 / 0,992 / 0,985), tehát nincs látható túl- vagy alulillesztés.
A 4 hiba mind kopott, textúrás vagy díszes hátterű képen történt, ahol a jelek színe és száma nehezen olvasható.

**Korlátok:** a validációs és teszt halmazban osztályonként csak 5 kép van, így egyetlen hiba is 0,4 százalékpontot jelent,
a mért érték bizonytalansága számottevő. A validációs halmazt modellválasztásra használtam, ezért a validációs érték kissé
optimista. A szűrés nem tökéletes: néhány valódi, szokatlan stílusú lap is kiesett. A bitazonos duplikátumok vizsgálata nem zárja
ki a közel azonos képekből eredő adatszivárgást.
