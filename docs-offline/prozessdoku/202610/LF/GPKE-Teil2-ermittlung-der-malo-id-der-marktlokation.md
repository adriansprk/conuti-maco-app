# Ermittlung der MaLo-ID der Marktlokation — Sicht LF

<Kopf rolle="LF" beteiligter="LF" festlegung="GPKE" dokument="GPKE Teil 2" kapitel="1.1.2" sparte="Strom" schritte={2} suchtitel="Ermittlung der MaLo-ID der Marktlokation — Sicht LF · GPKE Teil 2 · Formatversion 202610" abschnitte={[{"id": "abschnitt-ablauf", "label": "Prozessablauf"}, {"id": "abschnitt-schritte", "label": "Prozessschritte"}, {"id": "abschnitt-informationen", "label": "Prozess-Informationen"}, {"id": "abschnitt-sichten", "label": "Andere Sichten des Prozesses"}]} />

<Kurzfassung>

Der LF fragt beim NB die MaLo-ID der Marktlokation an. Der LF gibt dabei Informationen an, die zur Identifikation der Marktlokation dienen. Der NB prüft die Anfrage und meldet dem LF im Erfolgsfall die MaLo-ID der Marktlokation sowie ergänzende Informationen zurück.

</Kurzfassung>

<a id="abschnitt-ablauf"></a>

## Prozessablauf aus Sicht des LF

<Systembild svg={"<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 1004 462\" width=\"1004\" height=\"462\" role=\"img\" aria-labelledby=\"sb-title\" class=\"maco-systembild\">\n<title id=\"sb-title\">Systembild: Ermittlung der MaLo-ID der Marktlokation aus Sicht LF</title>\n<defs><marker id=\"sb-arrow\" viewBox=\"0 0 14 14\" refX=\"13\" refY=\"7\" markerWidth=\"7\" markerHeight=\"7\" orient=\"auto-start-reverse\"><path d=\"M0 0 L14 7 L0 14 z\" fill=\"var(--prn-label-2, #424245)\"/></marker></defs>\n<rect class=\"sb-lane-kopf\" x=\"16\" y=\"12\" width=\"232\" height=\"46\" rx=\"10\" fill=\"var(--prn-bg-elevated, #f5f5f7)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"132\" y=\"40\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"500\" fill=\"var(--prn-label, #1d1d1f)\">Backend-System des Kunden</text>\n<rect class=\"sb-lane-kopf\" x=\"398\" y=\"12\" width=\"264\" height=\"46\" rx=\"10\" fill=\"var(--prn-accent-soft, #e4f2eb)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"530\" y=\"40\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"600\" fill=\"var(--prn-label, #1d1d1f)\">MACO APP · LF</text>\n<rect class=\"sb-lane-kopf\" x=\"812\" y=\"12\" width=\"176\" height=\"46\" rx=\"10\" fill=\"var(--prn-bg-elevated, #f5f5f7)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"900\" y=\"40\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"500\" fill=\"var(--prn-label, #1d1d1f)\">Marktpartner</text>\n<line x1=\"323\" y1=\"58\" x2=\"323\" y2=\"450\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1\" stroke-dasharray=\"4 4\"/>\n<line x1=\"737\" y1=\"58\" x2=\"737\" y2=\"450\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1\" stroke-dasharray=\"4 4\"/>\n<rect class=\"sb-kasten sb-trigger\" x=\"432\" y=\"80\" width=\"196\" height=\"33\" rx=\"8\" fill=\"var(--prn-accent-soft, #e4f2eb)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"530\" y=\"100\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">Prozessauslöser empfangen</text>\n<rect class=\"sb-kasten sb-backend sb-trigger\" x=\"34\" y=\"80\" width=\"196\" height=\"33\" rx=\"8\" fill=\"var(--prn-bg-elevated, #f5f5f7)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"132\" y=\"100\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">START_MALOIDENT</text>\n<line x1=\"230\" y1=\"96\" x2=\"432\" y2=\"96\" stroke=\"var(--prn-blue, #0071e3)\" stroke-width=\"1.6\" stroke-dasharray=\"6 3\" marker-end=\"url(#sb-arrow)\"/>\n<text x=\"331\" y=\"88\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">API</text>\n<rect class=\"sb-kasten sb-ausgehend\" x=\"432\" y=\"144\" width=\"196\" height=\"48\" rx=\"8\" fill=\"var(--prn-accent-soft, #e4f2eb)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"530\" y=\"164\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">1. Ermittlung der MaLo-ID</text>\n<text x=\"530\" y=\"179\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">der Marktlokation</text>\n<line class=\"sb-fluss\" x1=\"530\" y1=\"113\" x2=\"530\" y2=\"144\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1.4\" marker-end=\"url(#sb-arrow)\"/>\n<g class=\"sb-akteur\" stroke=\"var(--prn-label-2, #424245)\" stroke-width=\"1.4\" fill=\"none\"><circle cx=\"900\" cy=\"150\" r=\"5\"/><line x1=\"900\" y1=\"155\" x2=\"900\" y2=\"167\"/><line x1=\"893\" y1=\"159\" x2=\"907\" y2=\"159\"/><line x1=\"900\" y1=\"167\" x2=\"894\" y2=\"177\"/><line x1=\"900\" y1=\"167\" x2=\"906\" y2=\"177\"/></g>\n<text x=\"900\" y=\"199\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">NB</text>\n<line x1=\"628\" y1=\"168\" x2=\"878\" y2=\"168\" stroke=\"var(--prn-accent, #2f7d5c)\" stroke-width=\"1.6\" stroke-dasharray=\"6 3\" marker-end=\"url(#sb-arrow)\"/>\n<text x=\"753\" y=\"160\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">API</text>\n<rect class=\"sb-kasten sb-fortschreiben\" x=\"432\" y=\"227\" width=\"196\" height=\"33\" rx=\"8\" fill=\"var(--prn-accent-soft, #e4f2eb)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"530\" y=\"247\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">Vorgang fortschreiben</text>\n<line class=\"sb-fluss\" x1=\"530\" y1=\"192\" x2=\"530\" y2=\"227\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1.4\" marker-end=\"url(#sb-arrow)\"/>\n<rect class=\"sb-kasten sb-backend sb-fortschreiben\" x=\"34\" y=\"227\" width=\"196\" height=\"33\" rx=\"8\" fill=\"var(--prn-bg-elevated, #f5f5f7)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"132\" y=\"247\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">Prozessdaten aktualisieren</text>\n<line x1=\"432\" y1=\"243\" x2=\"230\" y2=\"243\" stroke=\"var(--prn-blue, #0071e3)\" stroke-width=\"1.6\" stroke-dasharray=\"6 3\" marker-end=\"url(#sb-arrow)\"/>\n<text x=\"331\" y=\"235\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">API</text>\n<rect class=\"sb-kasten sb-eingehend\" x=\"432\" y=\"291\" width=\"196\" height=\"33\" rx=\"8\" fill=\"var(--prn-accent-soft, #e4f2eb)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"530\" y=\"311\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">2. Rückmeldung auf Anfrage</text>\n<line class=\"sb-fluss\" x1=\"530\" y1=\"260\" x2=\"530\" y2=\"291\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1.4\" marker-end=\"url(#sb-arrow)\"/>\n<g class=\"sb-akteur\" stroke=\"var(--prn-label-2, #424245)\" stroke-width=\"1.4\" fill=\"none\"><circle cx=\"900\" cy=\"289\" r=\"5\"/><line x1=\"900\" y1=\"294\" x2=\"900\" y2=\"306\"/><line x1=\"893\" y1=\"298\" x2=\"907\" y2=\"298\"/><line x1=\"900\" y1=\"306\" x2=\"894\" y2=\"316\"/><line x1=\"900\" y1=\"306\" x2=\"906\" y2=\"316\"/></g>\n<text x=\"900\" y=\"338\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">NB</text>\n<line x1=\"878\" y1=\"307\" x2=\"628\" y2=\"307\" stroke=\"var(--prn-label-2, #424245)\" stroke-width=\"1.6\" stroke-dasharray=\"6 3\" marker-end=\"url(#sb-arrow)\"/>\n<text x=\"753\" y=\"299\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">API</text>\n<rect class=\"sb-kasten sb-fortschreiben\" x=\"432\" y=\"374\" width=\"196\" height=\"33\" rx=\"8\" fill=\"var(--prn-accent-soft, #e4f2eb)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"530\" y=\"394\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">Vorgang fortschreiben</text>\n<line class=\"sb-fluss\" x1=\"530\" y1=\"324\" x2=\"530\" y2=\"374\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1.4\" marker-end=\"url(#sb-arrow)\"/>\n<rect class=\"sb-kasten sb-backend sb-fortschreiben\" x=\"34\" y=\"374\" width=\"196\" height=\"33\" rx=\"8\" fill=\"var(--prn-bg-elevated, #f5f5f7)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"132\" y=\"394\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">Prozessdaten aktualisieren</text>\n<line x1=\"432\" y1=\"390\" x2=\"230\" y2=\"390\" stroke=\"var(--prn-blue, #0071e3)\" stroke-width=\"1.6\" stroke-dasharray=\"6 3\" marker-end=\"url(#sb-arrow)\"/>\n<text x=\"331\" y=\"382\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">API</text>\n</svg>"} gesamt={"<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 730 424\" width=\"730\" height=\"424\" role=\"img\" aria-labelledby=\"sd-title\" class=\"maco-sequence\">\n<title id=\"sd-title\">Sequenzdiagramm: Ermittlung der MaLo-ID der Marktlokation aus Sicht LF</title>\n<defs><marker id=\"sd-arrow\" viewBox=\"0 0 14 14\" refX=\"13\" refY=\"7\" markerWidth=\"7\" markerHeight=\"7\" orient=\"auto-start-reverse\"><path d=\"M0 0 L14 7 L0 14 z\" fill=\"var(--prn-label-2, #424245)\"/></marker></defs>\n<rect x=\"16\" y=\"12\" width=\"210\" height=\"52\" rx=\"10\" fill=\"var(--prn-bg-elevated, #f5f5f7)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"121\" y=\"43\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"500\" fill=\"var(--prn-label, #1d1d1f)\">Backend (Kunde)</text>\n<line x1=\"121\" y1=\"64\" x2=\"121\" y2=\"412\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1\" stroke-dasharray=\"4 4\"/>\n<rect x=\"260\" y=\"12\" width=\"210\" height=\"52\" rx=\"10\" fill=\"var(--prn-accent-soft, #e4f2eb)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"365\" y=\"43\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"600\" fill=\"var(--prn-label, #1d1d1f)\">MACO APP · LF</text>\n<line x1=\"365\" y1=\"64\" x2=\"365\" y2=\"412\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1\" stroke-dasharray=\"4 4\"/>\n<rect x=\"504\" y=\"12\" width=\"210\" height=\"52\" rx=\"10\" fill=\"var(--prn-bg-elevated, #f5f5f7)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"609\" y=\"43\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"500\" fill=\"var(--prn-label, #1d1d1f)\">NB</text>\n<line x1=\"609\" y1=\"64\" x2=\"609\" y2=\"412\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1\" stroke-dasharray=\"4 4\"/>\n<line x1=\"121\" y1=\"90\" x2=\"365\" y2=\"90\" stroke=\"var(--prn-blue, #0071e3)\" stroke-width=\"1.6\" marker-end=\"url(#sd-arrow)\" stroke-dasharray=\"6 3\"/>\n<text x=\"243\" y=\"81\" text-anchor=\"middle\" font-size=\"12.5\" fill=\"var(--prn-label, #1d1d1f)\">START_MALOIDENT</text>\n<text x=\"243\" y=\"105\" text-anchor=\"middle\" font-size=\"11\" fill=\"var(--prn-label-2, #424245)\">Trigger-Event</text>\n<line x1=\"365\" y1=\"152\" x2=\"609\" y2=\"152\" stroke=\"var(--prn-accent, #2f7d5c)\" stroke-width=\"1.6\" marker-end=\"url(#sd-arrow)\"/>\n<text x=\"487\" y=\"143\" text-anchor=\"middle\" font-size=\"12.5\" fill=\"var(--prn-label, #1d1d1f)\">1. Ermittlung der MaLo-ID der Marktlokation</text>\n<text x=\"487\" y=\"167\" text-anchor=\"middle\" font-size=\"11\" fill=\"var(--prn-label-2, #424245)\">API</text>\n<line x1=\"365\" y1=\"214\" x2=\"121\" y2=\"214\" stroke=\"var(--prn-blue, #0071e3)\" stroke-width=\"1.6\" marker-end=\"url(#sd-arrow)\" stroke-dasharray=\"6 3\"/>\n<text x=\"243\" y=\"205\" text-anchor=\"middle\" font-size=\"12.5\" fill=\"var(--prn-label, #1d1d1f)\">Vorgang fortschreiben</text>\n<text x=\"243\" y=\"229\" text-anchor=\"middle\" font-size=\"11\" fill=\"var(--prn-label-2, #424245)\">Prozessdaten aktualisieren</text>\n<line x1=\"609\" y1=\"276\" x2=\"365\" y2=\"276\" stroke=\"var(--prn-label-2, #424245)\" stroke-width=\"1.6\" marker-end=\"url(#sd-arrow)\"/>\n<text x=\"487\" y=\"267\" text-anchor=\"middle\" font-size=\"12.5\" fill=\"var(--prn-label, #1d1d1f)\">2. Rückmeldung auf Anfrage</text>\n<text x=\"487\" y=\"291\" text-anchor=\"middle\" font-size=\"11\" fill=\"var(--prn-label-2, #424245)\">API · E_0594</text>\n<text x=\"487\" y=\"304\" text-anchor=\"middle\" font-size=\"11\" fill=\"var(--prn-label-2, #424245)\">E_0594 — Anfrage vom LF prüfen</text>\n<line x1=\"365\" y1=\"338\" x2=\"121\" y2=\"338\" stroke=\"var(--prn-blue, #0071e3)\" stroke-width=\"1.6\" marker-end=\"url(#sd-arrow)\" stroke-dasharray=\"6 3\"/>\n<text x=\"243\" y=\"329\" text-anchor=\"middle\" font-size=\"12.5\" fill=\"var(--prn-label, #1d1d1f)\">Vorgang fortschreiben</text>\n<text x=\"243\" y=\"353\" text-anchor=\"middle\" font-size=\"11\" fill=\"var(--prn-label-2, #424245)\">Prozessdaten aktualisieren</text>\n</svg>"} titel="LF" />

<a id="abschnitt-schritte"></a>

## Prozessschritte

<Schritt nr="1" anker="schritt-1" richtung="ausgehend" kopf={{"links": {"label": "LF", "eigen": true}, "rechts": {"label": "NB"}}}>

### Ermittlung der MaLo-ID der Marktlokation

<Schrittskizze sicht={{"label": "LF"}} zeilen={[{"art": "ausloeser", "werte": ["START_MALOIDENT"]}, {"art": "senden", "label": "NB", "weg": "API", "nachrichten": []}, {"art": "fortschreiben"}]} />

<div data-teil="pruefis">

**Übertragung** API API00003 · `/maloID/request/`

</div>

**Ablauf**

<div data-ablauf>

<Stepper>
<ol>

<li data-teil="ausloeser">

**Prozessauslöser** [`START_MALOIDENT`](/api/202610/ausloeser-lf/start-maloident) <OpenPlaygroundButton server={"https://api.macoapp.de"} url={"/inbound"} method={"post"} defaultBody={"{\n  \"transaktionsdaten\": {\n    \"absender\": {\n      \"rollencodenummer\": \"<rollencodenummer>\"\n    },\n    \"ausfuehrungsdatum\": \"<ausfuehrungsdatum>\",\n    \"empfaenger\": {\n      \"marktrolle\": \"<marktrolle: NB | LF | MSB | MSBA | GMSB | MDL | …>\",\n      \"rollencodenummer\": \"<rollencodenummer>\"\n    }\n  },\n  \"zusatzdaten\": {\n    \"eventname\": \"START_MALOIDENT\",\n    \"prozessId\": \"<prozessId>\"\n  }\n}"} security={[{"bearer": []}]}>Ausprobieren</OpenPlaygroundButton>

Das Backend stößt diesen Schritt mit diesem Ereignis an.

</li>

<li data-teil="nachricht">

Nachricht an **NB** · API

</li>

<li data-teil="schnittstelle" data-art="fortschreiben">

**Schreibende Schnittstelle**
- Vorgang fortgeschrieben — [Prozessdaten aktualiseren](/api/202610/backend-schreiben-lf/updateprocessdata#prozessdaten-aktualiseren) `POST /updateProcessData` <OpenPlaygroundButton server={"https://mock.macoapp.de"} url={"/updateProcessData"} method={"post"} queryParams={[{"name": "command", "isRequired": false, "defaultValue": "AKTUALISIEREN_PROZESSDATEN", "type": "string"}]} security={[{"bearer": []}]}>Ausprobieren</OpenPlaygroundButton>

Schreibt den bestehenden Vorgang im Backend fort, nachdem die Nachricht erstellt ist.

</li>

</ol>
</Stepper>

</div>

</Schritt>

<Schritt nr="2" anker="schritt-2" richtung="eingehend" kopf={{"links": {"label": "LF", "eigen": true}, "rechts": {"label": "NB"}}}>

### Rückmeldung auf Anfrage

<Schrittskizze sicht={{"label": "LF"}} zeilen={[{"art": "empfangen", "label": "NB", "weg": "API", "nachrichten": []}, {"art": "fortschreiben"}]} />

<div data-teil="pruefis">

**Übertragung** API API00003 · `/maloId/dataForMarketLocationNegative/` · API API00003 · `/maloId/dataForMarketLocationPositive/`

</div>

**Ablauf**

<div data-ablauf>

<Stepper>
<ol>

<li data-teil="nachricht">

Nachricht von **NB** · API

<div data-teil="antwortbaum">

**Antwort nach Entscheidungsbaum**
- — → [E_0594](/referenz/202610/ebd/E_0594) · NB · Anfrage vom LF prüfen

</div>

</li>

<li data-teil="schnittstelle" data-art="fortschreiben">

**Schreibende Schnittstelle**
- Vorgang fortgeschrieben — [Prozessdaten aktualiseren](/api/202610/backend-schreiben-lf/updateprocessdata#prozessdaten-aktualiseren) `POST /updateProcessData` <OpenPlaygroundButton server={"https://mock.macoapp.de"} url={"/updateProcessData"} method={"post"} queryParams={[{"name": "command", "isRequired": false, "defaultValue": "AKTUALISIEREN_PROZESSDATEN", "type": "string"}]} defaultBody={"{\n  \"data\": {\n    \"transaktionsdaten\": {\n      \"absender\": {\n        \"rollencodenummer\": \"9900936000002\"\n      },\n      \"antwortstatus\": \"A10\",\n      \"antwortstatusCodeliste\": \"E_0594\",\n      \"beteiligterMarktpartner\": {\n        \"boTyp\": \"MARKTTEILNEHMER\",\n        \"marktrolle\": \"NB\",\n        \"rollencodenummer\": \"9900987654321\",\n        \"versionStruktur\": \"1\"\n      },\n      \"empfaenger\": {\n        \"rollencodenummer\": \"9904000000005\"\n      },\n      \"freitext\": {\n        \"freitext1\": \"Ich bin ein Freitext\"\n      },\n      \"idempodenzschluessel\": \"f81d4fae-7dec-11d0-a765-00a0c91e6bf6\",\n      \"nachrichtendatum\": \"2023-08-01T12:30:00Z\",\n      \"pruefidentifikator\": \"03003\",\n      \"vorgangsnummer\": \"f81d4fae-7dec-11d0-a765-00a0c91e6bf6\",\n      \"vorgangsreferenznummer\": \"f81d4fae-7dec-11d0-a765-00a0c91e6bf7\"\n    },\n    \"zusatzdaten\": {\n      \"referenzProzessId\": \"00505688-E4A2-1EDF-A0C2-C81842E2515E\",\n      \"targetBusinessKey\": \"f81d4fae-7dec-11d0-a765-00a0c91e6bf6\"\n    }\n  }\n}"} examples={[{"mediaType": "application/json", "examples": [{"name": "03003", "summary": "03003 — /maloId/dataForMarketLocationNegative/", "value": {"data": {"transaktionsdaten": {"vorgangsnummer": "f81d4fae-7dec-11d0-a765-00a0c91e6bf6", "nachrichtendatum": "2023-08-01T12:30:00Z", "idempodenzschluessel": "f81d4fae-7dec-11d0-a765-00a0c91e6bf6", "vorgangsreferenznummer": "f81d4fae-7dec-11d0-a765-00a0c91e6bf7", "antwortstatusCodeliste": "E_0594", "antwortstatus": "A10", "freitext": {"freitext1": "Ich bin ein Freitext"}, "beteiligterMarktpartner": {"boTyp": "MARKTTEILNEHMER", "versionStruktur": "1", "marktrolle": "NB", "rollencodenummer": "9900987654321"}, "absender": {"rollencodenummer": "9900936000002"}, "empfaenger": {"rollencodenummer": "9904000000005"}, "pruefidentifikator": "03003"}, "zusatzdaten": {"referenzProzessId": "00505688-E4A2-1EDF-A0C2-C81842E2515E", "targetBusinessKey": "f81d4fae-7dec-11d0-a765-00a0c91e6bf6"}}}}, {"name": "03002", "summary": "03002 — /maloId/dataForMarketLocationPositive/", "value": {"data": {"stammdaten": {"MARKTLOKATION": [{"boTyp": "MARKTLOKATION", "versionStruktur": "1", "marktlokationsId": "57685676748", "energierichtung": "EINSP", "messtechnischeEinordnung": "IMS", "marktlokationsTyp": [{"typ": "STANDARD_MARKTLOKATION", "gueltigAb": "2023-08-01T22:00:00Z", "gueltigBis": "2023-09-01T22:00:00Z"}, {"typ": "RUHENDE_MARKTLOKATION", "gueltigAb": "2023-09-01T22:00:00Z", "gueltigBis": "2023-10-01T22:00:00Z"}, {"typ": "KUNDENANLAGE", "gueltigAb": "2023-10-01T22:00:00Z", "gueltigBis": "2023-11-01T22:00:00Z"}], "marktrollen": [{"boTyp": "MARKTTEILNEHMER", "versionStruktur": "1", "rollencodenummer": "9800172600001", "marktrolle": "NB", "zuordnungVon": "2023-09-01T22:00:00Z", "zuordnungBis": "2023-10-01T22:00:00Z"}, {"boTyp": "MARKTTEILNEHMER", "versionStruktur": "1", "rollencodenummer": "9800172600002", "marktrolle": "MSB", "zuordnungVon": "2023-09-01T22:00:00Z", "zuordnungBis": "2023-10-01T22:00:00Z"}, {"boTyp": "MARKTTEILNEHMER", "versionStruktur": "1", "rollencodenummer": "9800172600003", "marktrolle": "UENB", "zuordnungVon": "2023-09-01T22:00:00Z", "zuordnungBis": "2023-10-01T22:00:00Z"}, {"boTyp": "MARKTTEILNEHMER", "versionStruktur": "1", "rollencodenummer": "9800172600004", "marktrolle": "LF", "zuordnungVon": "2023-09-01T22:00:00Z", "zuordnungBis": "2023-10-01T22:00:00Z"}], "lokationsadresse": {"postleitzahl": "10117", "ort": "Musterstadt", "strasse": "Musterstraße", "hausnummer": "1", "adresszusatz": "Beispieldaten", "landescode": "DE"}, "katasterinformation": {"gemarkung_flur": "Eine Gemarkung", "flurstueck": "Ein Stueck", "flurstueckNummer": "123"}, "geokoordinaten": {"breitengrad": "48.1351", "laengengrad": "11.5820", "ostwert": "692200", "nordwert": "5334180", "zone": "UTMZone31", "hochwert": "5334010", "rechtswert": "4481220"}}], "BILANZIERUNG": [{"boTyp": "BILANZIERUNG", "versionStruktur": "1", "wahlrechtPrognosegrundlage": "DURCH_LF"}], "TRANCHE": [{"boTyp": "TRANCHE", "versionStruktur": "1", "tranchenId": "57685676742", "bildungTranchengroesse": "PROZENTUAL", "aufteilungsmenge": {"wert": 12.5, "einheit": "PROZENT"}, "marktrollen": [{"boTyp": "MARKTTEILNEHMER", "versionStruktur": "1", "rollencodenummer": "9800172600005", "marktrolle": "LF", "zuordnungVon": "2023-09-01T22:00:00Z", "zuordnungBis": "2023-10-01T22:00:00Z"}]}], "MESSLOKATION": [{"boTyp": "MESSLOKATION", "versionStruktur": "1", "messlokationsId": "DE00014545768S0000000000000003054", "marktrollen": [{"boTyp": "MARKTTEILNEHMER", "versionStruktur": "1", "rollencodenummer": "9800172600005", "marktrolle": "MSB", "zuordnungVon": "2023-09-01T22:00:00Z", "zuordnungBis": "2023-10-01T22:00:00Z"}]}], "ENERGIELIEFERVERTRAG": [{"boTyp": "VERTRAG", "versionStruktur": "1", "vertragsart": "ENERGIELIEFERVERTRAG", "vertragspartner2": [{"boTyp": "GESCHAEFTSPARTNER", "versionStruktur": "1", "anrede": "Frau", "name1": "Musterfrau", "name2": "Erika", "gewerbekennzeichnung": false, "geschaeftspartnerrolle": ["KUNDE"]}]}], "TECHNISCHE_RESSOURCE": [{"boTyp": "TECHNISCHE_RESSOURCE", "versionStruktur": "1", "ressourcenId": "D417MLM8164"}], "STEUERBARE_RESSOURCE": [{"boTyp": "STEUERBARE_RESSOURCE", "versionStruktur": "1", "ressourcenId": "C81641SBT77", "marktrollen": [{"boTyp": "MARKTTEILNEHMER", "versionStruktur": "1", "marktrolle": "MSB", "rollencodenummer": "9980000000026", "zuordnungVon": "2023-09-01T22:00:00Z", "zuordnungBis": "2023-10-01T22:00:00Z"}]}], "NETZLOKATION": [{"boTyp": "NETZLOKATION", "versionStruktur": "1", "netzlokationsId": "E1688117482", "marktrollen": [{"boTyp": "MARKTTEILNEHMER", "versionStruktur": "1", "marktrolle": "MSB", "rollencodenummer": "9980000000029", "zuordnungVon": "2023-09-01T22:00:00Z", "zuordnungBis": "2023-10-01T22:00:00Z"}]}]}, "transaktionsdaten": {"vorgangsnummer": "f81d4fae-7dec-11d0-a765-00a0c91e6bf6", "nachrichtendatum": "2023-08-01T12:30:00Z", "idempodenzschluessel": "f81d4fae-7dec-11d0-a765-00a0c91e6bf6", "vorgangsreferenznummer": "f81d4fae-7dec-11d0-a765-00a0c91e6bf7", "absender": {"rollencodenummer": "9900936000002"}, "empfaenger": {"rollencodenummer": "9904000000005"}, "pruefidentifikator": "03002"}, "zusatzdaten": {"referenzProzessId": "00505688-E4A2-1EDF-A0C2-C81842E2515E", "targetBusinessKey": "f81d4fae-7dec-11d0-a765-00a0c91e6bf6"}}}}]}]} security={[{"bearer": []}]}>Ausprobieren</OpenPlaygroundButton>

Schreibt den bestehenden Vorgang im Backend mit den Daten der eingegangenen Nachricht fort.

</li>

</ol>
</Stepper>

</div>

</Schritt>

<details>
<summary>Entscheidungsbäume dieses Prozesses</summary>

| EBD | Name |
|---|---|
| [E_0594](/referenz/202610/ebd/E_0594) | Anfrage vom LF prüfen |

</details>

<a id="abschnitt-informationen"></a>

## Prozess-Informationen

Wortlaut der Lesefassung, Steckbrief Kap. 1.1.1, S. 5.

<Stepper>
<ol>

<li data-blatt="vorbedingungen">

### Vorbedingungen

- Im Fall einer verbrauchenden Marktlokation: Der LF besitzt die Vollmacht des Letztverbrauchers in dessen Namen die Anfrage vornehmen zu dürfen.
- Im Fall einer erzeugenden Marktlokation bzw. einer Tranche: Der LF besitzt die Vollmacht des EZ in dessen Namen die Anfrage vornehmen zu dürfen.

</li>

<li data-blatt="ergebnisse">

### Ergebnisse

Der LF kann bei Bedarf den
- Use-Case „[Kündigung](/prozessdoku/202610/LF--LFA/GPKE-Teil2-kuendigung)“
- Use-Case „[Lieferbeginn](/prozessdoku/202610/LF--LFA/GPKE-Teil2-lieferbeginn)“
- Use-Case „[Geschäftsdatenanfrage](/prozessdoku/202610/LF/GPKE-Teil4-geschaeftsdatenanfrage)“ starten.

</li>

<li data-blatt="fehlerfall">

### Fehlerfall

#### Ergebnis im Fehlerfall

Der LF geht mit dem Letztverbraucher bzw. EZ in ein bilaterales Clearing, ggf. startet der LF den Use-Case erneut.

#### Fehlerfälle

Die Marktlokation kann nicht oder nicht eindeutig durch den NB identifiziert werden

</li>

<li data-blatt="anforderungen">

### Weitere Anforderungen

Dieser Use-Case ist über API-Webdienste zu realisieren.

</li>

<li data-blatt="anlass">

### Anlass

- Dem LF liegen die MaLo-ID der Marktlokation oder ergänzende Informationen wie z.B. die Malo-ID der Tranche nicht vor, um bei Bedarf den
  - Use-Case „[Kündigung](/prozessdoku/202610/LF--LFA/GPKE-Teil2-kuendigung)“
  - Use-Case „[Lieferbeginn](/prozessdoku/202610/LF--LFA/GPKE-Teil2-lieferbeginn)“
  - Use-Case „[Geschäftsdatenanfrage](/prozessdoku/202610/LF/GPKE-Teil4-geschaeftsdatenanfrage)“ zu starten.

</li>

<li data-blatt="erste-nachricht">

### Erste Nachricht

Der Beteiligte dieser Seite sendet selbst: „Ermittlung der MaLo-ID der Marktlokation“ an **NB** (Schritt 1).

</li>

<li data-blatt="ziel">

### Ziel

Dem LF liegen die MaLo-ID der Marktlokation sowie ergänzende Informationen (z.B. MaLo-ID der Tranche) vom NB vor.

</li>

</ol>
</Stepper>

<a id="abschnitt-sichten"></a>

## Andere Sichten des Prozesses

Derselbe Prozess, aus den Augen der anderen Beteiligten: dieselben Schritte, jeweils aus deren Sicht gelesen.

- [Sicht NB](/prozessdoku/202610/NB/GPKE-Teil2-ermittlung-der-malo-id-der-marktlokation) — NB

<Hinweisbereich>

*Die Schritte sind die **möglichen** Nachrichten dieses Prozesses, keine Abfolge — die Quelle führt weder Bedingungen noch Alternativen. Das Kästchen am Schritt nennt links die eigene Sicht: **←** empfängt sie, **→** sendet sie. Zugeklappte Schritte laufen zwischen anderen Marktpartnern.*

Zu den Prüfidentifikatoren dieser Schritte liegt kein Testfall im Testbestand; der Knopf »Ausprobieren« der schreibenden Schnittstelle bietet deshalb keinen Rumpf an.

Betrifft: [1](#schritt-1)

</Hinweisbereich>
