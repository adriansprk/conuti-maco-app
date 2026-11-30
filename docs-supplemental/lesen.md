# BO4E Lesen (Backend)

> Bereitstellung der BO4E Objekte durch das Backend

## Docs

- [Angebot lesen](https://doc.macoapp.de/angebot-lesen-46138982e0.md): 
- [Auftrag lesen](https://doc.macoapp.de/auftrag-lesen-46139005e0.md): 
- [Avis lesen](https://doc.macoapp.de/avis-lesen-14017011e0.md): Lesen des Avises mittels Avisnummer (Parameter1) 
- [Berechnungsformel lesen](https://doc.macoapp.de/berechnungsformel-lesen-14017012e0.md): Lesen der Berechnunungsformel einer Lokation (Parameter1) vom Typ (Parameter2 - default MALO) zum Stichtag (Parameter3)
- [Bilanzierung lesen](https://doc.macoapp.de/bilanzierung-lesen-14017013e0.md): Lesen einer Bilanzierung mittels LokationsId (Parameter1) zum Zeitpunkt (Parameter3)
- [Energieliefervertrag lesen](https://doc.macoapp.de/energieliefervertrag-lesen-14017014e0.md): Lesen des Energieliefervertrages einer Lokation (Parameter1) vom Typ (Parameter2 - default MALO) zum Stichtag (Parameter3)
- [Energiemengen aus Abrechnungskontext  lesen](https://doc.macoapp.de/energiemengen-aus-abrechnungskontext-lesen-14017015e0.md): Lesen der Energiemengen aus Abrechnungskontext über eine LokationId (Parameter1) und LokationsTyp (Parameter2) in einer Range (Parameter3/Parameter4) und einer OBIS Kennzahl (Parameter5 optional)
- [Lastgangs einer Lokation lesen](https://doc.macoapp.de/lastgangs-einer-lokation-lesen-14017016e0.md): Lesen eines Lastgangs einer Lokation (Parameter1) mit LokationsTyp (parameter2) zum Start- und Endezeitpunkt (Parameter3/Parameter4) und einer OBIS Kennzahl (Parameter4 optional)
- [Zählerstand einer Lokation lesen](https://doc.macoapp.de/z%C3%A4hlerstand-einer-lokation-lesen-14017017e0.md): Lesen eines oder mehrerer Zählerstände über eine Lokation (Parameter1) in einer Range (Parameter2/Parameter3) und einer OBIS Kennzahl (Parameter4 optional) 
- [Kommunikationsdaten des Serviceanbieters lesen](https://doc.macoapp.de/kommunikationsdaten-des-serviceanbieters-lesen-14017018e0.md): Lesen der Kommunikationsdaten des Serviceanbieters (Parameter1) zum Zeitpunkt (Parameter2)
- [Lokationsbündel lesen](https://doc.macoapp.de/lokationsb%C3%BCndel-lesen-14017019e0.md): Lesen eines Lokationsbündels mittels LokationsId (Parameter1) zum Zeitpunkt (parameter3) 
- [Marktlokation lesen](https://doc.macoapp.de/marktlokation-lesen-14017020e0.md): Lesen einer MaLo mittels LokationsId (Parameter1) zum Zeitpunkt (parameter3) 
- [Messlokation lesen](https://doc.macoapp.de/messlokation-lesen-14017024e0.md): Lesen einer MeLo mittels LokationsId (Parameter1) zum Zeitpunkt (Parameter2) \ \ Reading a MeLo using location ID (Parameter1) at the time (Parameter2)
- [Messstellenbetriebsvertrag lesen](https://doc.macoapp.de/messstellenbetriebsvertrag-lesen-14017025e0.md): Lesen des Messstellenbetriebsvertrages einer Lokation (Parameter1) vom Typ (Parameter2 - default MALO) zum Stichtag (Parameter3)
- [Netzlokation lesen](https://doc.macoapp.de/netzlokation-lesen-14017026e0.md): Lesen einer NeLo mittels LokationsId (Parameter1) vom Typ (Parameter2 - default MALO) zum Stichtag (Parameter3)
- [Netznutzungsvertrag lesen](https://doc.macoapp.de/netznutzungsvertrag-lesen-14017027e0.md): Leses des Netznutzungsvertrags mittels LokationsId  (Parameter1)  zum Zeitpunkt (Parameter3) 
- [Preisblatt lesen](https://doc.macoapp.de/preisblatt-lesen-24422191e0.md): Lesen eines Preisblatts anhand processDate / gueltigAb
- [Steuerbare Ressource lesen](https://doc.macoapp.de/steuerbare-ressource-lesen-14017028e0.md): Lesen einer steuerbaren Ressource mittels LokationsId (Parameter1) zum Zeitpunkt (Parameter2) | Reading a controllable resource using location ID (Parameter1) at the time (Parameter2)
- [Technische Ressource lesen](https://doc.macoapp.de/technische-ressource-lesen-14017029e0.md): Lesen einer technischen Ressource mittels LokationsId (Parameter1) zum Zeitpunkt (Parameter2) | Reading a technical resource using location ID (Parameter1) at the time (Parameter2)
- [Tranche lesen](https://doc.macoapp.de/tranche-lesen-14017030e0.md): Lesen einer Tranche mittels LokationsId (Parameter1) zum Zeitpunkt (Parameter2) | Reading a tranche using location ID (Parameter1) at the time (Parameter2)
- [Zähler lesen Basis](https://doc.macoapp.de/z%C3%A4hler-lesen-basis-14017031e0.md): Lesen einer Zaehlers mittels LokationsId (Parameter1) und lokationsTyp (Parameter2 - default MELO) zum Zeitpunkt (Parameter3) | Reading a tranche using location ID (Parameter1) at the time (Parameter2)
- [Zähler lesen Konfig](https://doc.macoapp.de/z%C3%A4hler-lesen-konfig-45351133e0.md): 
- [KonfigurationsId lesen](https://doc.macoapp.de/konfigurationsid-lesen-44912327e0.md): 
- [Schaltzeitdefinition lesen](https://doc.macoapp.de/schaltzeitdefinition-lesen-34260808e0.md): Lesen einer Schaltzeitdefinition anhand des Konfigurationsprodukt-Code (Parameter1) zum Zeitpunkt (Parameter3) | Reading a switchtime definition using konfigurationproduct-code (Parameter1) at the time (Parameter2)
- [Leistungskurvendefinition lesen](https://doc.macoapp.de/leistungskurvendefinition-lesen-34262535e0.md): Lesen einer Leistungskurvendefinition anhand des Konfigurationsprodukt-Code (Parameter1) zum Zeitpunkt (Parameter3) | Reading a perfomance definition using konfigurationproduct-code (Parameter1) at the time (Parameter2)
- [Zaehlzeitdefinition lesen ](https://doc.macoapp.de/zaehlzeitdefinition-lesen-34263168e0.md): Lesen einer Zaehlzeitdefinition anhand des Codes (Parameter1) zum Zeitpunkt (Parameter3) | Reading a perfomance definition using code (Parameter1) at the time (Parameter2)
- [Marktlokation identifizieren](https://doc.macoapp.de/marktlokation-identifizieren-40403306e0.md): Identifiziert zu einem definierten Stichtag **alle** zugehörigen **Marktlokationen (MaLo)**
