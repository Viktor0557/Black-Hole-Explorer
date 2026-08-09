1. Projekt célja:

Mi a Black Hole Explorer?
2026-08-09
Egy folyamatosan bővülő jelenleg 2D-s mozgatható űr szimuláció, Newton-féle fizikai törvényeket használva
lehet bejárni és megismerni közelebbről hogyan működik az űr, mit rejt.

Miért készítem?
2026-08-09
Szeretném hogy ismeretterjesztő videókban lehessen használni mint egy interaktív tanítási eszköz,
később szeretném ha kutatási célokra használják vagy használjam, problémák megoldására és rejtelmeket lehessen vele feltárni

Mit szeretnék megtanulni közben?
2026-08-09
Hogy programozók milyen problémákkal szembesülnek és hogyan tudok magamtól fejleszteni és problémát megoldani, szeretném megtanulni a programozást és kevesebbet segítséget kérni az AI-tól kódoláshoz és fejlesztéshez valamint egyetemi szinten szeretném elsajátítani a fizikát és űrkutatást hogy lehető legpontosabb szimulációt fejlesszek

Hosszú távú célja:
2026-08-09
Valódi történéseket mutassak be amiket egyébként nem lehetne látni szabad szemmel vagy nagyon sokat kéne várni. Valamint fel lehessen fedezni új dolgokat és azokkal segíteni a mostani kutatásokat

Jelenlegi állapot:
2026-08-09
- Testek között számol Newton-féle gravitációt. 
- Kamerával lehet mozogni. Debug móddal van rá lehetőség hogy gyorsítsunk az időn, lehet látni különböző pozícióját, sebességet, gyorsulását és hogy melyik irányba megy a gravitációja. 
- Körpályát alkotnak a bolygók egy központi test körül.

Rövid távú cél:
2026-08-09
Ütközés szimulálást lefejleszteni.

Probléma:
Első elképzelés:

Kísérlet:

Megfigyelés:

Hiba oka:

Megoldás:

Tanulság:

2. Tanulási terv:

2026-08-08:

1. Osztályok: [ELKÉSZÜLT]
- Megismerkedtem az osztályokkal és működésükkel
- Elkészítettem a Vector osztály újrahasználható függvényeit

2. Body: [ELKÉSZÜLT]
- Body osztállyal képes lettem megjeleníteni a bolygókat és mozgásukat

3. Physics: [ELKÉSZÜLT]
- Értelmet adtam a bolygónak hogy szabályok alapján mozogjanak és 
- A bolygók Newton-féle törvény alapján kezdtek el pályát alkotni egy főtest körül

4. Engine: [ELKÉSZÜLT]
- Az Egnine-el már külön tudom választani a szerepeket, az engine maga a világ.

5. Render: [ELKÉSZÜLT]
- Megjelenítettem 2D-ben a bolygókat.
- Kamerával körbe lehet járni a bolygókat

2026-08-09:

6. Physics ütközés: [AKTUÁLIS]
- létrehozni hogy a bolygók ne menjenek egymásba úgy hogy ne történjen semmi. Fekete lyukaknál és bolygóknál külön külön interakciót létrehozni az adott szabály alapján.

7. Szimulációs idő és numerikus integráció [KÖVETKEZŐ]
- deltaTime szerepe
- időlépték és stabilitás
- numerikus integráció
- annak megértése, hogy miért változik a szimuláció viselkedése különböző deltaTime értékeknél

3. Fizikai és programozási alapelvek

2026-08-09:
- Megtanultam hogy mik azok az osztályok, hogyan kell őket használni miért kell használni és hogyan kell őket meghívni.
- Megtanultam mi az a Vektor, miért kell használni és hogyan építsem be a bolygókhoz.
- Megtanultam hogy a bolygóknak szükségük van pozícióra, gyorsulásra, sebességre, erőre, radius-ra és tömegre.
- Megtanultam hogy gravitációval lehet bolygókat mozgatni és a bolygókat taszítani-vonzani valamint ha az egyik bolygó kölcsönhatásba van a másikkal a másik is kölcsönhatásban van vele.
- Megtanultam a pygame használtát és hogyan jelenítsem meg benne a bolygókat és a debugokat.
- Megtanultam hogyan alakítsak egy főtest körül egy körpályát.

4. Problémák és megoldások

Ebbe a részbe kerülnek a fejlesztés során felmerülő fontosabb problémák.
A problémákat lehetőleg akkor dokumentálom, amikor felmerülnek, hogy pontosan megmaradjon az eredeti gondolatmenet.

Probléma:
Első elképzelés:
Kísérlet:
Megfigyelés:
Hiba oka:
Megoldás:
Tanulság:

5. Fejlesztési napló

A projekt fontosabb fejlesztéseit, változtatásait és mérföldköveit időrendben dokumentálom.

2026-08-09:
- Elkészült a projekt céljának és tanulási tervének dokumentációja.
- Elkészült a problémák és megoldások dokumentációs sablonja.
- Következő fejlesztési cél: ütközések szimulálása.