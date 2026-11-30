# [LF] ECS_LIEFERBEGINN
<span hidden data-pagefind-meta={"title:Kundenindividuelles Trigger-Ereignis ECS_LIEFERBEGINN — Marktrolle LF (FV 202604)"} />

Marktrolle **LF** · Formatversion **202604**

:::note{title="Kundenindividueller MACO-APP-Prozess"}

`ECS_LIEFERBEGINN` ist kein Standardereignis der MACO APP, sondern startet einen Steuerprozess, der nach Kundenanforderung gebaut wurde.

:::

## Wofür das Ereignis steht

Anmeldung Steuerprozess LW24 Strom: der Lieferantenwechsel in 24 Stunden (LW24) mit MaloIdent, Kündigung und Anmeldung in einem Prozess.

## Prozess und Auslöser

- [ECS_LIEFERBEGINN: Lieferantenwechsel in 24 Stunden](/steuerprozesse/202604/ECS-lieferbeginn) — der Ablauf
- [ECS_LIEFERBEGINN im Auslöser-Katalog](/api/202604/ausloeser-lf/ecs-lieferbeginn) — Schema und Beispiele, ausprobierbar

## Stammdaten

Die Stammdaten gehen in jede Folgenachricht des Prozesses über: MaloIdent-Anfrage, Kündigung und Anmeldung. Welche Felder eine einzelne Nachricht verlangt, steht auf ihrer Prüfi-Seite (verlinkt auf der Prozessseite).

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| [MARKTLOKATION › boTyp](/bo4e/202604/bo/Marktlokation#botyp) | [Enum BOTyp](/bo4e/202604/enum/BOTyp) | nein | Typ des BO Werte: `ANSPRECHPARTNER`, `AVIS`, `ENERGIEMENGE`, `GESCHAEFTSOBJEKT`, `GESCHAEFTSPARTNER`, `MARKTLOKATION`, `MARKTTEILNEHMER`, `MESSLOKATION`, `ZAEHLER`, `KOSTEN` … (+39) |
| [MARKTLOKATION › versionStruktur](/bo4e/202604/bo/Marktlokation#versionstruktur) | string | nein | versionStruktur |
| [MARKTLOKATION › marktlokationsId](/bo4e/202604/bo/Marktlokation#marktlokationsid) | string | nein | Identifiziert die Marktlokation mittels einer eindeutigen ID. Fehlt sie, ermittelt die MACO APP sie bei Strom per MaloIdent-Anfrage und setzt sie in alle Folgenachrichten ein. Mapping auf identificationParameterId.maloId |
| [MARKTLOKATION › sparte](/bo4e/202604/bo/Marktlokation#sparte) | string | nein | Strom oder Gas. |
| [MARKTLOKATION › energierichtung](/bo4e/202604/bo/Marktlokation#energierichtung) | [Enum Energierichtung](/bo4e/202604/enum/Energierichtung) | nein | Energieflussrichtung der Marktlokation; sie entscheidet bei Strom zwischen Anmeldung Verbrauch (AUSSP) und Anmeldung Erzeugung (EINSP). Pflicht bei Strom. Mapping auf energyDirection Werte: `AUSSP`, `EINSP` |
| [MARKTLOKATION › erforderlichesProduktpaket](/bo4e/202604/bo/Marktlokation#erforderlichesproduktpaket) | array | nein | Erforderliches Produktpaket der Marktlokation. Pflicht bei Strom. |
| [MARKTLOKATION › marktlokationsTyp](/bo4e/202604/bo/Marktlokation#marktlokationstyp) | array | nein | Angabe der Typisierung der Marktlokation mit möglicher Angabe zeitlicher Gültigkeit |
| [MARKTLOKATION › lokationsadresse](/bo4e/202604/bo/Marktlokation#lokationsadresse) | [Adresse](/bo4e/202604/com/Adresse) | nein | Angabe des Ortes, Postleitzahl, Ländercode, Straße, Hausnummer, Hausnummernergänzung der Marktlokationsadresse. Mapping auf identificationParameterAddress |
| [MARKTLOKATION › katasterinformation](/bo4e/202604/bo/Marktlokation#katasterinformation) | [Katasteradresse](/bo4e/202604/com/Katasteradresse) | nein | Angabe des Gemarkungsnamens, Flurnummer, Flurstücksnummer (des Flurstücks) der Marktlokationsadresse. Mapping auf identificationParameterAddress.landParcels |
| [MARKTLOKATION › geokoordinaten](/bo4e/202604/bo/Marktlokation#geokoordinaten) | [Geokoordinaten](/bo4e/202604/com/Geokoordinaten) | nein | Angabe von Breitengrad und Längengrad, UTM-Ostwert und -Nordwert, Gauß-Krüger-Hochwert und -Rechtswert. Mapping auf identificationParameterAddress.geographicCoordinates |
| [MARKTLOKATION › zaehlwerke](/bo4e/202604/bo/Marktlokation#zaehlwerke) | array | nein | Die Zählwerke des Zählers. |
| [TRANCHE › boTyp](/bo4e/202604/bo/Tranche#botyp) | [Enum BOTyp](/bo4e/202604/enum/BOTyp) | nein | Typ des BO Werte: `ANSPRECHPARTNER`, `AVIS`, `ENERGIEMENGE`, `GESCHAEFTSOBJEKT`, `GESCHAEFTSPARTNER`, `MARKTLOKATION`, `MARKTTEILNEHMER`, `MESSLOKATION`, `ZAEHLER`, `KOSTEN` … (+39) |
| [TRANCHE › versionStruktur](/bo4e/202604/bo/Tranche#versionstruktur) | string | nein | versionStruktur |
| [TRANCHE › tranchenId](/bo4e/202604/bo/Tranche#tranchenid) | string | nein | Identifiziert die Tranche mittels einer eindeutigen ID. Mapping auf identificationParameterId.tranchenIds |
| [MESSLOKATION › boTyp](/bo4e/202604/bo/Messlokation#botyp) | [Enum BOTyp](/bo4e/202604/enum/BOTyp) | nein | Typ des BO Werte: `ANSPRECHPARTNER`, `AVIS`, `ENERGIEMENGE`, `GESCHAEFTSOBJEKT`, `GESCHAEFTSPARTNER`, `MARKTLOKATION`, `MARKTTEILNEHMER`, `MESSLOKATION`, `ZAEHLER`, `KOSTEN` … (+39) |
| [MESSLOKATION › versionStruktur](/bo4e/202604/bo/Messlokation#versionstruktur) | string | nein | versionStruktur |
| [MESSLOKATION › messlokationsId](/bo4e/202604/bo/Messlokation#messlokationsid) | string | nein | Identifiziert die Messlokation mittels einer eindeutigen ID. Mapping auf identificationParameterId.meloIds |
| [MESSLOKATION › sparte](/bo4e/202604/bo/Messlokation#sparte) | [Enum Sparte](/bo4e/202604/enum/Sparte) | nein | Strom oder Gas. Werte: `STROM`, `GAS`, `FERNWAERME`, `NAHWAERME`, `WASSER`, `ABWASSER` |
| [MESSLOKATION › ablesekartenempfaenger](/bo4e/202604/bo/Messlokation#ablesekartenempfaenger) | [Geschaeftspartner](/bo4e/202604/bo/Geschaeftspartner) | nein | — |
| [ZAEHLER › boTyp](/bo4e/202604/bo/Zaehler#botyp) | [Enum BOTyp](/bo4e/202604/enum/BOTyp) | nein | Typ des BO Werte: `ANSPRECHPARTNER`, `AVIS`, `ENERGIEMENGE`, `GESCHAEFTSOBJEKT`, `GESCHAEFTSPARTNER`, `MARKTLOKATION`, `MARKTTEILNEHMER`, `MESSLOKATION`, `ZAEHLER`, `KOSTEN` … (+39) |
| [ZAEHLER › versionStruktur](/bo4e/202604/bo/Zaehler#versionstruktur) | string | nein | versionStruktur |
| [ZAEHLER › zaehlernummer](/bo4e/202604/bo/Zaehler#zaehlernummer) | string | nein | Identifiziert das Gerät der Messlokation mittels Gerätenummer. Mapping auf identificationParameterId.meterNumbers |
| [ZAEHLER › sparte](/bo4e/202604/bo/Zaehler#sparte) | [Enum Sparte](/bo4e/202604/enum/Sparte) | nein | Strom oder Gas. Werte: `STROM`, `GAS`, `FERNWAERME`, `NAHWAERME`, `WASSER`, `ABWASSER` |
| [ENERGIELIEFERVERTRAG › boTyp](/bo4e/202604/bo/Vertrag#botyp) | [Enum BOTyp](/bo4e/202604/enum/BOTyp) | nein | Typ des BO Werte: `ANSPRECHPARTNER`, `AVIS`, `ENERGIEMENGE`, `GESCHAEFTSOBJEKT`, `GESCHAEFTSPARTNER`, `MARKTLOKATION`, `MARKTTEILNEHMER`, `MESSLOKATION`, `ZAEHLER`, `KOSTEN` … (+39) |
| [ENERGIELIEFERVERTRAG › versionStruktur](/bo4e/202604/bo/Vertrag#versionstruktur) | string | nein | obligatory version of the BO4E definition. Currently hard coded to 1 |
| [ENERGIELIEFERVERTRAG › vertragsart](/bo4e/202604/bo/Vertrag#vertragsart) | string | nein | Hier immer ENERGIELIEFERVERTRAG. |
| [ENERGIELIEFERVERTRAG › sparte](/bo4e/202604/bo/Vertrag#sparte) | [Enum Sparte](/bo4e/202604/enum/Sparte) | nein | Unterscheidungsmöglichkeiten für die Sparte. Siehe ENUM Sparte Werte: `STROM`, `GAS`, `FERNWAERME`, `NAHWAERME`, `WASSER`, `ABWASSER` |
| [ENERGIELIEFERVERTRAG › korrespondenzpartner](/bo4e/202604/bo/Vertrag#korrespondenzpartner) | [Geschaeftspartner](/bo4e/202604/bo/Geschaeftspartner) | nein | korrespondenzpartner für EDIFACT mapping |
| [ENERGIELIEFERVERTRAG › enFG](/bo4e/202604/bo/Vertrag#enfg) | array | nein | Angaben nach dem Energiefinanzierungsgesetz. Pflicht bei Strom. |
| [ENERGIELIEFERVERTRAG › vertragskonditionen](/bo4e/202604/bo/Vertrag#vertragskonditionen) | [Vertragskonditionen](/bo4e/202604/com/Vertragskonditionen) | nein | Festlegungen zu Laufzeiten und Kündigungsfristen. Details siehe COM Vertragskonditionen |
| [ENERGIELIEFERVERTRAG › vertragspartner2 › boTyp](/bo4e/202604/bo/Geschaeftspartner#botyp) | [Enum BOTyp](/bo4e/202604/enum/BOTyp) | nein | Typ des BO Werte: `ANSPRECHPARTNER`, `AVIS`, `ENERGIEMENGE`, `GESCHAEFTSOBJEKT`, `GESCHAEFTSPARTNER`, `MARKTLOKATION`, `MARKTTEILNEHMER`, `MESSLOKATION`, `ZAEHLER`, `KOSTEN` … (+39) |
| [ENERGIELIEFERVERTRAG › vertragspartner2 › versionStruktur](/bo4e/202604/bo/Geschaeftspartner#versionstruktur) | string | nein | versionStruktur |
| [ENERGIELIEFERVERTRAG › vertragspartner2 › anrede](/bo4e/202604/bo/Geschaeftspartner#anrede) | string | nein | Angabe des Titels der natürlichen Person. Mapping auf identificationParameterAddress.name.title |
| [ENERGIELIEFERVERTRAG › vertragspartner2 › name1](/bo4e/202604/bo/Geschaeftspartner#name1) | string | nein | Angabe des Namens des Kunden. Mapping auf identificationParameterAddress.name.surnames oder, wenn gewerbekennzeichnung = true, auf identificationParameterAddress.name.company |
| [ENERGIELIEFERVERTRAG › vertragspartner2 › name2](/bo4e/202604/bo/Geschaeftspartner#name2) | string | nein | Angabe des Vornamens des Kunden. Mapping auf identificationParameterAddress.name.firstnames |
| [ENERGIELIEFERVERTRAG › vertragspartner2 › gewerbekennzeichnung](/bo4e/202604/bo/Geschaeftspartner#gewerbekennzeichnung) | boolean | nein | Angabe, ob gewerblicher oder privater Kunde. |
| [ENERGIELIEFERVERTRAG › vertragspartner2 › geschaeftspartnerrolle](/bo4e/202604/bo/Geschaeftspartner#geschaeftspartnerrolle) | array | nein | Hier KUNDE. |
| [ENERGIELIEFERVERTRAG › vertragspartner2 › externeReferenzen › exRefName](/bo4e/202604/com/ExterneReferenz#exrefname) | string | nein | Hier »Kundennummer beim Altlieferanten«. Werte: `Kundennummer beim Lieferanten`, `Kundennummer beim Altlieferanten` |
| [ENERGIELIEFERVERTRAG › vertragspartner2 › externeReferenzen › exRefWert](/bo4e/202604/com/ExterneReferenz#exrefwert) | string | nein | Kundennummer des Kunden beim bisherigen Lieferanten (LFA). |
| [NETZNUTZUNGSVERTRAG › boTyp](/bo4e/202604/bo/Vertrag#botyp) | [Enum BOTyp](/bo4e/202604/enum/BOTyp) | nein | Typ des BO Werte: `ANSPRECHPARTNER`, `AVIS`, `ENERGIEMENGE`, `GESCHAEFTSOBJEKT`, `GESCHAEFTSPARTNER`, `MARKTLOKATION`, `MARKTTEILNEHMER`, `MESSLOKATION`, `ZAEHLER`, `KOSTEN` … (+39) |
| [NETZNUTZUNGSVERTRAG › versionStruktur](/bo4e/202604/bo/Vertrag#versionstruktur) | string | nein | obligatory version of the BO4E definition. Currently hard coded to 1 |
| [NETZNUTZUNGSVERTRAG › vertragsart](/bo4e/202604/bo/Vertrag#vertragsart) | string | nein | Hier immer NETZNUTZUNGSVERTRAG. |
| [NETZNUTZUNGSVERTRAG › sparte](/bo4e/202604/bo/Vertrag#sparte) | [Enum Sparte](/bo4e/202604/enum/Sparte) | nein | Unterscheidungsmöglichkeiten für die Sparte. Siehe ENUM Sparte Werte: `STROM`, `GAS`, `FERNWAERME`, `NAHWAERME`, `WASSER`, `ABWASSER` |
| [NETZNUTZUNGSVERTRAG › vertragsbeginn](/bo4e/202604/bo/Vertrag#vertragsbeginn) | string (date-time) | nein | Gibt an, wann der Vertrag beginnt. |
| [NETZNUTZUNGSVERTRAG › vertragsende](/bo4e/202604/bo/Vertrag#vertragsende) | string (date-time) | nein | Gibt an, wann der Vertrag (voraussichtlich) endet oder beendet wurde. |
| [NETZNUTZUNGSVERTRAG › lokationsId](/bo4e/202604/bo/Vertrag#lokationsid) | string | nein | lokationsId |
| [NETZNUTZUNGSVERTRAG › lokationsTyp](/bo4e/202604/bo/Vertrag#lokationstyp) | [Enum Lokationstyp](/bo4e/202604/enum/Lokationstyp) | nein | Gibt an, ob es sich um eine Markt- oder Messlokation handelt Werte: `MALO`, `MELO`, `NELO`, `TECHNISCHE_RESSOURCE`, `STEUERBARE_RESSOURCE`, `TRANCHE`, `MABIS_ZAEHLPUNKT` |
| [NETZNUTZUNGSVERTRAG › gemeinderabatt](/bo4e/202604/bo/Vertrag#gemeinderabatt) | integer | nein | gemeinderabatt für EDIFACT mapping. |
| [NETZNUTZUNGSVERTRAG › vertragskonditionen](/bo4e/202604/bo/Vertrag#vertragskonditionen) | [Vertragskonditionen](/bo4e/202604/com/Vertragskonditionen) | nein | Festlegungen zu Laufzeiten und Kündigungsfristen. Details siehe COM Vertragskonditionen |
| [BILANZIERUNG › boTyp](/bo4e/202604/bo/Bilanzierung#botyp) | [Enum BOTyp](/bo4e/202604/enum/BOTyp) | nein | Typ des BO Werte: `ANSPRECHPARTNER`, `AVIS`, `ENERGIEMENGE`, `GESCHAEFTSOBJEKT`, `GESCHAEFTSPARTNER`, `MARKTLOKATION`, `MARKTTEILNEHMER`, `MESSLOKATION`, `ZAEHLER`, `KOSTEN` … (+39) |
| [BILANZIERUNG › versionStruktur](/bo4e/202604/bo/Bilanzierung#versionstruktur) | string | nein | versionStruktur |
| [BILANZIERUNG › bilanzkreise](/bo4e/202604/bo/Bilanzierung#bilanzkreise) | array | nein | Bilanzkreis |
| [BILANZIERUNG › lastprofile](/bo4e/202604/bo/Bilanzierung#lastprofile) | array | nein | Eine Liste der verwendeten Lastprofile (SLP, SLP/TLP, ALP etc.) |
| [BILANZIERUNG › jahresverbrauchsprognose](/bo4e/202604/bo/Bilanzierung#jahresverbrauchsprognose) | [Menge](/bo4e/202604/com/Menge) | nein | Jahresverbrauchsprognose |
| [BILANZIERUNG › kundenwert](/bo4e/202604/bo/Bilanzierung#kundenwert) | [Menge](/bo4e/202604/com/Menge) | nein | Kundenwert |
| [BILANZIERUNG › fallgruppenzuordnung](/bo4e/202604/bo/Bilanzierung#fallgruppenzuordnung) | [Enum Fallgruppenzuordnung](/bo4e/202604/enum/Fallgruppenzuordnung) | nein | Fallgruppenzuordnung (für gas RLM) Werte: `GABI_RLMmT`, `GABI_RLMoT`, `GABI_RLMNEV` |

## Transaktionsdaten

Der Umschlag der Nachricht. Pflichtfelder müssen beim Trigger-Aufruf gesetzt sein.

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| [ausfuehrungsdatum](/bo4e/202604/cdoc/Transaktionsdaten#ausfuehrungsdatum) | string (date-time) | nein | Zeitpunkt, zu dem die Identifikation stattfinden soll, in UTC (umgerechnet ein Tagesbeginn 00:00 Uhr gesetzlicher deutscher Zeit). Format YYYY-MM-DD'T'HH:mm:ss'Z' |
| [vertragsbeginn](/bo4e/202604/cdoc/Transaktionsdaten#vertragsbeginn) | string (date-time) | nein | Datum zur Anmeldung des Lieferbeginns (DTM+92) in UTC (umgerechnet ein Tagesbeginn 00:00 Uhr gesetzlicher deutscher Zeit). Format YYYY-MM-DD'T'HH:mm:ss'Z'. Mapping auf identificationDateTime |
| [vertragsende](/bo4e/202604/cdoc/Transaktionsdaten#vertragsende) | string (date-time) | nein | Kündigung zum fixen Termin (DTM+93) in UTC (umgerechnet ein Tagesbeginn 00:00 Uhr gesetzlicher deutscher Zeit). Format YYYY-MM-DD'T'HH:mm:ss'Z'. Mapping auf identificationDateTime |
| [endezumtermin](/bo4e/202604/cdoc/Transaktionsdaten#endezumtermin) | string (date-time) | nein | Kündigung zum nächstmöglichen Termin (DTM+471) ab diesem Zeitpunkt, in UTC (umgerechnet ein Tagesbeginn 00:00 Uhr gesetzlicher deutscher Zeit). Format YYYY-MM-DD'T'HH:mm:ss'Z' |
| [transaktionsgrund](/bo4e/202604/cdoc/Transaktionsdaten#transaktionsgrund) | string | **ja** | Transaktionsgrund der Anmeldung: E01 Ein-/Auszug (Umzug), E03 Wechsel. |
| [transaktionsgrundergaenzung](/bo4e/202604/cdoc/Transaktionsdaten#transaktionsgrundergaenzung) | string | nein | Transaktionsgrundergänzung der Anmeldung: ZW3 erzeugende Marktlokation, ZW4 verbrauchende Marktlokation, ZW5 Tranche, ZW6 pauschale Marktlokation, ZW7 gemessene Marktlokation, ZAP ruhende Marktlokation. Pflicht bei Strom. |
| [transaktionsgrundergaenzungBefristeteAnmeldung](/bo4e/202604/cdoc/Transaktionsdaten#transaktionsgrundergaenzungbefristeteanmeldung) | string | nein | Transaktionsgrundergänzung der befristeten Anmeldung: E01 Ein-/Auszug (Umzug), E03 Wechsel. |
| [sparte](/bo4e/202604/cdoc/Transaktionsdaten#sparte) | [Enum Sparte](/bo4e/202604/enum/Sparte) | **ja** | STROM oder GAS; sie entscheidet, welche Nachrichten der Prozess sendet. Werte: `STROM`, `GAS`, `FERNWAERME`, `NAHWAERME`, `WASSER`, `ABWASSER` |
| [identifikationslogik](/bo4e/202604/cdoc/Transaktionsdaten#identifikationslogik) | string | nein | IMD+Z36: Z12 mit Marktlokation, Z13 ohne Marktlokation. |
| [absender › rollencodenummer](/bo4e/202604/bo/Marktteilnehmer#rollencodenummer) | string | **ja** | Eigene Marktpartner-ID. |
| [absender › rollencodetyp](/bo4e/202604/bo/Marktteilnehmer#rollencodetyp) | [Enum Rollencodetyp](/bo4e/202604/enum/Rollencodetyp) | **ja** | Gibt den Typ des Codes an. Werte: `BDEW`, `GS1`, `GLN`, `DVGW` |
| [absender › marktrolle](/bo4e/202604/bo/Marktteilnehmer#marktrolle) | [Enum Marktrolle](/bo4e/202604/enum/Marktrolle) | nein | Gibt im Klartext die Bezeichnung der Marktrolle an. Werte: `NB`, `LF`, `MSB`, `MSBA`, `GMSB`, `MDL`, `DL`, `BKV`, `UENB`, `KUNDE-SELBST-NN` … (+9) |
| [empfaenger › rollencodenummer](/bo4e/202604/bo/Marktteilnehmer#rollencodenummer) | string | **ja** | Marktpartner-ID des Netzbetreibers. |
| [empfaenger › rollencodetyp](/bo4e/202604/bo/Marktteilnehmer#rollencodetyp) | [Enum Rollencodetyp](/bo4e/202604/enum/Rollencodetyp) | **ja** | Gibt den Typ des Codes an. Werte: `BDEW`, `GS1`, `GLN`, `DVGW` |
| [empfaenger › marktrolle](/bo4e/202604/bo/Marktteilnehmer#marktrolle) | [Enum Marktrolle](/bo4e/202604/enum/Marktrolle) | nein | Gibt im Klartext die Bezeichnung der Marktrolle an. Werte: `NB`, `LF`, `MSB`, `MSBA`, `GMSB`, `MDL`, `DL`, `BKV`, `UENB`, `KUNDE-SELBST-NN` … (+9) |
| [beteiligterMarktpartner › rollencodenummer](/bo4e/202604/bo/Marktteilnehmer#rollencodenummer) | string | nein | Marktpartner-ID des bisherigen Lieferanten. |
| [beteiligterMarktpartner › rollencodetyp](/bo4e/202604/bo/Marktteilnehmer#rollencodetyp) | [Enum Rollencodetyp](/bo4e/202604/enum/Rollencodetyp) | nein | Gibt den Typ des Codes an. Werte: `BDEW`, `GS1`, `GLN`, `DVGW` |
| [beteiligterMarktpartner › marktrolle](/bo4e/202604/bo/Marktteilnehmer#marktrolle) | [Enum Marktrolle](/bo4e/202604/enum/Marktrolle) | nein | Gibt im Klartext die Bezeichnung der Marktrolle an. Werte: `NB`, `LF`, `MSB`, `MSBA`, `GMSB`, `MDL`, `DL`, `BKV`, `UENB`, `KUNDE-SELBST-NN` … (+9) |

## Zusatzdaten

`eventname` ist auf **ECS_LIEFERBEGINN** festgelegt. Dieser Wert bleibt auch in der englischen Fassung deutsch, weil Camunda darüber korreliert.

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `prozessId` | string | **ja** | ID des Dokuments oder Belegs im Backend. |
| `eventname` | const `ECS_LIEFERBEGINN` | **ja** | — |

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

## Standardbausteine

Die Einzelschritte gibt es auch als Standardereignisse der Marktrolle LF:

- [START_MALOIDENT](/schnittstellen/202604/trigger/events/LF-START_MALOIDENT) — MaloIdent
- [START_KUENDIGUNG](/schnittstellen/202604/trigger/events/LF-START_KUENDIGUNG) — Kündigung
- [START_LIEFERBEGINN](/schnittstellen/202604/trigger/events/LF-START_LIEFERBEGINN) — Anmeldung (Lieferbeginn)

Der Name steht als Wert des Feldes `eventname` im Enum [EventName](/bo4e/202604/cdoc/EventName).
