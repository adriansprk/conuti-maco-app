# Auftrag lesen

## OpenAPI Specification

```yaml
openapi: 3.0.1
info:
  title: ''
  description: ''
  version: 1.0.0
paths:
  /getOrderBasic:
    get:
      summary: Auftrag lesen
      deprecated: false
      description: |
        Lesen des Auftrags mittels auftragsReferenz (Parameter1) 
      operationId: LESEN_AUFTRAG_BASIS
      tags:
        - Schnittstellen/BO4E Lesen (Backend)
        - LESEN | READ
      parameters:
        - name: parameter1
          in: query
          description: auftragsReferenz| order reference
          required: true
          example: '{{auftragsReferenz}}'
          schema:
            type: string
            examples:
              - '123456'
        - name: command
          in: query
          description: >-
            Entspricht der operationId dieser Schnittstelle. Diese Operation Id
            entspricht dem Command im Camunda Konnektor Prozess. Wenn das
            Backend einen generischen Endpunkt bereitstellt, kann dieses Command
            gentutzt werden um zu definieren welche Operation ausgeführt werden
            soll.
          required: false
          example: SAP_LESEN_AUFTRAG_BASIS
          schema:
            type: string
      responses:
        '200':
          description: 'Erfolgreiches Lesen des Avises '
          content:
            application/json:
              schema:
                type: array
                items:
                  type: object
                  properties:
                    boTyp: &ref_2
                      $ref: '#/components/schemas/BOTyp'
                      default: AUFTRAG
                    versionStruktur:
                      type: string
                      default: '1'
                      description: versionStruktur
                    ausfuehrungsdatum:
                      type: string
                      format: date-time
                      description: >-
                        Das Ausführungsdatum beschreibt zu welchem Zeitpunkt ein
                        Auftrag ausgeführt werden soll.

                        DTM 203

                        PI 17115 17116 17130 17123 17121 17118 17120 17129 17001
                        17009 17003 17005 17006 17007 17008 17133 17134 17135
                        17202 17203 17206 17207 17210 17301 

                        ORDRSP

                        PI 19001 19002 19005 19006 19009 19010
                    fertigstellungsdatum:
                      type: string
                      format: date-time
                      description: >-
                        Das Fertigstellungsdatum beschreibt zu welchem Zeitpunkt
                        ein Auftrag ausgeführt wurde/wird.
                    startdatum:
                      type: string
                      format: date-time
                      description: >-
                        Das Startdatum beschreibt zu welchem Zeitpunkt ein
                        Auftrag gestartet wurde/wird.

                        DTM 469

                        PI 17115 17133
                    sparte:
                      $ref: '#/components/schemas/Sparte'
                      description: Die Sparte in der der Auftrag relevant ist
                    lieferanschrift: &ref_3
                      $ref: '#/components/schemas/Adresse'
                      description: Die Adresse, die sich in Belieferung befindet.
                    marktlokationsId:
                      type: string
                      description: >-
                        Angabe der ID der Marktlokation, für die die Stammdaten
                        gelten.
                    mindestpreis: &ref_0
                      $ref: '#/components/schemas/Preis'
                      description: |-
                        Der Mindestbetrag (netto) der Kosten einer Sperrung
                        MOA Z02
                        PI 19116
                    hoechstpreis: *ref_0
                    energierichtung:
                      $ref: '#/components/schemas/Energierichtung'
                      description: nicht in Benutzung
                    berechnungspreis:
                      type: number
                      format: float
                      description: Berechnungspreis
                    summeGesamt:
                      type: number
                      format: float
                      description: Summe Gesamt
                    verschobenerAbmeldetermin:
                      type: string
                      format: date-time
                      description: |-
                        Verschobener Abmeldetermin
                        DTM Z02
                        PI 17002
                        ORDRSP
                        PI 19003 19004 
                    behebungsZeitpunkt:
                      type: string
                      format: date-time
                      description: >-
                        geplanter Behebungszeitpunkt - Datum/Zeit der
                        abgeschlossenen Leistung

                        DTM 292

                        PI 19130
                    lieferadresseAltgeraete:
                      $ref: '#/components/schemas/Geschaeftspartner'
                      description: |-
                        Name und Lieferadresse für Altgeräte
                        NAD Z22
                        PI 19015
                    definitionsTyp: &ref_1
                      $ref: '#/components/schemas/DefinitionsTyp'
                      description: |-
                        Einleitung Positionsdaten
                        LIN 1
                    positionsdaten:
                      type: array
                      items:
                        $ref: '#/components/schemas/AuftragPosition'
                      description: Positionsdaten
                    bemerkungen:
                      type: array
                      items:
                        type: string
                      description: Bemerkungen
                    enddatum:
                      type: string
                      format: date-time
                      description: >-
                        Das Enddatum beschreibt zu welchem Zeitpunkt ein Auftrag
                        endete oder enden wird.
                  x-apidog-refs: {}
                  x-apidog-orders:
                    - boTyp
                    - versionStruktur
                    - ausfuehrungsdatum
                    - fertigstellungsdatum
                    - startdatum
                    - sparte
                    - lieferanschrift
                    - marktlokationsId
                    - mindestpreis
                    - hoechstpreis
                    - energierichtung
                    - berechnungspreis
                    - summeGesamt
                    - verschobenerAbmeldetermin
                    - behebungsZeitpunkt
                    - lieferadresseAltgeraete
                    - definitionsTyp
                    - positionsdaten
                    - bemerkungen
                    - enddatum
                  required:
                    - boTyp
                    - versionStruktur
                    - ausfuehrungsdatum
                  x--orders:
                    - boTyp
                    - versionStruktur
                    - ausfuehrungsdatum
                    - fertigstellungsdatum
                    - startdatum
                    - sparte
                    - lieferanschrift
                    - marktlokationsId
                    - mindestpreis
                    - hoechstpreis
                    - energierichtung
                    - berechnungspreis
                    - summeGesamt
                    - verschobenerAbmeldetermin
                    - behebungsZeitpunkt
                    - lieferadresseAltgeraete
                    - definitionsTyp
                    - positionsdaten
                    - bemerkungen
                    - enddatum
                  x--ignore-properties: []
                description: Liste der Avis
          headers: {}
          x-apidog-name: OK
        '400':
          description: Fehlerhafte Anfrage | Bad Request
          content:
            application/json:
              schema:
                type: object
                properties: {}
                x--orders: []
                x--ignore-properties: []
          headers: {}
          x-apidog-name: Bad Request
        '422':
          description: Nicht verarbeitbare Anfrage | Unprocessable Request
          content:
            application/json:
              schema:
                type: object
                properties: {}
                x--orders: []
                x--ignore-properties: []
          headers: {}
          x-apidog-name: Parameter Error
      security:
        - bearer: []
      x-apidog-folder: Schnittstellen/BO4E Lesen (Backend)
      x-apidog-status: developing
      x-run-in-apidog: https://app.apidog.com/web/project/816353/apis/api-46139005-run
components:
  schemas:
    AuftragPosition:
      title: AuftragPosition
      type: object
      properties:
        positionsnummer:
          type: integer
          description: >-
            Positionsnummer, vorgegebene Positionsnummer innerhalb einer
            Anforderung

            LIN 1

            Z54 Erforderliches Produkt der Marktlokation

            PI 17123 17121 17134 

            Z16 Erforderliches Produkt der Tranche

            PI 17121 17134 

            Z19 Erforderliches Produkt der Messlokation

            PI 17121 17118 17003 17134 17135

            Z55 Erforderliches Produkt der Netzlokation

            PI 17121 17003

            Z56 Erforderliches Produkt der Steuerbaren Ressource

            PI 17003

            Z64 Erforderliches Produkt Schaltzeitdefinitionen

            PI 17130 17128

            Z65 Erforderliches Produkt Leistungskurvendefinitionen

            PI 17130 17128 

            Z66 Erforderliches Produkt Ad-hoc-Steuerkanal

            PI 17130 17128 

            Z67 Erforderliches Messprodukt für Werte nach Typ 2 aus Backend

            PI 17130 17128 

            Z68 Erforderliches Produkt Konfigurationserlaubnis für Werte nach
            Typ 2 aus SMGW

            PI 17130 17128

            Z79 Bestandteil eines Produktpakets

            PI 17133

            ORDRSP

            LIN 1

            PI 19116 19011 
        positionsnummerAngebot:
          type: string
          description: |-
            Positionsnummer des Angebots
            RFF Z03
            PI 17001
        energieerfassung:
          $ref: '#/components/schemas/Energieerfassung'
          description: |-
            Konzessionsabgabe
            CAV ZA9
        artikelnummer:
          $ref: '#/components/schemas/BDEWArtikelnummer'
          description: nicht in Benutzung
        positionsbetrag:
          type: string
          description: Betrag der Position
        startdatum:
          type: string
          format: date-time
          description: |-
            Beginn Zeitraum für Wertanfrage, Beginndatum/-zeit
            DTM 163
            PI 17102 17103 17114 17113 17209
        enddatum:
          type: string
          format: date-time
          description: |-
            Ende Zeitraum für Wertanfrage, Endedatum/-zeit
            DTM 164
            PI 17103 17114 17113 17209
        istBestand:
          type: string
          description: ist Bestand
        obiskennzahl:
          type: string
          description: >-
            Obis-Kennzahl,  ist beim Austausch von Daten zu Energiemengen zu
            verwenden

            PIA 5 OBIS

            PI 17113
        anfragegrund:
          $ref: '#/components/schemas/Anfragegrund'
          description: |-
            Grund der Anforderung
            IMD Z46
            PI 17004 17006 17134
        allgemeineInformationen:
          $ref: '#/components/schemas/AllgemeineInformationen'
          description: >-
            Allgemeine Information, für allgemeine Hinweise, enthaltene Text
            muss in Deutsch verfasst sein

            FTX ACB

            PI 17101 17126 17115 17116 17117
        infoAbweichung:
          $ref: '#/components/schemas/InfoAbweichung'
          description: >-
            Besondere Sachverhalte zur Sperrung (nicht pauschal im Preisblatt
            abgebildet) - Information über Abweichung

            FTX ABO

            PI 19116
        definitionsTyp: *ref_1
        lokationsId:
          type: string
          description: LokationsId
        zaehlwerk:
          type: integer
          description: Zählwerk
        gueltigAb:
          type: string
          format: date-time
          description: gueltigAb
        endpunktAdresse:
          $ref: '#/components/schemas/EndpunktAdresse'
        zertifikatsInformationen:
          $ref: '#/components/schemas/Zertifikatsinformationen'
        wakeUpPort:
          type: string
          description: Wake-Up-Port der Kommunikationseinheit
        apnKommunikationsdaten:
          type: string
          description: APN der Kommunikationsdaten
        apnKommunikationsdatenZugriffsparameter:
          $ref: '#/components/schemas/ApnKommunikationsdatenZugriffsparameter'
      x-apidog-orders:
        - positionsnummer
        - positionsnummerAngebot
        - energieerfassung
        - artikelnummer
        - positionsbetrag
        - startdatum
        - enddatum
        - istBestand
        - obiskennzahl
        - anfragegrund
        - allgemeineInformationen
        - infoAbweichung
        - definitionsTyp
        - lokationsId
        - zaehlwerk
        - gueltigAb
        - endpunktAdresse
        - zertifikatsInformationen
        - wakeUpPort
        - apnKommunikationsdaten
        - apnKommunikationsdatenZugriffsparameter
      x--orders:
        - positionsnummer
        - positionsnummerAngebot
        - energieerfassung
        - artikelnummer
        - positionsbetrag
        - startdatum
        - enddatum
        - istBestand
        - obiskennzahl
        - anfragegrund
        - allgemeineInformationen
        - infoAbweichung
        - definitionsTyp
        - lokationsId
        - zaehlwerk
        - gueltigAb
        - endpunktAdresse
        - zertifikatsInformationen
        - wakeUpPort
        - apnKommunikationsdaten
        - apnKommunikationsdatenZugriffsparameter
      x--ignore-properties: []
      x-apidog-folder: ''
    ApnKommunikationsdatenZugriffsparameter:
      type: object
      title: ApnKommunikationsdatenZugriffsparameter
      properties:
        apnName:
          type: string
          description: Name des APNs
        nutzer:
          type: string
          description: Nutzer
        passwort:
          type: string
          description: Passwort
      x-apidog-orders:
        - apnName
        - nutzer
        - passwort
      x--orders:
        - apnName
        - nutzer
        - passwort
      x--ignore-properties: []
      x-apidog-folder: ''
    Zertifikatsinformationen:
      type: object
      title: Zertifikatsinformationen
      properties:
        uriSubCA:
          type: string
          description: URI der Sub-CA
        commonNameZertifikat:
          type: string
          description: Common Name (CN) des Zertifikats
        seriennummerZertifikat:
          type: string
          description: Seriennummer des Zertifikats
      x-apidog-orders:
        - uriSubCA
        - commonNameZertifikat
        - seriennummerZertifikat
      x--orders:
        - uriSubCA
        - commonNameZertifikat
        - seriennummerZertifikat
      x--ignore-properties: []
      x-apidog-folder: ''
    EndpunktAdresse:
      type: object
      title: EndpunktAdresse
      properties:
        gwaManagement:
          type: string
          description: Endpunktadresse GWA Management
        gwaAdminService:
          type: string
          description: Endpunktadresse GWA Admin-Service
        gwaNTP:
          type: string
          description: Endpunktadresse GWA NTP (Zeitserver)
      x-apidog-orders:
        - gwaManagement
        - gwaAdminService
        - gwaNTP
      x--orders:
        - gwaManagement
        - gwaAdminService
        - gwaNTP
      x--ignore-properties: []
      x-apidog-folder: ''
    InfoAbweichung:
      title: InfoAbweichung
      type: object
      properties:
        abweichung1:
          type: string
          description: Information über Abweichung 1
        abweichung2:
          type: string
          description: Information über Abweichung 2
        abweichung3:
          type: string
          description: Information über Abweichung 3
        abweichung4:
          type: string
          description: Information über Abweichung 4
        abweichung5:
          type: string
          description: Information über Abweichung 5
      x-apidog-orders:
        - abweichung1
        - abweichung2
        - abweichung3
        - abweichung4
        - abweichung5
      x--orders:
        - abweichung1
        - abweichung2
        - abweichung3
        - abweichung4
        - abweichung5
      x--ignore-properties: []
      x-apidog-folder: ''
    AllgemeineInformationen:
      title: AllgemeineInformationen
      type: object
      properties:
        info1:
          type: string
          description: Allgemeine Info 1 Freier Text zur weiteren Erklärung
        info2:
          type: string
          description: Allgemeine Info 2 Freier Text zur weiteren Erklärung
        info3:
          type: string
          description: Allgemeine Info 3 Freier Text zur weiteren Erklärung
        info4:
          type: string
          description: Allgemeine Info 4 Freier Text zur weiteren Erklärung
        info5:
          type: string
          description: Allgemeine Info 5 Freier Text zur weiteren Erklärung
      x-apidog-orders:
        - info1
        - info2
        - info3
        - info4
        - info5
      x--orders:
        - info1
        - info2
        - info3
        - info4
        - info5
      x--ignore-properties: []
      x-apidog-folder: ''
    Anfragegrund:
      type: string
      title: Anfragegrund
      description: Anfragegrund
      enum:
        - ABGRENZUNG_VON_ENERGIEMENGEN
        - ABGRENZUNG
        - WECHSELEREIGNIS
        - ZWISCHENABLESUNG
        - DIREKTER_VERTRAG_MSB_AN
        - DIREKTER_VERTRAG_MSB_ANN
        - AENDERUNG_IM_LOKATIONSBUENDEL
        - NEUKONFIGURATION
        - KONFIGURATION_UNVERAENDERT
      x-apidog-enum:
        - value: ABGRENZUNG_VON_ENERGIEMENGEN
          name: Abgrenzung von Energiemengen
          description: Z46
        - value: ABGRENZUNG
          name: Abgrenzung
          description: Z47
        - value: WECHSELEREIGNIS
          name: Wechselereignis
          description: Z48
        - value: ZWISCHENABLESUNG
          name: Zwischenablesung
          description: Z49
        - value: DIREKTER_VERTRAG_MSB_AN
          name: Direkter Vertrag MSB - AN
          description: Z61
        - value: DIREKTER_VERTRAG_MSB_ANN
          name: Direkter Vertrag MSB - ANN
          description: Z62
        - value: AENDERUNG_IM_LOKATIONSBUENDEL
          name: Änderung im Lokationsbündel
          description: Z63
        - value: NEUKONFIGURATION
          name: Neukonfiguration
          description: Z64
        - value: KONFIGURATION_UNVERAENDERT
          name: Konfiguration unverändert
          description: Z65
      x-apidog-folder: ''
    BDEWArtikelnummer:
      type: string
      title: BDEWArtikelnummer
      description: BDEW Artikelnummer
      enum:
        - LEISTUNG
        - LEISTUNG_PAUSCHAL
        - GRUNDPREIS
        - REGELENERGIE_ARBEIT
        - REGELENERGIE_LEISTUNG
        - NOTSTROMLIEFERUNG_ARBEIT
        - NOTSTROMLIEFERUNG_LEISTUNG
        - RESERVENETZKAPAZITAET
        - RESERVELEISTUNG
        - ZUSAETZLICHE_ABLESUNG
        - PRUEFGEBUEHREN_AUSSERPLANMAESSIG
        - WIRKARBEIT
        - SINGULAER_GENUTZTE_BETRIEBSMITTEL
        - ABGABE_KWKG
        - ABSCHLAG
        - KONZESSIONSABGABE
        - ENTGELT_FERNAUSLESUNG
        - UNTERMESSUNG
        - BLINDMEHRARBEIT
        - ENTGELT_ABRECHNUNG
        - SPERRKOSTEN
        - ENTSPERRKOSTEN
        - MAHNKOSTEN
        - MEHR_MINDERMENGEN
        - INKASSOKOSTEN
        - BLINDMEHRLEISTUNG
        - ENTGELT_MESSUNG_ABLESUNG
        - ENTGELT_EINBAU_BETRIEB_WARTUNG_MESSTECHNIK
        - AUSGLEICHSENERGIE
        - AUSGLEICHSENERGIE_UNTERDECKUNG
        - ZAEHLEINRICHTUNG
        - WANDLER_MENGENUMWERTER
        - KOMMUNIKATIONSEINRICHTUNG
        - TECHNISCHE_STEUEREINRICHTUNG
        - PARAGRAF_19_STROM_NEV_UMLAGE
        - BEFESTIGUNGSEINRICHTUNG
        - OFFSHORE_HAFTUNGSUMLAGE
        - FIXE_ARBEITSENTGELTKOMPONENTE
        - FIXE_LEISTUNGSENTGELTKOMPONENTE
        - UMLAGE_ABSCHALTBARE_LASTEN
        - MEHRMENGE
        - MINDERMENGE
        - ENERGIESTEUER
        - SMARTMETER_GATEWAY
        - STEUERBOX
        - MSB_INKL_MESSUNG
        - ZUSATZDIENSTLEISTUNG_PARAGRAPH_35_2_1_MSBG
        - ZUSATZDIENSTLEISTUNG_PARAGRAPH_35_2_2_MSBG
        - ZUSATZDIENSTLEISTUNG_PARAGRAPH_35_2_3_MSBG
        - ZUSATZDIENSTLEISTUNG_PARAGRAPH_35_2_4_MSBG
        - ZUSATZDIENSTLEISTUNG_PARAGRAPH_35_2_5_MSBG
        - ZUSATZDIENSTLEISTUNG_PARAGRAPH_35_3_MSBG
        - ENTGELT_KAPAZITAETEN
      x-apidog-enum:
        - value: LEISTUNG
          name: Leistung
          description: 9990001 00005 3
        - value: LEISTUNG_PAUSCHAL
          name: Leistung pauschal
          description: 9990001 00007 9
        - value: GRUNDPREIS
          name: Grundpreis
          description: 9990001 00008 7
        - value: REGELENERGIE_ARBEIT
          name: ''
          description: ''
        - value: REGELENERGIE_LEISTUNG
          name: ''
          description: ''
        - value: NOTSTROMLIEFERUNG_ARBEIT
          name: ''
          description: ''
        - value: NOTSTROMLIEFERUNG_LEISTUNG
          name: ''
          description: ''
        - value: RESERVENETZKAPAZITAET
          name: Reservenetzkapazität
          description: 9990001 00016 0
        - value: RESERVELEISTUNG
          name: Reserveleistung
          description: 9990001 00017 8
        - value: ZUSAETZLICHE_ABLESUNG
          name: Zusätzliche Ablesung
          description: '9990001 00018 6 '
        - value: PRUEFGEBUEHREN_AUSSERPLANMAESSIG
          name: ''
          description: ''
        - value: WIRKARBEIT
          name: Wirkarbeit
          description: 9990001 00026 9
        - value: SINGULAER_GENUTZTE_BETRIEBSMITTEL
          name: singulär genutzte Betriebsmittel (z. B. Trafomiete, Leitungen)
          description: 9990001 00028 5
        - value: ABGABE_KWKG
          name: Abgabe KWKG
          description: 9990001 00033 4
        - value: ABSCHLAG
          name: Abschlag
          description: 9990001 00037 6
        - value: KONZESSIONSABGABE
          name: Konzessionsabgabe
          description: 9990001 00041 7
        - value: ENTGELT_FERNAUSLESUNG
          name: Entgelt für Fernauslesung
          description: 9990001 00043 3
        - value: UNTERMESSUNG
          name: Untermessung
          description: '9990001 00047 5 '
        - value: BLINDMEHRARBEIT
          name: Blindmehrarbeit
          description: 9990001 00050 8
        - value: ENTGELT_ABRECHNUNG
          name: Entgelt für Abrechnung
          description: 9990001 00053 2
        - value: SPERRKOSTEN
          name: ''
          description: ''
        - value: ENTSPERRKOSTEN
          name: ''
          description: ''
        - value: MAHNKOSTEN
          name: ''
          description: ''
        - value: MEHR_MINDERMENGEN
          name: ''
          description: ''
        - value: INKASSOKOSTEN
          name: ''
          description: ''
        - value: BLINDMEHRLEISTUNG
          name: ''
          description: ''
        - value: ENTGELT_MESSUNG_ABLESUNG
          name: Entgelt für Messung und Ablesung
          description: 9990001 00061 5
        - value: ENTGELT_EINBAU_BETRIEB_WARTUNG_MESSTECHNIK
          name: Entgelt für Einbau, Betrieb und Wartung der Messtechnik
          description: '9990001 00062 3 '
        - value: AUSGLEICHSENERGIE
          name: Ausgleichsenergie Überdeckung
          description: 9990001 00063 1
        - value: AUSGLEICHSENERGIE_UNTERDECKUNG
          name: Ausgleichsenergie Unterdeckung
          description: 9990001 00080 5
        - value: ZAEHLEINRICHTUNG
          name: Zähleinrichtung
          description: 9990001 00064 9
        - value: WANDLER_MENGENUMWERTER
          name: Wandler/Mengenumwerter
          description: 9990001 00065 7
        - value: KOMMUNIKATIONSEINRICHTUNG
          name: Kommunikationseinrichtung
          description: 9990001 00066 5
        - value: TECHNISCHE_STEUEREINRICHTUNG
          name: 'Technische Steuereinrichtung '
          description: '9990001 00067 3 '
        - value: PARAGRAF_19_STROM_NEV_UMLAGE
          name: § 19 StromNEV Umlage
          description: 9990001 00068 1
        - value: BEFESTIGUNGSEINRICHTUNG
          name: Befestigungseinrichtung (z. B. Zählertafel)
          description: 9990001 00069 9
        - value: OFFSHORE_HAFTUNGSUMLAGE
          name: Offshore-Netzumlage
          description: '9990001 00070 6 '
        - value: FIXE_ARBEITSENTGELTKOMPONENTE
          name: Fixe Arbeitsentgeltkomponente
          description: 9990001 00071 4
        - value: FIXE_LEISTUNGSENTGELTKOMPONENTE
          name: Fixe Leistungsentgeltkomponente
          description: 9990001 00072 2
        - value: UMLAGE_ABSCHALTBARE_LASTEN
          name: 'Umlage abschaltbare Lasten '
          description: 9990001 00073 0
        - value: MEHRMENGE
          name: Mehrmenge
          description: 9990001 00074 8
        - value: MINDERMENGE
          name: Mindermenge
          description: 9990001 00075 6
        - value: ENERGIESTEUER
          name: Energiesteuer
          description: 9990001 00076 4
        - value: SMARTMETER_GATEWAY
          name: Smartmeter-Gateway
          description: 9990001 00077 2
        - value: STEUERBOX
          name: Steuerbox
          description: 9990001 00078 0
        - value: MSB_INKL_MESSUNG
          name: Entgelt für Messstellenbetrieb
          description: 9990001 00079 8
        - value: ZUSATZDIENSTLEISTUNG_PARAGRAPH_35_2_1_MSBG
          name: Zusatzdienstleistung nach § 35 Abs. 2 Nr. 1 MsbG
          description: 9990001 00081 3
        - value: ZUSATZDIENSTLEISTUNG_PARAGRAPH_35_2_2_MSBG
          name: Zusatzdienstleistung nach § 35 Abs. 2 Nr. 2 MsbG
          description: 9990001 00082 1
        - value: ZUSATZDIENSTLEISTUNG_PARAGRAPH_35_2_3_MSBG
          name: Zusatzdienstleistung nach § 35 Abs. 2 Nr. 3 MsbG
          description: 9990001 00083 9
        - value: ZUSATZDIENSTLEISTUNG_PARAGRAPH_35_2_4_MSBG
          name: Zusatzdienstleistung nach § 35 Abs. 2 Nr. 4 MsbG
          description: 9990001 00084 7
        - value: ZUSATZDIENSTLEISTUNG_PARAGRAPH_35_2_5_MSBG
          name: Zusatzdienstleistung nach § 35 Abs. 2 Nr. 5 MsbG
          description: 9990001 00085 5
        - value: ZUSATZDIENSTLEISTUNG_PARAGRAPH_35_3_MSBG
          name: Zusatzdienstleistung nach § 35 Abs. 3 MsbG
          description: 9990001 00086 3
        - value: ENTGELT_KAPAZITAETEN
          name: 'Entgelt für Kapazitäten '
          description: 9990001 00087 1
      x-apidog-folder: ''
    Energieerfassung:
      type: string
      title: Energieerfassung
      description: Energieerfassung
      enum:
        - SEPARAT_ERFASSEN
        - NICHT_SEPARAT_ERFASSEN
      x-apidog-enum:
        - value: SEPARAT_ERFASSEN
          name: >-
            Energie in Schwachlastzeiten im Zusammenhang mit
            SchwachlastKonzessionsabgabe separat erfassen
          description: ZA9
        - value: NICHT_SEPARAT_ERFASSEN
          name: >-
            Energie in Schwachlastzeiten im Zusammenhang mit dem Entfall der
            Schwachlast-Konzessionsabgabe nicht separat erfassen
          description: ZB0
      x-apidog-folder: ''
    DefinitionsTyp:
      type: string
      title: DefinitionsTyp
      description: DefinitionsTyp
      enum:
        - ZAEHLZEIT
        - SCHALTZEIT
        - LEISTUNGSKURVEN
      x-apidog-enum:
        - value: ZAEHLZEIT
          name: Zählzeitdefinition
          description: Z42
        - value: SCHALTZEIT
          name: Schaltzeitdefinition
          description: Z69
        - value: LEISTUNGSKURVEN
          name: Leistungskurvendefinition
          description: Z70
      x-apidog-folder: ''
    Geschaeftspartner:
      title: Geschaeftspartner
      type: object
      properties:
        boTyp: *ref_2
        versionStruktur:
          type: string
          default: '1'
          description: versionStruktur
        anrede:
          type: string
          description: |-
            Die Anrede für den GePa, Z.B. Herr.
            Z04 Korrespondenzanschrift des Kunden des Lieferanten
            PI 55001 55600 55601 55013 55014 55043 55168 55169
        name1:
          type: string
          description: >-
            Erster Teil des Namens. Hier kann der Firmenname oder bei
            Privatpersonen beispielsweise der Nachname dargestellt werden.
            Beispiele: Yellow Strom GmbH oder Hagen
        name2:
          type: string
          description: >-
            Zweiter Teil des Namens. Hier kann der eine Erweiterung zum
            Firmennamen oder bei Privatpersonen beispielsweise der Vorname
            dargestellt werden. Beispiele: Bereich Süd oder Nina
        name3:
          type: string
          description: >-
            Dritter Teil des Namens. Hier können weitere Ergänzungen zum
            Firmennamen oder bei Privatpersonen Zusätze zum  Namen dargestellt
            werden. Beispiele: und Afrika oder Sängerin
        name4:
          type: string
          description: Name 4
        umsatzsteuerId:
          type: string
          description: 'Die Umsatzsteuer-ID des Geschäftspartners. Beispiel: DE 813281825'
        glaeubigerId:
          type: string
          description: >-
            Die Gläubiger-ID welche im Zahlungsverkehr verwendet wird- Z.B. DE
            47116789
        emailAdresse:
          type: string
          description: email Adresse
        website:
          type: string
          description: 'Internetseite des Marktpartners. Beispiel: www.mp-energie.de'
        gewerbekennzeichnung:
          type: boolean
          description: >-
            Kennzeichnung ob es sich um einen Gewerbe/Unternehmen
            (gewerbeKennzeichnung = true)

            oder eine Privatperson handelt. (gewerbeKennzeichnung = false)

            Z01 Struktur von Personennamen

            Z02 Struktur der Firmenbezeichnung
        hrnummer:
          type: string
          description: Handelsregisternummer des Geschäftspartners
        amtsgericht:
          type: string
          description: >-
            Amtsgericht bzw Handelsregistergericht, das die
            Handelsregisternummer herausgegeben hat
        partneradresse: *ref_3
        externeKundenummerLieferant:
          type: string
          description: externeKundenummerLieferant
        externeReferenzen:
          type: array
          items:
            $ref: '#/components/schemas/ExterneReferenz'
          description: >-
            Hier können IDs anderer Systeme hinterlegt werden (z.B. eine
            SAP-GP-Nummer) (Details siehe ExterneReferenz)
        geschaeftspartnerrolle:
          type: array
          items:
            $ref: '#/components/schemas/Geschaeftspartnerrolle'
          description: |-
            Rolle, die der Geschäftspartner hat (z.B. Interessent, Kunde).
            NAD Z09 ORDERS
            PI 17101 17003
            NAD Kunde des Messstellenbetreibers ORDERS
            PI 17126
        kontaktweg:
          type: array
          items:
            $ref: '#/components/schemas/Kontaktart'
          description: Bevorzugter Kontaktweg des Geschäftspartners.
        ansprechpartner:
          $ref: '#/components/schemas/Ansprechpartner'
          description: >-
            Ansprechpartner as in EDIFACT CTA+IC' COM+?+3222271020:TE', that
            includes e.g. the phone number of customer.
      required:
        - boTyp
        - versionStruktur
      x-apidog-orders:
        - boTyp
        - versionStruktur
        - anrede
        - name1
        - name2
        - name3
        - name4
        - umsatzsteuerId
        - glaeubigerId
        - emailAdresse
        - website
        - gewerbekennzeichnung
        - hrnummer
        - amtsgericht
        - partneradresse
        - externeKundenummerLieferant
        - externeReferenzen
        - geschaeftspartnerrolle
        - kontaktweg
        - ansprechpartner
      examples:
        - $ref: >-
            https://raw.githubusercontent.com/conuti-gmbh/bo4e-schema/master/docs/examples/bo/Geschaeftspartner.json
      x--orders:
        - boTyp
        - versionStruktur
        - anrede
        - name1
        - name2
        - name3
        - name4
        - umsatzsteuerId
        - glaeubigerId
        - emailAdresse
        - website
        - gewerbekennzeichnung
        - hrnummer
        - amtsgericht
        - partneradresse
        - externeKundenummerLieferant
        - externeReferenzen
        - geschaeftspartnerrolle
        - kontaktweg
        - ansprechpartner
      x--ignore-properties: []
      x-apidog-folder: ''
    Ansprechpartner:
      title: Ansprechpartner
      type: object
      properties:
        boTyp: *ref_2
        versionStruktur:
          type: string
          default: '1'
          description: versionStruktur
        nachname:
          type: string
          description: Nachname (Familienname) des Ansprechpartners
        eMailAdresse:
          type: string
          description: E-Mail Adresse
        rufnummern:
          type: array
          items:
            $ref: '#/components/schemas/Rufnummer'
          description: >-
            Liste der Telefonnummern, unter denen der Ansprechpartner erreichbar
            ist.
      required:
        - boTyp
        - versionStruktur
      x-apidog-orders:
        - boTyp
        - versionStruktur
        - nachname
        - eMailAdresse
        - rufnummern
      examples:
        - $ref: >-
            https://raw.githubusercontent.com/conuti-gmbh/bo4e-schema/master/docs/examples/bo/Ansprechpartner.json
      x--orders:
        - boTyp
        - versionStruktur
        - nachname
        - eMailAdresse
        - rufnummern
      x--ignore-properties: []
      x-apidog-folder: ''
    Rufnummer:
      title: Rufnummer
      type: object
      properties:
        nummerntyp:
          $ref: '#/components/schemas/Rufnummernart'
          description: |-
            Art des Kommunikationsmittels
            COM
        rufnummer:
          type: string
          description: Rufnummer
      x-apidog-orders:
        - nummerntyp
        - rufnummer
      x--orders:
        - nummerntyp
        - rufnummer
      x--ignore-properties: []
      x-apidog-folder: ''
    Rufnummernart:
      type: string
      title: Rufnummernart
      description: Rufnummernart
      enum:
        - RUF_ZENTRALE
        - FAX_ZENTRALE
        - SAMMELRUF
        - SAMMELFAX
        - ABTEILUNGRUF
        - ABTEILUNGFAX
        - RUF_DURCHWAHL
        - FAX_DURCHWAHL
        - MOBIL_NUMMER
      x-apidog-enum:
        - value: RUF_ZENTRALE
          name: weiteres Telefon
          description: AJ
        - value: FAX_ZENTRALE
          name: ''
          description: ''
        - value: SAMMELRUF
          name: ''
          description: ''
        - value: SAMMELFAX
          name: ''
          description: ''
        - value: ABTEILUNGRUF
          name: ''
          description: ''
        - value: ABTEILUNGFAX
          name: ''
          description: ''
        - value: RUF_DURCHWAHL
          name: Telefon
          description: TE
        - value: FAX_DURCHWAHL
          name: Telefax
          description: FX
        - value: MOBIL_NUMMER
          name: Handy
          description: AL
      x-apidog-folder: ''
    Kontaktart:
      title: Kontaktart
      type: string
      enum:
        - ANSCHREIBEN
        - TELEFONAT
        - FAX
        - E_MAIL
        - SMS
      description: >-
        Gibt an, auf welchem Weg die Person oder der Geschäftspartner
        kontaktiert werden kann
      x-apidog-folder: ''
    Geschaeftspartnerrolle:
      type: string
      title: Geschaeftspartnerrolle
      description: Geschaeftspartnerrolle
      enum:
        - KUNDE
        - LIEFERANT
        - DIENSTLEISTER
        - INTERESSENT
        - MARKTPARTNER
        - EIGENTUEMER
        - HAUSVERWALTER
        - KORRESPONDENZEMPFAENGER
        - ABLESEKARTENEMPFAENGER
      x-apidog-enum:
        - value: KUNDE
          name: ''
          description: ''
        - value: LIEFERANT
          name: ''
          description: ''
        - value: DIENSTLEISTER
          name: ''
          description: ''
        - value: INTERESSENT
          name: ''
          description: ''
        - value: MARKTPARTNER
          name: ''
          description: ''
        - value: EIGENTUEMER
          name: ''
          description: ''
        - value: HAUSVERWALTER
          name: ''
          description: ''
        - value: KORRESPONDENZEMPFAENGER
          name: ''
          description: ''
        - value: ABLESEKARTENEMPFAENGER
          name: ''
          description: ''
      x-apidog-folder: ''
    ExterneReferenz:
      title: ExterneReferenz
      type: object
      properties:
        exRefName:
          type: string
          enum:
            - Kundennummer beim Lieferanten
            - Kundennummer beim Altlieferanten
          description: >-
            Bezeichnung der externen Referenz, Kundennummer beim Lieferanten,
            bezieht sich auf das vorangegangene NAD Segment

            RFF AVC

            PI 55109 55137 

            RFF AVC Kundennummer beim Lieferanten ORDERS

            PI 17101
        exRefWert:
          type: string
          description: >-
            Kundennummer beim Altieferanten - Angabe von Referenzen für
            Rückmeldungen und Anfragen

            PI 55109 55137 

            ORDERS PI 17101
      x-apidog-orders:
        - exRefName
        - exRefWert
      x--orders:
        - exRefName
        - exRefWert
      x--ignore-properties: []
      x-apidog-folder: ''
    Energierichtung:
      type: string
      title: Energierichtung
      description: Spezifiziert die Energierichtung einer Markt- und/oder Messlokation
      enum:
        - AUSSP
        - EINSP
      x-apidog-enum:
        - value: AUSSP
          name: Verbrauch
          description: 'Z07 / Z71 '
        - value: EINSP
          name: Erzeugung
          description: 'Z06 / Z72 '
      x-apidog-folder: ''
    Preis:
      title: Preis
      type: object
      properties:
        wert:
          type: number
          format: float
          description: |-
            Wert Geldbetrag
            QUOTES CAL Berechnungspreis
            PI 15001 15002 15003
        einheit:
          $ref: '#/components/schemas/Waehrungseinheit'
          description: |-
            Referenzwährung EUR
            CUX 2 
            PI 19116 
        bezugswert:
          $ref: '#/components/schemas/Mengeneinheit'
          description: |-
            Maßeinheit
            QUOTES PI 15001 15002 15003
            INVOIC
        status:
          $ref: '#/components/schemas/Preisstatus'
          description: nicht in Benutzung
        menge:
          type: integer
          description: menge
        minimaleMenge:
          type: integer
          description: minimale Menge
        maximaleMenge:
          type: integer
          description: maximale Menge
        preisart:
          $ref: '#/components/schemas/Preisart'
      x-apidog-orders:
        - wert
        - einheit
        - bezugswert
        - status
        - menge
        - minimaleMenge
        - maximaleMenge
        - preisart
      x--orders:
        - wert
        - einheit
        - bezugswert
        - status
        - menge
        - minimaleMenge
        - maximaleMenge
        - preisart
      x--ignore-properties: []
      x-apidog-folder: ''
    Preisart:
      type: string
      title: Preisart
      enum:
        - EINRICHTUNGSPREIS
        - TRANSAKTIONSPREIS
        - BETRIEBSPREIS
      description: Preisart Code
      x-apidog-folder: ''
    Preisstatus:
      title: Preisstatus
      type: string
      enum:
        - VORLAEUFIG
        - ENDGUELTIG
      description: Preisstatus
      x-apidog-folder: ''
    Mengeneinheit:
      type: string
      title: Mengeneinheit
      description: >-
        Einheit: Messgrößen, die per Messung oder Vorgabe ermittelt werden
        können
      enum:
        - W
        - WH
        - KW
        - KWH
        - KVARH
        - MW
        - MWH
        - STUECK
        - KUBIKMETER
        - STUNDE
        - TAG
        - MONAT
        - JAHR
        - PROZENT
        - ANZAHL
        - VAR
        - KVAR
        - VARH
        - KWHK
        - Z16
        - KWT
      x-apidog-enum:
        - value: W
          name: ''
          description: ''
        - value: WH
          name: ''
          description: ''
        - value: KW
          name: ''
          description: ''
        - value: KWH
          name: Kilowattstunde
          description: KWH
        - value: KVARH
          name: ''
          description: ''
        - value: MW
          name: ''
          description: ''
        - value: MWH
          name: ''
          description: ''
        - value: STUECK
          name: Stück
          description: H87
        - value: KUBIKMETER
          name: ''
          description: ''
        - value: STUNDE
          name: ''
          description: ''
        - value: TAG
          name: Tag
          description: ZD8
        - value: MONAT
          name: Monat
          description: MON
        - value: JAHR
          name: Jahr
          description: ANN
        - value: PROZENT
          name: Prozent
          description: P1
        - value: ANZAHL
          name: ''
          description: ''
        - value: VAR
          name: ''
          description: ''
        - value: KVAR
          name: ''
          description: ''
        - value: VARH
          name: ''
          description: ''
        - value: KWHK
          name: ''
          description: ''
        - value: Z16
          name: kWh/K (Kilowatt-Stunde/Kelvin)
          description: Z16
        - value: KWT
          name: Kilowatt
          description: ''
      x-apidog-folder: ''
    Waehrungseinheit:
      title: Waehrungseinheit
      type: string
      enum:
        - EUR
        - CT
      description: Waehrungseinheit
      x-apidog-folder: ''
    Adresse:
      title: Adresse
      type: object
      properties:
        postleitzahl:
          type: string
          description: Postleitzahl
        ort:
          type: string
          description: Ort
        strasse:
          type: string
          description: Strasse
        hausnummer:
          type: string
          description: Hausnummer und Ergänzung
        postfach:
          type: string
          description: Postfach
        adresszusatz:
          type: string
          description: Adresszusatz
        coErgaenzung:
          type: string
          description: coErgaenzung
        landescode:
          $ref: '#/components/schemas/Landescode'
          description: Landescode
        ortsteil:
          type: string
          description: Ortsteil
        zusatzInformation:
          $ref: '#/components/schemas/AdresszusatzInformation'
          description: Zusatzinformation zur Identifizierung, Zeile für Name und Anschrift
      x-apidog-orders:
        - postleitzahl
        - ort
        - strasse
        - hausnummer
        - postfach
        - adresszusatz
        - coErgaenzung
        - landescode
        - ortsteil
        - zusatzInformation
      x--orders:
        - postleitzahl
        - ort
        - strasse
        - hausnummer
        - postfach
        - adresszusatz
        - coErgaenzung
        - landescode
        - ortsteil
        - zusatzInformation
      x--ignore-properties: []
      x-apidog-folder: ''
    AdresszusatzInformation:
      title: AdresszusatzInformation
      type: object
      properties:
        zusatz1:
          type: string
          description: Adresszusatz 1
        zusatz2:
          type: string
          description: Adresszusatz 2
        zusatz3:
          type: string
          description: Adresszusatz 3
        zusatz4:
          type: string
          description: Adresszusatz 4
        zusatz5:
          type: string
          description: Adresszusatz 5
      x-apidog-orders:
        - zusatz1
        - zusatz2
        - zusatz3
        - zusatz4
        - zusatz5
      x--orders:
        - zusatz1
        - zusatz2
        - zusatz3
        - zusatz4
        - zusatz5
      x--ignore-properties: []
      x-apidog-folder: ''
    Landescode:
      title: Landescode
      type: string
      enum:
        - AC
        - AD
        - AE
        - AF
        - AG
        - AI
        - AL
        - AM
        - AN
        - AO
        - AQ
        - AR
        - AS
        - AT
        - AU
        - AW
        - AX
        - AZ
        - BA
        - BB
        - BD
        - BE
        - BF
        - BG
        - BH
        - BI
        - BJ
        - BL
        - BM
        - BN
        - BO
        - BQ
        - BR
        - BS
        - BT
        - BU
        - BV
        - BW
        - BY
        - BZ
        - CA
        - CC
        - CD
        - CF
        - CG
        - CH
        - CI
        - CK
        - CL
        - CM
        - CN
        - CO
        - CP
        - CR
        - CS
        - CU
        - CV
        - CW
        - CX
        - CY
        - CZ
        - DE
        - DG
        - DJ
        - DK
        - DM
        - DO
        - DZ
        - EA
        - EC
        - EE
        - EG
        - EH
        - ER
        - ES
        - ET
        - EU
        - FI
        - FJ
        - FK
        - FM
        - FO
        - FR
        - FX
        - GA
        - GB
        - GD
        - GE
        - GF
        - GG
        - GH
        - GI
        - GL
        - GM
        - GN
        - GP
        - GQ
        - GR
        - GS
        - GT
        - GU
        - GW
        - GY
        - HK
        - HM
        - HN
        - HR
        - HT
        - HU
        - IC
        - ID
        - IE
        - IL
        - IM
        - IN
        - IO
        - IQ
        - IR
        - IS
        - IT
        - JE
        - JM
        - JO
        - JP
        - KE
        - KG
        - KH
        - KI
        - KM
        - KN
        - KP
        - KR
        - KW
        - KY
        - KZ
        - LA
        - LB
        - LC
        - LI
        - LK
        - LR
        - LS
        - LT
        - LU
        - LV
        - LY
        - MA
        - MC
        - MD
        - ME
        - MF
        - MG
        - MH
        - MK
        - ML
        - MM
        - MN
        - MO
        - MP
        - MQ
        - MR
        - MS
        - MT
        - MU
        - MV
        - MW
        - MX
        - MY
        - MZ
        - NA
        - NC
        - NE
        - NF
        - NG
        - NI
        - NL
        - 'NO'
        - NP
        - NR
        - NT
        - NU
        - NZ
        - OM
        - PA
        - PE
        - PF
        - PG
        - PH
        - PK
        - PL
        - PM
        - PN
        - PR
        - PS
        - PT
        - PW
        - PY
        - QA
        - RE
        - RO
        - RS
        - RU
        - RW
        - SA
        - SB
        - SC
        - SD
        - SE
        - SF
        - SG
        - SH
        - SI
        - SJ
        - SK
        - SL
        - SM
        - SN
        - SO
        - SR
        - SS
        - ST
        - SU
        - SV
        - SX
        - SY
        - SZ
        - TA
        - TC
        - TD
        - TF
        - TG
        - TJ
        - TK
        - TL
        - TM
        - TN
        - TO
        - TP
        - TR
        - TT
        - TV
        - TW
        - TZ
        - UA
        - UG
        - UK
        - UM
        - US
        - UY
        - UZ
        - VA
        - VC
        - VE
        - VG
        - VI
        - VN
        - VU
        - WF
        - WS
        - XK
        - YE
        - YT
        - YU
        - ZA
        - ZM
        - ZR
        - ZW
      description: Der ISO-Landescode als Enumeration
      x-apidog-folder: ''
    Sparte:
      type: string
      title: Sparte
      description: Division
      enum:
        - STROM
        - GAS
        - FERNWAERME
        - NAHWAERME
        - WASSER
        - ABWASSER
      x-apidog-enum:
        - value: STROM
          name: Sparte Strom
          description: Represents electricity as the utility division
        - value: GAS
          name: Sparte Gas
          description: Represents natural gas as the utility division
        - value: FERNWAERME
          name: Sparte Fernwärme
          description: Represents district heating as the utility division
        - value: NAHWAERME
          name: Sparte Nahwärme
          description: Represents local heating as the utility division
        - value: WASSER
          name: Sparte Wasser
          description: Represents water supply as the utility division
        - value: ABWASSER
          name: Sparte Abwasser
          description: Represents wastewater services as the utility division
      examples:
        - STROM
      x-apidog-folder: ''
    BOTyp:
      title: BOTyp
      type: string
      description: Typ des BO
      enum:
        - ANSPRECHPARTNER
        - AVIS
        - ENERGIEMENGE
        - GESCHAEFTSOBJEKT
        - GESCHAEFTSPARTNER
        - MARKTLOKATION
        - MARKTTEILNEHMER
        - MESSLOKATION
        - ZAEHLER
        - KOSTEN
        - TARIF
        - PREISBLATT
        - PREISBLATTNETZNUTZUNG
        - PREISBLATTMESSUNG
        - PREISBLATTUMLAGEN
        - PREISBLATTDIENSTLEISTUNG
        - PREISBLATTKONZESSIONSABGABE
        - ZEITREIHE
        - LASTGANG
        - HANDELSUNSTIMMIGKEIT
        - ANFRAGE
        - AUFTRAG
        - STATUSMITTEILUNG
        - BERECHNUNGSFORMEL
        - RECHNUNG
        - BILANZIERUNG
        - NETZNUTZUNGSVERTRAG
        - MESSSTELLENBETRIEBSVERTRAG
        - ENERGIELIEFERVERTRAG
        - SPERRAUFTRAG
        - ANGEBOT
        - TRANCHE
        - KOMMUNIKATIONSDATEN
        - ZAEHLZEITDEFINITION
        - SCHALTZEITDEFINITION
        - LEISTUNGSKURVENDEFINITION
        - NETZLOKATION
        - STEUERBARE_RESSOURCE
        - TECHNISCHE_RESSOURCE
        - AD_HOC_STEUERKANAL
        - LOKATIONSBUENDEL
        - WERTE_NACH_TYP2
        - REKLAMATION
        - STATUSBERICHT
        - VERTRAG
        - BILANZKREIS
        - VERWENDUNGSZEITRAUM
        - TARIFINFO
      x-apidog-folder: ''
  securitySchemes:
    bearer:
      type: http
      scheme: bearer
servers:
  - url: ''
    description: Cloud Mock
security:
  - bearer: []

```
