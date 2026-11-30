# [MSB] START_VERSAND_RECHNUNG
<span hidden data-pagefind-meta={"title:Trigger-Ereignis START_VERSAND_RECHNUNG — Marktrolle MSB (FV 202604)"} />

Marktrolle **MSB** · Formatversion **202604** · BO4E-Schema **1.7.8**

:::caution{title="Noch nicht abgebildete Prüfidentifikatoren"}

Für dieses Topic sind die folgenden Prüfidentifikatoren fachlich vorgesehen, aber in der aktuellen Formatversion noch nicht als Spezifikation vorhanden: `31003`, `31004`.

Die Angabe stammt aus der Generator-Pipeline und wird hier bewusst sichtbar gemacht, statt sie zu verschweigen.

:::

## Stammdaten

Dieses Event definiert keine Prüfi-Auswahl. Die Stammdaten ergeben sich aus dem auslösenden Prozess.

## Kette dieses Auslösers

Das Ereignis löst die Nachricht aus.

| Nachricht | Antworten | Schreibaufruf nach der Antwort |
|---|---|---|
| `31003` | — | — |
| `31004` | — | — |

Dieses Ereignis löst Schritte in diesen Rollensichten aus:

| Prozess | Beteiligter | Regelwerk | Sparte |
|---|---|---|---|
| [Abrechnung Leistungen des Preisblatts B des MSB zwischen MSB und LF](/prozessdoku/202604/MSB/awh-prozesse-zur-anderung-der-technik-an-lokationen-abrechnung-leistungen-des-preisblatts-b-des-msb-zwischen-msb-und-lf) | MSB | AWH Prozesse zur Änderung der Technik an Lokationen | Strom |
| [Abrechnung Leistungen des Preisblatts B des MSB zwischen MSB und NB](/prozessdoku/202604/MSB/awh-prozesse-zur-anderung-der-technik-an-lokationen-abrechnung-leistungen-des-preisblatts-b-des-msb-zwischen-msb-und-nb) | MSB | AWH Prozesse zur Änderung der Technik an Lokationen | Strom |
| [Abrechnung von Dienstleistungen im Messwesen](/prozessdoku/202604/MSB--MSBA/awh-wim-gas-2-0-abrechnung-von-dienstleistungen-im-messwesen) | MSBA | AWH WiM Gas 2.0 | Gas |
| [Abrechnung Leistungen des Preisblatts A des MSB zwischen MSB und LF](/prozessdoku/202604/MSB/GPKE-Teil3-abrechnung-leistungen-des-preisblatts-a-des-msb-zwischen-msb-und-lf) | MSB | GPKE Teil 3 | Strom |
| [Abrechnung Leistungen des Preisblatts A des MSB zwischen MSB und NB](/prozessdoku/202604/MSB/GPKE-Teil3-abrechnung-leistungen-des-preisblatts-a-des-msb-zwischen-msb-und-nb) | MSB | GPKE Teil 3 | Strom |
| [Abrechnung Messstellenbetrieb gegenüber dem LF](/prozessdoku/202604/MSB/WiM-Teil1-abrechnung-messstellenbetrieb-gegenueber-dem-lf) | MSB-MALO | WiM Strom Teil 1 | Strom |
| [Abrechnung Messstellenbetrieb mit iMS gegenüber dem NB](/prozessdoku/202604/MSB/WiM-Teil1-abrechnung-messstellenbetrieb-mit-ims-gegenueber-dem-nb) | MSB-MALO | WiM Strom Teil 1 | Strom |
| [Abrechnung von Dienstleistungen](/prozessdoku/202604/MSB--MSBA/WiM-Teil1-abrechnung-von-dienstleistungen) | MSBA | WiM Strom Teil 1 | Strom |
| [Abrechnung einer für den ESA erbrachten Leistung](/prozessdoku/202604/MSB/WiM-Teil2-abrechnung-einer-fuer-den-esa-erbrachten-leistung) | MSB | WiM Strom Teil 2 | Strom |

## Transaktionsdaten

Der Umschlag der Nachricht. Pflichtfelder müssen beim Trigger-Aufruf gesetzt sein.

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `pruefidentifikator` | — | nein | Wird dynamisch im Event-Prozess ermittelt (Entscheidungsgrundlage: rechnungstyp). Ein vom Sender mitgegebener Wert wird ignoriert. Im Topic mögliche Prüfis — 31003, 31004. Mögliche Werte: `31003`, `31004` |

## Zusatzdaten

`eventname` ist auf **START_VERSAND_RECHNUNG** festgelegt. Dieser Wert bleibt auch in der englischen Fassung deutsch, weil Camunda darüber korreliert.

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `prozessId` | string | **ja** | — |
| `eventname` | const `START_VERSAND_RECHNUNG` | **ja** | — |

## Antwort

**Der Auslöser vergibt einen eigenen `businessKey`.** Die MACO APP übernimmt **weder** den `businessKey` **noch** die `prozessId` des aufrufenden Systems als Kennung der Prozessinstanz. Der `businessKey` der Antwort entsteht beim Start des Prozesses und ist neu. Der Rumpf dieses Aufrufs führt kein Feld `businessKey`; es gibt also keine Stelle, an der ein eigener Schlüssel mitgegeben werden könnte. Die mitgegebene `prozessId` (Pflichtfeld dieses Aufrufs) bleibt die Belegnummer des Backends: sie kommt in `zusatzdaten.prozessId` der Callbacks zurück — dort Pflicht nur bei MaloIdent (03002/03003), sonst optional.

**201 — Erfolg.** Erfolgsmeldung auf Prozessdaten API Aufruf.

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `businessKey` | string (uuid) | **ja** | Einzigartige Kennung des Geschäftsprozesses |
| `message` | string | **ja** | Nachricht mit Details zum ausgelösten Event — Beispiel der Quelle: `received event XXXXXXXXXXXX with id at 2024-08-08T12:58:22Z and started process with businessKey 4c7170ed-3518-41ee-8582-39ab65b00107` |

**400 — Fehler.** Fehlermeldung auf Prozessdaten API Aufruf.

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `errorCode` | string | nein | Error identifier — Beispiel der Quelle: `400` |
| `message` | string | nein | Technische Meldung — Beispiel der Quelle: `Validation Failed` |

Welchen Rumpf die Callbacks `updateProcessData` und `createProcessData` senden, ist am NiFi-Fluss der MACO APP gemessen: `{stammdaten, transaktionsdaten, zusatzdaten}` ohne Umschlag, der `businessKey` innerhalb von `zusatzdaten`. Nicht gemessen ist das an einem mitgeschnittenen Aufruf, und nicht für MaloIdent (03002/03003).

Was `businessKey`, `prozessId` und `targetBusinessKey` unterscheidet, steht auf [Schlüssel und Zuordnung](/schnittstellen/schluessel).
