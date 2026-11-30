# Backend-API — NB

Das Backend eines NB bedient zwei Gruppen von Aufrufen. Die erste gilt nur für diese Rolle; die zweite ist für LF, NB und MSB wortgleich dieselbe.

## Nur für NB

| Operation | Bereich | Aufruf | Quellen | Regeln NB |
|---|---|---|---|---|
| Identifizierung der MaLo | MaloIdent NB (Backend) | `POST /identifyMarketlocation` | maco-api.yaml · doc.macoapp.de | — |
| Stammdaten der identifiz. MaLo | MaloIdent NB (Backend) | `GET /getMaloidentMarketlocation` | maco-api.yaml · doc.macoapp.de | — |
| Prozessdaten aktualiseren | Prozessdaten NB (Backend) | `POST /prozessdaten/nb/update` | maco-api.yaml · doc.macoapp.de | — |
| Prozessdaten erstellen | Prozessdaten NB (Backend) | `POST /prozessdaten/nb/create` | maco-api.yaml · doc.macoapp.de | — |

### Identifizierung der MaLo

| Was | Aufruf | Kommando | Quelle |
|---|---|---|---|
| ausgelieferte Benennung | `POST /identifyMarketlocation` | `LESEN_MALOIDENT_BASIS` | `doc.macoapp.de` |
| rollengegliederte Benennung | `POST /identifyMarketlocation` | `MALOIDENT_IDENTIFIZIERUNG_DER_MALO` | `maco-api.yaml` |

**Rolle:** NB — belegt durch doc.macoapp.de.

**Anfragekörper:** `object`

**Antwort (200):** `object`

*Entspricht in doc.macoapp.de:* „Identifizierung der MaLo“ im Zweig „MaloIdent NB (Backend)“ (`identifizierung-der-malo-14666443e0`)

### Stammdaten der identifiz. MaLo

| Was | Aufruf | Kommando | Quelle |
|---|---|---|---|
| ausgelieferte Benennung | `GET /getMaloidentMarketlocation` | `LESEN_MALOIDENT_MARKTLOKATION` | `doc.macoapp.de` |
| rollengegliederte Benennung | `GET /getMaloidentMarketlocation` | `MALOIDENT_STAMMDATEN_DER_IDENTIFIZ_MALO` | `maco-api.yaml` |

**Rolle:** NB — belegt durch doc.macoapp.de.

| Parameter | Ort | Pflicht | Bedeutung |
|---|---|---|---|
| parameter1 | query | ja | LokationsId der Marktlokation |
| parameter3 | query | ja | Datum (Stichtag) |

**Antwort (200):** `Marktlokation`

*Entspricht in doc.macoapp.de:* „Stammdaten der identifiz. MaLo“ im Zweig „MaloIdent NB (Backend)“ (`stammdaten-der-identifiz-malo-14666444e0`)

### Prozessdaten aktualiseren

| Was | Aufruf | Kommando | Quelle |
|---|---|---|---|
| ausgelieferte Benennung | `POST /updateProcessData` | `AKTUALISIEREN_PROZESSDATEN` | `doc.macoapp.de` |
| rollengegliederte Benennung | `POST /prozessdaten/nb/update` | `PROZESSDATEN_UPDATE_NB` | `maco-api.yaml` |

**Rolle:** NB — belegt durch doc.macoapp.de und maco-api.yaml.

**Anfragekörper:** `ProcessData`

**Antwort (200):** `object`

*Entspricht in doc.macoapp.de:* „Prozessdaten aktualiseren“ im Zweig „Prozessdaten NB (Backend)“ (`prozessdaten-aktualiseren-14666382e0`)

### Prozessdaten erstellen

| Was | Aufruf | Kommando | Quelle |
|---|---|---|---|
| ausgelieferte Benennung | `POST /createProcessData` | `ERSTELLEN_PROZESSDATEN` | `doc.macoapp.de` |
| rollengegliederte Benennung | `POST /prozessdaten/nb/create` | `PROZESSDATEN_CREATE_NB` | `maco-api.yaml` |

**Rolle:** NB — belegt durch doc.macoapp.de und maco-api.yaml.

**Anfragekörper:** `ProcessData`

**Antwort (200):** `object`

*Entspricht in doc.macoapp.de:* „Prozessdaten erstellen“ im Zweig „Prozessdaten NB (Backend)“ (`prozessdaten-erstellen-14666311e0`)

## Für alle Rollen gleich

Diese 27 Operationen nennt keine Quelle rollengebunden — ein NB stellt sie genauso bereit wie jede andere Rolle. Die letzte Spalte zählt, an wie vielen Regeln der NB-Konnektortabelle sie tatsächlich aufgerufen werden (Formatversion 202604).

| Operation | Bereich | Aufruf | Quellen | Regeln NB |
|---|---|---|---|---|
| Avis lesen | BO4E Lesen (Backend) | `GET /getAvisBasic` | maco-api.yaml · doc.macoapp.de | 1 |
| Berechnungsformel lesen | BO4E Lesen (Backend) | `GET /getCalculationFormulaBasic` | maco-api.yaml · doc.macoapp.de | — |
| Bilanzierung lesen | BO4E Lesen (Backend) | `GET /getAccountingBasic` | maco-api.yaml · doc.macoapp.de | 25 |
| Energieliefervertrag lesen | BO4E Lesen (Backend) | `GET /getEnergySupplyContractBasic` | maco-api.yaml · doc.macoapp.de | — |
| Energiemengen aus Abrechnungskontext lesen | BO4E Lesen (Backend) | `GET /getEnergyAmount` | maco-api.yaml · doc.macoapp.de | — |
| Kommunikationsdaten des Serviceanbieters lesen | BO4E Lesen (Backend) | `GET /getCommunicationDataBasic` | maco-api.yaml · doc.macoapp.de | 2 |
| Lastgangs einer Lokation lesen | BO4E Lesen (Backend) | `GET /getEnergyAmountLoadCurve` | maco-api.yaml · doc.macoapp.de | — |
| Leistungskurvendefinition lesen | BO4E Lesen (Backend) | `GET /getDefinitionPerformance` | doc.macoapp.de | — |
| Lokationsbündel lesen | BO4E Lesen (Backend) | `GET /getLocationBundleBasic` | maco-api.yaml · doc.macoapp.de | 10 |
| Marktlokation lesen | BO4E Lesen (Backend) | `GET /getMarketlocationBasic` | maco-api.yaml · doc.macoapp.de | 101 |
| Messlokation lesen | BO4E Lesen (Backend) | `GET /getMeterLocationBasic` | maco-api.yaml · doc.macoapp.de | 50 |
| Messstellenbetriebsvertrag lesen | BO4E Lesen (Backend) | `GET /getMeasuringPointOperationContractBasic` | maco-api.yaml · doc.macoapp.de | — |
| Netzlokation lesen | BO4E Lesen (Backend) | `GET /getGridLocationBasic` | maco-api.yaml · doc.macoapp.de | 19 |
| Netznutzungsvertrag lesen | BO4E Lesen (Backend) | `GET /getGridUsageContractBasic` | maco-api.yaml · doc.macoapp.de | — |
| Preisblatt lesen | BO4E Lesen (Backend) | `GET /getPriceSheetBasic` | maco-api.yaml · doc.macoapp.de | 1 |
| Schaltzeitdefinition lesen | BO4E Lesen (Backend) | `GET /getDefinitionSwitch` | doc.macoapp.de | — |
| Steuerbare Ressource lesen | BO4E Lesen (Backend) | `GET /getControllableResourceBasic` | maco-api.yaml · doc.macoapp.de | 10 |
| Technische Ressource lesen | BO4E Lesen (Backend) | `GET /getTechnicalResourceBasic` | maco-api.yaml · doc.macoapp.de | 10 |
| Tranche lesen | BO4E Lesen (Backend) | `GET /getTrancheBasic` | maco-api.yaml · doc.macoapp.de | 15 |
| Zaehlzeitdefinition lesen | BO4E Lesen (Backend) | `GET /getDefinitionCounting` | doc.macoapp.de | — |
| Zähler lesen | BO4E Lesen (Backend) | `GET /getCounterBasic` | maco-api.yaml · doc.macoapp.de | 24 |
| Zählerstand einer Lokation lesen | BO4E Lesen (Backend) | `GET /getEnergyAmountMeterReading` | maco-api.yaml · doc.macoapp.de | — |
| Empfang einer Marktnachricht | MCS-Eingang | `POST /receive` | maco-api.yaml | — |
| Absenderdaten lesen | Obsolet | `GET /lesenMarktteilnehmerAbsender` | maco-api.yaml | — |
| Empfängerdaten lesen | Obsolet | `GET /lesenMarktteilnehmerEmpfaenger` | maco-api.yaml | — |
| Zuordnungsemächtigung lesen (UNKNOWN) | Prozessdaten | `POST /prozessdaten/unknown/update` | maco-api.yaml | — |
| Zuordnungsemächtigung lesen | Prozessdaten lesen (Backend) | `GET /getAllocationAuthorization` | doc.macoapp.de | — |

## Fehler und Wiederholung

Die sechste der Fragen, die diese Seiten ausgeloest haben: was geschieht, wenn euer Backend auf einen Callback mit einem Fehler antwortet.

### Was euer Backend antwortet

Die Spezifikation kennt genau drei Antworten, und sie kennt sie fuer `createProcessData` und `updateProcessData` gleichermassen — gemessen ueber alle drei Rollen und beide Formatversionen:

| Code | Bedeutung | Rumpf |
|---|---|---|
| `200` | angenommen | **keiner** — „200 ok“ heißt kein Rumpf |
| `400` | die Anfrage ist fehlerhaft | `ProblemDetails` nach RFC 9457 |
| `422` | die Anfrage ist verstanden, aber fachlich nicht verarbeitbar | `ProblemDetails` nach RFC 9457 |

Alle 24 Fehlerantworten der sechs Kataloge tragen `ProblemDetails`; der Medientyp bleibt `application/json`.

### Ob die MACO APP wiederholt

**Beim Schreiben ins Backend nicht.** Gemessen am 05.09.2026 an der Verdrahtung des Konnektor-Flusses: in die Wiederholung laeuft dort allein der **Transportfehler** (Verbindung nicht zustande gekommen, Zeitueberschreitung), und zwar hoechstens dreimal. Eine **5xx**- und eine **4xx**-Antwort gehen ohne Wiederholung in die Fehlerbehandlung.

:::caution{title="Hier weicht die Messung von der muendlichen Auskunft ab"}

Auskunft des Betriebs: „bei 5xx drei Wiederholungen“. Das trifft nach dieser Messung auf den **lesenden** Aufruf ins Backend zu — dort laeuft die 5xx-Antwort ausdruecklich in dieselbe Wiederholung wie der Transportfehler, ebenfalls dreimal. Beim **schreibenden** Aufruf, also bei `createProcessData` und `updateProcessData`, tut sie es nicht.

Der lesende Fluss ist zugleich die Gegenkontrolle: dieselbe Auswertung findet die Wiederholungsbeziehung dort, die Abwesenheit im schreibenden Fluss ist also ein gemessener Unterschied und kein blinder Messfuehler.

**Wer auf eine Wiederholung baut, plant hier eine ein, die es nicht gibt.** Bis das gegen die laufende Instanz gegengeprueft ist, gilt die Messung.

:::

### Was stattdessen passiert

Was ein Fehler ausloest, ist **je Pruefidentifikator und je Schnittstelle** konfiguriert. Die Entscheidung steht in der Konnektortabelle `S_NACHRICHTEN_KONNEKTOR` der Prozess-Repositorien, in der Spalte „Verhalten, wenn Fehler von API“.

| Wert | Wirkung | Wie oft er tatsaechlich gesetzt ist |
|---|---|---|
| `IGNORIEREN` | der Prozess laeuft weiter | 9 837 Regeln |
| `AUFGABE-SB` | eine Aufgabe fuer die Sachbearbeitung entsteht | 3 364 Regeln |
| `AUFGABE-PC` | eine Aufgabe fuer die Prozesscontrolle entsteht | 25 Regeln |
| `ABBRECHEN` | der Prozess bricht ab | **0 Regeln** — der Wert ist zugelassen und wird nirgends benutzt |

Gemessen ueber die 15 Konnektortabellen der drei Rollen und aller Fassungen. Dass `ABBRECHEN` in der Werteliste steht, sagt also nur, dass es moeglich waere; gesetzt ist es an keiner einzigen Regel. Was nicht ignoriert wird, wird zur **Aufgabe**.

Die Aufgabe erscheint im **Klaerfallmonitor** der Oberflaeche (`/clearcaseMonitorOpen`, Gruppe „Sachbearbeitung“), wo sie ein Mensch entscheidet — wiederholen, abbrechen oder beenden. Der Abbruch ist damit die Wahl eines Sachbearbeiters in der Aufgabe und keine Voreinstellung der Tabelle.

:::note{title="Sichtbarkeit der Fehlerantwort"}

Die Fehlerantwort ist am Vorgang sichtbar. Auskunft des Betriebs, gegen die laufende Instanz ungeprueft. Der Absprung auf den Vorgang steht unter [Schluessel und Zuordnung](/schnittstellen/schluessel).

:::
