# ECS_LIEFERBEGINN: Lieferantenwechsel in 24 Stunden

<Kopf rolle="LF" beteiligter="LF" festlegung="ECS" dokument="Steuerprozesse nach Kundenanforderung" kapitel="" sparte="Strom und Gas" schritte={6} suchtitel="ECS_LIEFERBEGINN: Lieferantenwechsel in 24 Stunden — Marktrolle LF · Steuerprozesse nach Kundenanforderung (FV 202610)" abschnitte={[{"id": "abschnitt-ablauf", "label": "Prozessablauf"}, {"id": "abschnitt-schritte", "label": "Prozessschritte"}, {"id": "abschnitt-informationen", "label": "Prozess-Informationen"}]} />

<Kurzfassung>

Mit einem einzigen Trigger-Ereignis stößt das Backend des Lieferanten den ganzen Lieferantenwechsel an (LW24: Lieferantenwechsel in 24 Stunden). Die MACO APP ermittelt bei Strom, wenn nötig, zuerst die Marktlokation, kündigt dann beim bisherigen Lieferanten, sofern einer genannt ist, und meldet zuletzt die Belieferung beim Netzbetreiber an. Jeder dieser Schritte läuft als eigener Standardprozess der MACO APP; ECS_LIEFERBEGINN wartet auf dessen Antwort und entscheidet, wie es weitergeht.

</Kurzfassung>

:::note{title="Steuerprozess nach Kundenanforderung"}

`ECS_LIEFERBEGINN` bündelt drei Standardprozesse der MACO APP in einem Ablauf: MaloIdent, Kündigung und Anmeldung. Die Seite beschreibt das Prozessmodell mit Stand vom 21.10.2026. Den Nachrichtenaufbau des Auslösers zeigt die [Ereignisseite ECS_LIEFERBEGINN](/schnittstellen/202610/trigger/events/LF-ECS_LIEFERBEGINN), ausprobierbar ist er im [Auslöser-Katalog](/api/202610/ausloeser-lf/ecs-lieferbeginn).

:::

<a id="abschnitt-ablauf"></a>

## Prozessablauf aus Sicht des LF

<Systembild svg={"<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 1004 672\" width=\"1004\" height=\"672\" role=\"img\" aria-labelledby=\"sb-title\" class=\"maco-systembild\">\n<title id=\"sb-title\">Systembild: ECS_LIEFERBEGINN aus Sicht LF</title>\n<defs><marker id=\"sb-arrow\" viewBox=\"0 0 14 14\" refX=\"13\" refY=\"7\" markerWidth=\"7\" markerHeight=\"7\" orient=\"auto-start-reverse\"><path d=\"M0 0 L14 7 L0 14 z\" fill=\"var(--prn-label-2, #424245)\"/></marker></defs>\n<rect class=\"sb-lane-kopf\" x=\"16\" y=\"12\" width=\"232\" height=\"46\" rx=\"10\" fill=\"var(--prn-bg-elevated, #f5f5f7)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"132\" y=\"40\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"500\" fill=\"var(--prn-label, #1d1d1f)\">Backend-System des Kunden</text>\n<rect class=\"sb-lane-kopf\" x=\"398\" y=\"12\" width=\"264\" height=\"46\" rx=\"10\" fill=\"var(--prn-accent-soft, #e4f2eb)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"530\" y=\"40\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"600\" fill=\"var(--prn-label, #1d1d1f)\">MACO APP · LF</text>\n<rect class=\"sb-lane-kopf\" x=\"812\" y=\"12\" width=\"176\" height=\"46\" rx=\"10\" fill=\"var(--prn-bg-elevated, #f5f5f7)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"900\" y=\"40\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"500\" fill=\"var(--prn-label, #1d1d1f)\">Marktpartner</text>\n<line x1=\"323\" y1=\"58\" x2=\"323\" y2=\"660\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1\" stroke-dasharray=\"4 4\"/>\n<line x1=\"737\" y1=\"58\" x2=\"737\" y2=\"660\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1\" stroke-dasharray=\"4 4\"/>\n<rect class=\"sb-kasten sb-trigger\" x=\"432\" y=\"80\" width=\"196\" height=\"33\" rx=\"8\" fill=\"var(--prn-accent-soft, #e4f2eb)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"530\" y=\"100\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">Prozessauslöser empfangen</text>\n<rect class=\"sb-kasten sb-backend sb-trigger\" x=\"34\" y=\"80\" width=\"196\" height=\"33\" rx=\"8\" fill=\"var(--prn-bg-elevated, #f5f5f7)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"132\" y=\"100\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">ECS_LIEFERBEGINN</text>\n<line x1=\"230\" y1=\"96\" x2=\"432\" y2=\"96\" stroke=\"var(--prn-blue, #0071e3)\" stroke-width=\"1.6\" stroke-dasharray=\"6 3\" marker-end=\"url(#sb-arrow)\"/>\n<text x=\"331\" y=\"88\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">API</text>\n<rect class=\"sb-kasten sb-ausgehend\" x=\"432\" y=\"144\" width=\"196\" height=\"48\" rx=\"8\" fill=\"var(--prn-accent-soft, #e4f2eb)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"530\" y=\"164\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">1. Marktlokation</text>\n<text x=\"530\" y=\"179\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">identifizieren (nur Strom)</text>\n<line class=\"sb-fluss\" x1=\"530\" y1=\"113\" x2=\"530\" y2=\"144\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1.4\" marker-end=\"url(#sb-arrow)\"/>\n<g class=\"sb-akteur\" stroke=\"var(--prn-label-2, #424245)\" stroke-width=\"1.4\" fill=\"none\"><circle cx=\"900\" cy=\"150\" r=\"5\"/><line x1=\"900\" y1=\"155\" x2=\"900\" y2=\"167\"/><line x1=\"893\" y1=\"159\" x2=\"907\" y2=\"159\"/><line x1=\"900\" y1=\"167\" x2=\"894\" y2=\"177\"/><line x1=\"900\" y1=\"167\" x2=\"906\" y2=\"177\"/></g>\n<text x=\"900\" y=\"199\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">NB</text>\n<line x1=\"628\" y1=\"168\" x2=\"878\" y2=\"168\" stroke=\"var(--prn-accent, #2f7d5c)\" stroke-width=\"1.6\" stroke-dasharray=\"6 3\" marker-end=\"url(#sb-arrow)\"/>\n<text x=\"753\" y=\"160\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">API</text>\n<text x=\"753\" y=\"184\" text-anchor=\"middle\" font-size=\"10.5\" fill=\"var(--prn-label-2, #424245)\">03001</text>\n<rect class=\"sb-kasten sb-eingehend\" x=\"432\" y=\"227\" width=\"196\" height=\"48\" rx=\"8\" fill=\"var(--prn-accent-soft, #e4f2eb)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"530\" y=\"247\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">2. Antwort auf die</text>\n<text x=\"530\" y=\"262\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">MaloIdent-Anfrage</text>\n<line class=\"sb-fluss\" x1=\"530\" y1=\"192\" x2=\"530\" y2=\"227\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1.4\" marker-end=\"url(#sb-arrow)\"/>\n<g class=\"sb-akteur\" stroke=\"var(--prn-label-2, #424245)\" stroke-width=\"1.4\" fill=\"none\"><circle cx=\"900\" cy=\"233\" r=\"5\"/><line x1=\"900\" y1=\"238\" x2=\"900\" y2=\"250\"/><line x1=\"893\" y1=\"242\" x2=\"907\" y2=\"242\"/><line x1=\"900\" y1=\"250\" x2=\"894\" y2=\"260\"/><line x1=\"900\" y1=\"250\" x2=\"906\" y2=\"260\"/></g>\n<text x=\"900\" y=\"282\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">NB</text>\n<line x1=\"878\" y1=\"251\" x2=\"628\" y2=\"251\" stroke=\"var(--prn-label-2, #424245)\" stroke-width=\"1.6\" stroke-dasharray=\"6 3\" marker-end=\"url(#sb-arrow)\"/>\n<text x=\"753\" y=\"243\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">API</text>\n<text x=\"753\" y=\"267\" text-anchor=\"middle\" font-size=\"10.5\" fill=\"var(--prn-label-2, #424245)\">03002, 03003</text>\n<rect class=\"sb-kasten sb-ausgehend\" x=\"432\" y=\"310\" width=\"196\" height=\"63\" rx=\"8\" fill=\"var(--prn-accent-soft, #e4f2eb)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"530\" y=\"330\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">3. Beim bisherigen</text>\n<text x=\"530\" y=\"345\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">Lieferanten kündigen (wenn</text>\n<text x=\"530\" y=\"360\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">angegeben)</text>\n<line class=\"sb-fluss\" x1=\"530\" y1=\"275\" x2=\"530\" y2=\"310\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1.4\" marker-end=\"url(#sb-arrow)\"/>\n<g class=\"sb-akteur\" stroke=\"var(--prn-label-2, #424245)\" stroke-width=\"1.4\" fill=\"none\"><circle cx=\"900\" cy=\"323\" r=\"5\"/><line x1=\"900\" y1=\"328\" x2=\"900\" y2=\"340\"/><line x1=\"893\" y1=\"332\" x2=\"907\" y2=\"332\"/><line x1=\"900\" y1=\"340\" x2=\"894\" y2=\"350\"/><line x1=\"900\" y1=\"340\" x2=\"906\" y2=\"350\"/></g>\n<text x=\"900\" y=\"372\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">LFA</text>\n<line x1=\"628\" y1=\"341\" x2=\"878\" y2=\"341\" stroke=\"var(--prn-accent, #2f7d5c)\" stroke-width=\"1.6\" stroke-dasharray=\"6 3\" marker-end=\"url(#sb-arrow)\"/>\n<text x=\"753\" y=\"333\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">AS4</text>\n<text x=\"753\" y=\"357\" text-anchor=\"middle\" font-size=\"10.5\" fill=\"var(--prn-label-2, #424245)\">55016, 44016</text>\n<rect class=\"sb-kasten sb-eingehend\" x=\"432\" y=\"399\" width=\"196\" height=\"33\" rx=\"8\" fill=\"var(--prn-accent-soft, #e4f2eb)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"530\" y=\"419\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">4. Antwort auf die Kündigung</text>\n<line class=\"sb-fluss\" x1=\"530\" y1=\"373\" x2=\"530\" y2=\"399\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1.4\" marker-end=\"url(#sb-arrow)\"/>\n<g class=\"sb-akteur\" stroke=\"var(--prn-label-2, #424245)\" stroke-width=\"1.4\" fill=\"none\"><circle cx=\"900\" cy=\"397\" r=\"5\"/><line x1=\"900\" y1=\"402\" x2=\"900\" y2=\"414\"/><line x1=\"893\" y1=\"406\" x2=\"907\" y2=\"406\"/><line x1=\"900\" y1=\"414\" x2=\"894\" y2=\"424\"/><line x1=\"900\" y1=\"414\" x2=\"906\" y2=\"424\"/></g>\n<text x=\"900\" y=\"446\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">LFA</text>\n<line x1=\"878\" y1=\"415\" x2=\"628\" y2=\"415\" stroke=\"var(--prn-label-2, #424245)\" stroke-width=\"1.6\" stroke-dasharray=\"6 3\" marker-end=\"url(#sb-arrow)\"/>\n<text x=\"753\" y=\"407\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">AS4</text>\n<text x=\"753\" y=\"431\" text-anchor=\"middle\" font-size=\"10.5\" fill=\"var(--prn-label-2, #424245)\">55017, 55018, 44017…</text>\n<rect class=\"sb-kasten sb-ausgehend\" x=\"432\" y=\"482\" width=\"196\" height=\"48\" rx=\"8\" fill=\"var(--prn-accent-soft, #e4f2eb)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"530\" y=\"502\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">5. Beim Netzbetreiber</text>\n<text x=\"530\" y=\"517\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">anmelden</text>\n<line class=\"sb-fluss\" x1=\"530\" y1=\"432\" x2=\"530\" y2=\"482\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1.4\" marker-end=\"url(#sb-arrow)\"/>\n<g class=\"sb-akteur\" stroke=\"var(--prn-label-2, #424245)\" stroke-width=\"1.4\" fill=\"none\"><circle cx=\"900\" cy=\"488\" r=\"5\"/><line x1=\"900\" y1=\"493\" x2=\"900\" y2=\"505\"/><line x1=\"893\" y1=\"497\" x2=\"907\" y2=\"497\"/><line x1=\"900\" y1=\"505\" x2=\"894\" y2=\"515\"/><line x1=\"900\" y1=\"505\" x2=\"906\" y2=\"515\"/></g>\n<text x=\"900\" y=\"537\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">NB</text>\n<line x1=\"628\" y1=\"506\" x2=\"878\" y2=\"506\" stroke=\"var(--prn-accent, #2f7d5c)\" stroke-width=\"1.6\" stroke-dasharray=\"6 3\" marker-end=\"url(#sb-arrow)\"/>\n<text x=\"753\" y=\"498\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">AS4</text>\n<text x=\"753\" y=\"522\" text-anchor=\"middle\" font-size=\"10.5\" fill=\"var(--prn-label-2, #424245)\">55001, 55077, 44001</text>\n<rect class=\"sb-kasten sb-eingehend\" x=\"432\" y=\"565\" width=\"196\" height=\"48\" rx=\"8\" fill=\"var(--prn-accent-soft, #e4f2eb)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"530\" y=\"585\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">6. Antwort auf die</text>\n<text x=\"530\" y=\"600\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--prn-label, #1d1d1f)\">Anmeldung</text>\n<line class=\"sb-fluss\" x1=\"530\" y1=\"530\" x2=\"530\" y2=\"565\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1.4\" marker-end=\"url(#sb-arrow)\"/>\n<g class=\"sb-akteur\" stroke=\"var(--prn-label-2, #424245)\" stroke-width=\"1.4\" fill=\"none\"><circle cx=\"900\" cy=\"571\" r=\"5\"/><line x1=\"900\" y1=\"576\" x2=\"900\" y2=\"588\"/><line x1=\"893\" y1=\"580\" x2=\"907\" y2=\"580\"/><line x1=\"900\" y1=\"588\" x2=\"894\" y2=\"598\"/><line x1=\"900\" y1=\"588\" x2=\"906\" y2=\"598\"/></g>\n<text x=\"900\" y=\"620\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">NB</text>\n<line x1=\"878\" y1=\"589\" x2=\"628\" y2=\"589\" stroke=\"var(--prn-label-2, #424245)\" stroke-width=\"1.6\" stroke-dasharray=\"6 3\" marker-end=\"url(#sb-arrow)\"/>\n<text x=\"753\" y=\"581\" text-anchor=\"middle\" font-size=\"11.5\" fill=\"var(--prn-label, #1d1d1f)\">AS4</text>\n<text x=\"753\" y=\"605\" text-anchor=\"middle\" font-size=\"10.5\" fill=\"var(--prn-label-2, #424245)\">55002, 55003, 55078…</text>\n</svg>"} gesamt={"<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 974 548\" width=\"974\" height=\"548\" role=\"img\" aria-labelledby=\"sd-title\" class=\"maco-sequence\">\n<title id=\"sd-title\">Sequenzdiagramm: ECS_LIEFERBEGINN aus Sicht LF</title>\n<defs><marker id=\"sd-arrow\" viewBox=\"0 0 14 14\" refX=\"13\" refY=\"7\" markerWidth=\"7\" markerHeight=\"7\" orient=\"auto-start-reverse\"><path d=\"M0 0 L14 7 L0 14 z\" fill=\"var(--prn-label-2, #424245)\"/></marker></defs>\n<rect x=\"16\" y=\"12\" width=\"210\" height=\"52\" rx=\"10\" fill=\"var(--prn-bg-elevated, #f5f5f7)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"121\" y=\"43\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"500\" fill=\"var(--prn-label, #1d1d1f)\">Backend (Kunde)</text>\n<line x1=\"121\" y1=\"64\" x2=\"121\" y2=\"536\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1\" stroke-dasharray=\"4 4\"/>\n<rect x=\"260\" y=\"12\" width=\"210\" height=\"52\" rx=\"10\" fill=\"var(--prn-accent-soft, #e4f2eb)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"365\" y=\"43\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"600\" fill=\"var(--prn-label, #1d1d1f)\">MACO APP · LF</text>\n<line x1=\"365\" y1=\"64\" x2=\"365\" y2=\"536\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1\" stroke-dasharray=\"4 4\"/>\n<rect x=\"504\" y=\"12\" width=\"210\" height=\"52\" rx=\"10\" fill=\"var(--prn-bg-elevated, #f5f5f7)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"609\" y=\"43\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"500\" fill=\"var(--prn-label, #1d1d1f)\">NB</text>\n<line x1=\"609\" y1=\"64\" x2=\"609\" y2=\"536\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1\" stroke-dasharray=\"4 4\"/>\n<rect x=\"748\" y=\"12\" width=\"210\" height=\"52\" rx=\"10\" fill=\"var(--prn-bg-elevated, #f5f5f7)\" stroke=\"var(--prn-separator, #d2d2d7)\"/>\n<text x=\"853\" y=\"43\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"500\" fill=\"var(--prn-label, #1d1d1f)\">LFA</text>\n<line x1=\"853\" y1=\"64\" x2=\"853\" y2=\"536\" stroke=\"var(--prn-label-3, #6e6e73)\" stroke-width=\"1\" stroke-dasharray=\"4 4\"/>\n<line x1=\"121\" y1=\"90\" x2=\"365\" y2=\"90\" stroke=\"var(--prn-blue, #0071e3)\" stroke-width=\"1.6\" marker-end=\"url(#sd-arrow)\" stroke-dasharray=\"6 3\"/>\n<text x=\"243\" y=\"81\" text-anchor=\"middle\" font-size=\"12.5\" fill=\"var(--prn-label, #1d1d1f)\">ECS_LIEFERBEGINN</text>\n<text x=\"243\" y=\"105\" text-anchor=\"middle\" font-size=\"11\" fill=\"var(--prn-label-2, #424245)\">Trigger-Event</text>\n<line x1=\"365\" y1=\"152\" x2=\"609\" y2=\"152\" stroke=\"var(--prn-accent, #2f7d5c)\" stroke-width=\"1.6\" marker-end=\"url(#sd-arrow)\"/>\n<text x=\"487\" y=\"143\" text-anchor=\"middle\" font-size=\"12.5\" fill=\"var(--prn-label, #1d1d1f)\">1. Marktlokation identifizieren (nur Strom)</text>\n<text x=\"487\" y=\"167\" text-anchor=\"middle\" font-size=\"11\" fill=\"var(--prn-label-2, #424245)\">API · PI 03001</text>\n<line x1=\"609\" y1=\"214\" x2=\"365\" y2=\"214\" stroke=\"var(--prn-label-2, #424245)\" stroke-width=\"1.6\" marker-end=\"url(#sd-arrow)\"/>\n<text x=\"487\" y=\"205\" text-anchor=\"middle\" font-size=\"12.5\" fill=\"var(--prn-label, #1d1d1f)\">2. Antwort auf die MaloIdent-Anfrage</text>\n<text x=\"487\" y=\"229\" text-anchor=\"middle\" font-size=\"11\" fill=\"var(--prn-label-2, #424245)\">API · PI 03002, 03003</text>\n<line x1=\"365\" y1=\"276\" x2=\"853\" y2=\"276\" stroke=\"var(--prn-accent, #2f7d5c)\" stroke-width=\"1.6\" marker-end=\"url(#sd-arrow)\"/>\n<text x=\"609\" y=\"267\" text-anchor=\"middle\" font-size=\"12.5\" fill=\"var(--prn-label, #1d1d1f)\">3. Beim bisherigen Lieferanten kündigen (wenn an…</text>\n<text x=\"609\" y=\"291\" text-anchor=\"middle\" font-size=\"11\" fill=\"var(--prn-label-2, #424245)\">AS4 · PI 55016, 44016</text>\n<line x1=\"853\" y1=\"338\" x2=\"365\" y2=\"338\" stroke=\"var(--prn-label-2, #424245)\" stroke-width=\"1.6\" marker-end=\"url(#sd-arrow)\"/>\n<text x=\"609\" y=\"329\" text-anchor=\"middle\" font-size=\"12.5\" fill=\"var(--prn-label, #1d1d1f)\">4. Antwort auf die Kündigung</text>\n<text x=\"609\" y=\"353\" text-anchor=\"middle\" font-size=\"11\" fill=\"var(--prn-label-2, #424245)\">AS4 · PI 55017, 55018, 44017…</text>\n<line x1=\"365\" y1=\"400\" x2=\"609\" y2=\"400\" stroke=\"var(--prn-accent, #2f7d5c)\" stroke-width=\"1.6\" marker-end=\"url(#sd-arrow)\"/>\n<text x=\"487\" y=\"391\" text-anchor=\"middle\" font-size=\"12.5\" fill=\"var(--prn-label, #1d1d1f)\">5. Beim Netzbetreiber anmelden</text>\n<text x=\"487\" y=\"415\" text-anchor=\"middle\" font-size=\"11\" fill=\"var(--prn-label-2, #424245)\">AS4 · PI 55001, 55077, 44001</text>\n<line x1=\"609\" y1=\"462\" x2=\"365\" y2=\"462\" stroke=\"var(--prn-label-2, #424245)\" stroke-width=\"1.6\" marker-end=\"url(#sd-arrow)\"/>\n<text x=\"487\" y=\"453\" text-anchor=\"middle\" font-size=\"12.5\" fill=\"var(--prn-label, #1d1d1f)\">6. Antwort auf die Anmeldung</text>\n<text x=\"487\" y=\"477\" text-anchor=\"middle\" font-size=\"11\" fill=\"var(--prn-label-2, #424245)\">AS4 · PI 55002, 55003, 55078…</text>\n</svg>"} titel="LF" />

<a id="abschnitt-schritte"></a>

## Prozessschritte

<Schritt nr="1" anker="schritt-1" richtung="ausgehend" kopf={{"links": {"label": "LF", "eigen": true}, "rechts": {"label": "NB"}}}>

### Marktlokation identifizieren (nur Strom)

Das Backend startet den Prozess mit dem Trigger-Ereignis ECS_LIEFERBEGINN. Es trägt die Stammdaten für alle folgenden Nachrichten (Marktlokation, Messlokation, Zähler, Verträge, Geschäftspartner) und die Transaktionsdaten: Sparte, Absender, Empfänger (der Netzbetreiber), den bisherigen Lieferanten als beteiligten Marktpartner sowie Vertragsbeginn und Vertragsende. Die Stammdaten des Auslösers gehen in jede Folgenachricht über.

Steht im Auslöser keine Marktlokations-ID, schickt die MACO APP eine MaloIdent-Anfrage an den Netzbetreiber. Steht die ID schon im Auslöser, entfällt der Schritt; bei Gas entfällt er immer. Es geht dann mit der Kündigung weiter, ohne beteiligten Marktpartner mit der Anmeldung.

<Schrittskizze sicht={{"label": "LF"}} zeilen={[{"art": "ausloeser", "werte": ["ECS_LIEFERBEGINN"]}, {"art": "senden", "label": "NB", "weg": "API", "nachrichten": [{"nr": "03001", "titel": "MaloIdent-Anfrage"}]}]} />

<div data-teil="pruefis">

**Prüfidentifikatoren**
- `03001` — MaloIdent-Anfrage · Strom · API

</div>

**Ablauf**

<div data-ablauf>

<Stepper>
<ol>

<li data-teil="ausloeser">

**Prozessauslöser** [`ECS_LIEFERBEGINN`](/api/202610/ausloeser-lf/ecs-lieferbeginn)

Das Backend stößt den Prozess mit diesem Ereignis an.

</li>

<li data-teil="nachricht">

Nachricht an **NB** · API

</li>

</ol>
</Stepper>

</div>

</Schritt>

<Schritt nr="2" anker="schritt-2" richtung="eingehend" kopf={{"links": {"label": "LF", "eigen": true}, "rechts": {"label": "NB"}}}>

### Antwort auf die MaloIdent-Anfrage

Die positive Antwort liefert die Marktlokations-ID, und die MACO APP setzt sie für alle folgenden Nachrichten ein.

<Schrittskizze sicht={{"label": "LF"}} zeilen={[{"art": "empfangen", "label": "NB", "weg": "API", "nachrichten": [{"nr": "03002", "titel": "MaloIdent positiv"}, {"nr": "03003", "titel": "MaloIdent negativ"}]}]} />

<div data-teil="pruefis">

**Prüfidentifikatoren**
- `03002` — MaloIdent positiv · Strom · API
- `03003` — MaloIdent negativ · Strom · API

</div>

**Ablauf**

<div data-ablauf>

<Stepper>
<ol>

<li data-teil="nachricht">

Nachricht von **NB** · API

</li>

<li data-teil="reaktion">

**Was danach geschieht**

<div className="maco-tabellenrahmen">

| Antwort | Was die MACO APP tut |
|---|---|
| positive Antwort | weiter mit der Kündigung, ohne beteiligten Marktpartner mit der Anmeldung |
| negative Antwort oder keine Antwort | ECS_LIEFERBEGINN endet ohne Kündigung und ohne Anmeldung |

</div>

</li>

</ol>
</Stepper>

</div>

</Schritt>

<Schritt nr="3" anker="schritt-3" richtung="ausgehend" kopf={{"links": {"label": "LF", "eigen": true}, "rechts": {"label": "LFA"}}}>

### Beim bisherigen Lieferanten kündigen (wenn angegeben)

Nennt der Auslöser einen beteiligten Marktpartner, kündigt die MACO APP dort zum Vertragsende. Ohne beteiligten Marktpartner entfällt der Schritt, und es geht direkt zur Anmeldung.

<Schrittskizze sicht={{"label": "LF"}} zeilen={[{"art": "senden", "label": "LFA", "weg": "AS4", "nachrichten": [{"nr": "55016", "titel": "Kündigung"}, {"nr": "44016", "titel": "Kündigung beim alten Lieferanten"}]}]} />

<div data-teil="pruefis">

**Prüfidentifikatoren**
- [55016](/schnittstellen/202610/pruefi/UTILMD/PI_55016) — Kündigung · Strom · AS4
- [44016](/schnittstellen/202610/pruefi/UTILMD_GAS/PI_44016) — Kündigung beim alten Lieferanten · Gas · AS4

</div>

**Ablauf**

<div data-ablauf>

<Stepper>
<ol>

<li data-teil="nachricht">

Nachricht an **LFA** · AS4

</li>

</ol>
</Stepper>

</div>

</Schritt>

<Schritt nr="4" anker="schritt-4" richtung="eingehend" kopf={{"links": {"label": "LF", "eigen": true}, "rechts": {"label": "LFA"}}}>

### Antwort auf die Kündigung

Auf eine Bestätigung folgt die Anmeldung. Bei einer Ablehnung liest die MACO APP den Antwortstatus und entscheidet danach, ob sie erneut kündigt oder mit der Anmeldung weitermacht. Bleibt die Antwort aus, beginnt dieselbe Behandlung. Spätestens nach der dritten Behandlung geht es mit der Anmeldung weiter.

<Schrittskizze sicht={{"label": "LF"}} zeilen={[{"art": "empfangen", "label": "LFA", "weg": "AS4", "nachrichten": [{"nr": "55017", "titel": "Bestätigung Kündigung"}, {"nr": "55018", "titel": "Ablehnung Kündigung"}, {"nr": "44017", "titel": "Bestätigung Kündigung"}, {"nr": "44018", "titel": "Ablehnung Kündigung"}]}]} />

<div data-teil="pruefis">

**Prüfidentifikatoren**
- [55017](/schnittstellen/202610/pruefi/UTILMD/PI_55017) — Bestätigung Kündigung · Strom · AS4
- [55018](/schnittstellen/202610/pruefi/UTILMD/PI_55018) — Ablehnung Kündigung · Strom · AS4
- [44017](/schnittstellen/202610/pruefi/UTILMD_GAS/PI_44017) — Bestätigung Kündigung · Gas · AS4
- [44018](/schnittstellen/202610/pruefi/UTILMD_GAS/PI_44018) — Ablehnung Kündigung · Gas · AS4

</div>

**Ablauf**

<div data-ablauf>

<Stepper>
<ol>

<li data-teil="nachricht">

Nachricht von **LFA** · AS4

</li>

<li data-teil="reaktion">

**Was danach geschieht**

<div className="maco-tabellenrahmen">

| Antwort | Was die MACO APP tut |
|---|---|
| Bestätigung | weiter mit der Anmeldung |
| Ablehnung mit A01, A10 | setzt das Vertragsende auf den Folgetag und kündigt erneut |
| Ablehnung mit A06, A15, Z12 | übernimmt das Kündigungsdatum aus der Antwort als Vertragsende und kündigt erneut |
| Ablehnung mit A05, A14 | übernimmt das Kündigungsdatum aus der Antwort als Vertragsende und meldet an |
| Ablehnung mit A03, A04, A08, A12, A13, A16, A18, A99, E14, Z29, Z34 | meldet an |
| negative APERAK | meldet an |

</div>

</li>

</ol>
</Stepper>

</div>

</Schritt>

<Schritt nr="5" anker="schritt-5" richtung="ausgehend" kopf={{"links": {"label": "LF", "eigen": true}, "rechts": {"label": "NB"}}}>

### Beim Netzbetreiber anmelden

Die MACO APP meldet die Belieferung beim Netzbetreiber an. Welche Anmeldung, entscheiden Sparte und Energierichtung der Marktlokation: Verbrauch (AUSSP) oder Erzeugung (EINSP).

<Schrittskizze sicht={{"label": "LF"}} zeilen={[{"art": "senden", "label": "NB", "weg": "AS4", "nachrichten": [{"nr": "55001", "titel": "Anmeldung verb. MaLo"}, {"nr": "55077", "titel": "Anmeldung erz. MaLo"}, {"nr": "44001", "titel": "Anmeldung NN"}]}]} />

<div data-teil="pruefis">

**Prüfidentifikatoren**
- [55001](/schnittstellen/202610/pruefi/UTILMD/PI_55001) — Anmeldung verb. MaLo · Strom · AS4
- [55077](/schnittstellen/202610/pruefi/UTILMD/PI_55077) — Anmeldung erz. MaLo · Strom · AS4
- [44001](/schnittstellen/202610/pruefi/UTILMD_GAS/PI_44001) — Anmeldung NN · Gas · AS4

</div>

**Ablauf**

<div data-ablauf>

<Stepper>
<ol>

<li data-teil="nachricht">

Nachricht an **NB** · AS4

</li>

</ol>
</Stepper>

</div>

</Schritt>

<Schritt nr="6" anker="schritt-6" richtung="eingehend" kopf={{"links": {"label": "LF", "eigen": true}, "rechts": {"label": "NB"}}}>

### Antwort auf die Anmeldung

Mit der Bestätigung ist der Lieferbeginn erfolgreich, und ECS_LIEFERBEGINN endet.

<Schrittskizze sicht={{"label": "LF"}} zeilen={[{"art": "empfangen", "label": "NB", "weg": "AS4", "nachrichten": [{"nr": "55002", "titel": "Bestätigung Anmeldung verb. MaLo"}, {"nr": "55003", "titel": "Ablehnung Anmeldung verb. MaLo"}, {"nr": "55078", "titel": "Bestätigung Anmeldung erz. MaLo"}, {"nr": "55080", "titel": "Ablehnung Anmeldung erz. MaLo"}, {"nr": "44002", "titel": "Bestätigung Anmeldung"}, {"nr": "44003", "titel": "Ablehnung Anmeldung"}]}]} />

<div data-teil="pruefis">

**Prüfidentifikatoren**
- [55002](/schnittstellen/202610/pruefi/UTILMD/PI_55002) — Bestätigung Anmeldung verb. MaLo · Strom · AS4
- [55003](/schnittstellen/202610/pruefi/UTILMD/PI_55003) — Ablehnung Anmeldung verb. MaLo · Strom · AS4
- [55078](/schnittstellen/202610/pruefi/UTILMD/PI_55078) — Bestätigung Anmeldung erz. MaLo · Strom · AS4
- [55080](/schnittstellen/202610/pruefi/UTILMD/PI_55080) — Ablehnung Anmeldung erz. MaLo · Strom · AS4
- [44002](/schnittstellen/202610/pruefi/UTILMD_GAS/PI_44002) — Bestätigung Anmeldung · Gas · AS4
- [44003](/schnittstellen/202610/pruefi/UTILMD_GAS/PI_44003) — Ablehnung Anmeldung · Gas · AS4

</div>

**Ablauf**

<div data-ablauf>

<Stepper>
<ol>

<li data-teil="nachricht">

Nachricht von **NB** · AS4

</li>

<li data-teil="reaktion">

**Was danach geschieht**

<div className="maco-tabellenrahmen">

| Antwort | Was die MACO APP tut |
|---|---|
| Bestätigung | der Lieferbeginn ist erfolgreich, ECS_LIEFERBEGINN endet |
| Ablehnung, negative APERAK oder keine Antwort | ECS_LIEFERBEGINN endet ohne Lieferbeginn |
| Anmeldung nicht durchführbar | die MACO APP verbucht die Ablehnung, ECS_LIEFERBEGINN endet |

</div>

</li>

</ol>
</Stepper>

</div>

</Schritt>

<a id="abschnitt-informationen"></a>

## Prozess-Informationen

### Abbruch

Zu jedem Zeitpunkt kann der Prozess auch so enden:

- **Abbruch angefordert.** Wird der Prozess abgebrochen, verbucht die MACO APP den Abbruch und beendet ECS_LIEFERBEGINN.
- **Frist abgelaufen.** Läuft die Frist des Prozesses ab, endet ECS_LIEFERBEGINN mit einem Abbruch durch Fristablauf.
- **Negative CONTRL oder APERAK.** Eine negative CONTRL oder APERAK auf eine Nachricht des Prozesses beendet ECS_LIEFERBEGINN.

### Neu starten

Das Modell sieht vor, MaloIdent, Kündigung und Anmeldung aus ihrer Problembehandlung heraus neu zu starten. Der Schritt beginnt dann von vorn.

### Wie die Antworten zurückfinden

Jede Antwort kommt als eigene Nachricht an. Die MACO APP findet über die Referenz auf die Anfragenachricht den wartenden ECS_LIEFERBEGINN und übergibt ihm das Ergebnis.

### Gegenüber der Vorgängerversion

Gegenüber 202604 neu: ein Abbruch durch negative CONTRL oder APERAK, und die Behandlung einer abgelehnten Kündigung erkennt neben der APERAK auch die CONTRL.
