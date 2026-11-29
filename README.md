# Játékkártyák osztályozása CNN-nel

A projekt célja 53 játékkártya-kategória felismerése PyTorch segítségével.
A megoldás a `cards.ipynb` notebookban található. A készítéshez nagy nyelvi
modellt (GitHub Copilot) használtam.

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
nem lenne igazolható. A képek és a `cards.csv` a projekt részei; a két nagy
`.h5` fájl nem része a repozitóriumnak, és a notebook futtatásához sem kell.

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
