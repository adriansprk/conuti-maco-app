# Marktlokation identifizieren

## OpenAPI Specification

```yaml
openapi: 3.0.1
info:
  title: ''
  description: ''
  version: 1.0.0
paths:
  /identifyMarketlocationBasic:
    post:
      summary: Marktlokation identifizieren
      deprecated: false
      description: >+
        Identifiziert zu einem definierten Stichtag **alle** zugehörigen
        **Marktlokationen (MaLo)**

        anhand übergebener Identifikationsmerkmale.


        ### Fachlicher Zweck


        Der Aufrufer kennt die gesuchten Lokationen nicht (oder nicht sicher)
        über ihre ID, sondern

        nur über andere Merkmale — z. B. eine Adresse, eine Zählernummer oder
        eine Kundenreferenz.

        Die Methode löst diese Merkmale im Backend gegen den Datenbestand auf
        und liefert die

        zugeordneten Lokationen im gewünschten Lokationstyp zurück.


        Da die übergebenen Merkmale fachlich nicht zwingend eindeutig sind (eine
        Lokationsadresse

        kann z. B. für ein ganzes Gebäude mehrere Messlokationen umfassen),
        liefert die Methode

        grundsätzlich eine **Trefferliste**. Eine Treffermenge größer 1 ist ein
        reguläres fachliches

        Ergebnis und kein Fehlerfall.x


        ### Identifikationsmerkmale (`stammdaten`)


        Es kann ein einzelnes Merkmal oder eine beliebige Kombination übergeben
        werden. Alle

        übergebenen Merkmale werden UND-verknüpft ausgewertet — je mehr Merkmale
        gesetzt sind,

        desto stärker wird die Treffermenge eingegrenzt:


        | Container | Merkmale |

        |---|---|

        | `MARKTLOKATION` | Marktlokations-ID, Energierichtung,
        Lokationsadresse, Katasterinformation, Geokoordinaten |

        | `MESSLOKATION` | Messlokations-ID, Messadresse |

        | `TRANCHE` | Tranchen-ID |

        | `ZAEHLER` | Zählernummer |

        | `ENERGIELIEFERVERTRAG` | Vertragsart, Vertragspartner inkl. externer
        Referenzen (Kunden-/Vertragskontonummern) |

        | `NETZNUTZUNGSVERTRAG` | Vertragsart, Sparte, Vertragszeitraum,
        Vertragskonditionen |


        Identifikationsmerkmal und gewünschter Rückgabetyp sind unabhängig
        voneinander: So können

        über eine Zählernummer die zugehörigen Marktlokationen oder über eine
        Marktlokations-ID die

        zugehörigen Messlokationen ermittelt werden.


        ### Zeitlicher Bezug (`transaktionsdaten.ausfuehrungsdatum`)


        Die Identifikation erfolgt **stichtagsbezogen**: Ausgewertet wird
        ausschließlich der

        Datenstand, der zum angegebenen Zeitpunkt gültig ist. Anfragen mit
        identischen Merkmalen,

        aber unterschiedlichem Ausführungsdatum können daher bewusst zu
        unterschiedlichen

        Ergebnissen führen (z. B. nach Gerätewechsel, Adressänderung oder
        Lieferantenwechsel).


        Der Zeitpunkt wird in UTC übergeben und muss umgerechnet einem
        Tagesbeginn (00:00 Uhr)

        gesetzlicher deutscher Zeit entsprechen.


        Die Mengensteuerung liegt **nicht** im Body, sondern in HTTP-Headern
        (siehe nächster

        Abschnitt). Der Body transportiert ausschließlich Fachdaten.


        ### Begrenzung und Blättern (HTTP-Header)


        Die Schnittstelle ist so ausgelegt, dass sie **im Normalfall ohne
        Paginierung auskommt**:

        Ohne die beiden Anfrage-Header wird die vollständige Treffermenge einer
        üblichen

        Identifikationsanfrage in einem einzigen Aufruf beantwortet. Blättern
        ist der Ausnahmefall

        für ungewöhnlich unscharfe Anfragen — nicht der Regelweg.


        **Anfrage-Header** (beide optional):


        | Header | Wertebereich | Default | Bedeutung |

        |---|---|---|---|

        | `Treffer-Max-Anzahl` | 1 … 500 | 20 | Maximale Anzahl der in einer
        Antwort gelieferten Lokationen (Seitengröße) |

        | `Treffer-Offset` | 0 … 10000 | 0 | Anzahl der zu überspringenden
        Treffer — nur für das Nachladen weiterer Seiten |


        **Antwort-Header** (immer gesetzt):


        | Header | Bedeutung |

        |---|---|

        | `Treffer-Offset` | Der tatsächlich angewendete Versatz (Echo des
        Requests bzw. `0`) |

        | `Treffer-Anzahl` | Anzahl der in **dieser Antwort** gelieferten
        Lokationen (= Länge des Arrays) |

        | `Treffer-Gesamtanzahl` | Anzahl **aller** zum Stichtag passenden
        Lokationen, unabhängig von Offset und Seitengröße |

        | `Treffer-Weitere-Vorhanden` | `true`, wenn hinter dieser Seite weitere
        Treffer liegen (`Treffer-Offset + Treffer-Anzahl <
        Treffer-Gesamtanzahl`) |


        - **Seitengröße:** `Treffer-Max-Anzahl` begrenzt die Anzahl gelieferter
        Lokationen. Der
          Default von 20 deckt eindeutige und nahezu eindeutige Anfragen (Zählernummer,
          Kundenreferenz, vollständige Adresse) vollständig ab; eine Kürzung tritt bei unscharfen
          Merkmalen auf, etwa einer Adresse ohne Hausnummer oder einem Mehrfamilienhaus.
        - **Harter Server-Cap:** Der Maximalwert von **500** ist serverseitig
        festgelegt und kann
          vom Aufrufer nicht überschritten werden. Werte außerhalb der zulässigen Bereiche sowie
          nicht-numerische Header-Werte werden mit `400 Bad Request` abgelehnt — sie werden
          **nicht** stillschweigend auf den Cap gekappt.
        - **Versatz:** `Treffer-Offset` überspringt die ersten n Treffer der
        sortierten
          Gesamtmenge. Die nächste Seite wird angefordert mit
          `Treffer-Offset_neu = Treffer-Offset + Treffer-Anzahl`. `0` entspricht dem Weglassen des
          Headers.
        - **Immer `200 OK`:** Auch die gekürzte Antwort wird mit 200
        beantwortet, nicht mit
          `206 Partial Content`. `Range`/`Content-Range` kommen bewusst nicht zum Einsatz:
          Range-Handling ist laut RFC 9110 ausschließlich für `GET` definiert und muss bei `POST`
          ignoriert werden.
        - **Deterministische Sortierung:** Die Gesamtmenge wird vor dem Anwenden
        von Offset und
          Seitengröße stabil aufsteigend nach der Lokations-ID sortiert. Nur dadurch sind Seiten
          überschneidungs- und lückenfrei.
        - **Kein Snapshot:** Es gibt keinen Cursor und keine serverseitige
        Ergebniskonservierung.
          Seiten sind konsistent, solange sich der zum Stichtag gültige Datenbestand zwischen den
          Aufrufen nicht ändert. Bei sehr großen Treffermengen ist die fachlich bessere Reaktion,
          die Identifikationsmerkmale zu verfeinern, statt über viele Seiten zu blättern.


        ### Ergebnis


        Der Antwort-Body ist ein **flaches Array auf Root-Ebene** mit 0 … n
        ermittelten

        Lokationen — kein umgebender Container. Die Einträge entsprechen
        unverändert dem

        bisherigen Einzelergebnis.

        Sämtliche Metadaten liegen in den Antwort-Headern.


        ```http

        HTTP/1.1 200 OK

        Content-Type: application/json

        Treffer-Offset: 0

        Treffer-Anzahl: 2

        Treffer-Gesamtanzahl: 2

        Treffer-Weitere-Vorhanden: false


        [
          { "boTyp": "MARKTLOKATION", "versionStruktur": "1", "marktlokationsId": "50754496000" },
          { "boTyp": "MARKTLOKATION", "versionStruktur": "1", "marktlokationsId": "50754497001" }
        ]

        ```


        Fallunterscheidung:


        - **Kein Treffer** → leeres Array `[]`, `Treffer-Anzahl: 0`,
          `Treffer-Gesamtanzahl: 0`, `Treffer-Weitere-Vorhanden: false`. Dies ist ein gültiges
          fachliches Ergebnis und keine technische Störung (kein Fehler-Response, HTTP 200).
        - **Genau ein Treffer** → Array mit einem Element. Es gibt keinen
        abweichenden Sonderfall
          für die eindeutige Zuordnung.
        - **Mehrere Treffer** → alle passenden Lokationen bis zur Seitengröße.
        Mehrdeutigkeit führt
          ausdrücklich **nicht** mehr zu einem leeren Ergebnis; die Auflösung obliegt dem Aufrufer.
        - **Weitere Seiten vorhanden** → `Treffer-Weitere-Vorhanden: true`. Der
        Aufrufer kann die
          Merkmale verfeinern oder die Folgeseite mit
          `Treffer-Offset = Treffer-Offset + Treffer-Anzahl` abrufen. Auch dies ist kein
          Fehler-Response.
        - **`Treffer-Offset` hinter dem Ende der Treffermenge** → leeres Array
        bei gefülltem
          `Treffer-Gesamtanzahl`, `Treffer-Weitere-Vorhanden: false`, HTTP 200.




      operationId: IDENTIFIZIEREN_MARKTLOKATION_BASIS
      tags:
        - Schnittstellen/BO4E Lesen (Backend)
        - LESEN | READ
      parameters: []
      requestBody:
        content:
          application/json:
            schema:
              type: object
              properties:
                stammdaten:
                  type: object
                  properties:
                    MARKTLOKATION:
                      type: array
                      items:
                        type: object
                        properties:
                          boTyp:
                            type: string
                          versionStruktur:
                            type: string
                          marktlokationsId:
                            type: string
                          energierichtung:
                            type: string
                          lokationsadresse:
                            type: object
                            properties:
                              postleitzahl:
                                type: string
                              ort:
                                type: string
                              strasse:
                                type: string
                              hausnummer:
                                type: string
                              postfach:
                                type: string
                              adresszusatz:
                                type: string
                              coErgaenzung:
                                type: string
                              landescode:
                                type: string
                              ortsteil:
                                type: string
                              zusatzInformation:
                                type: object
                                properties:
                                  zusatz1:
                                    type: string
                                  zusatz2:
                                    type: string
                                  zusatz3:
                                    type: string
                                  zusatz4:
                                    type: string
                                  zusatz5:
                                    type: string
                                required:
                                  - zusatz1
                                  - zusatz2
                                  - zusatz3
                                  - zusatz4
                                  - zusatz5
                                x-apidog-orders:
                                  - zusatz1
                                  - zusatz2
                                  - zusatz3
                                  - zusatz4
                                  - zusatz5
                                x-apidog-ignore-properties: []
                            required:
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
                            x-apidog-ignore-properties: []
                          katasterinformation:
                            type: object
                            properties:
                              gemarkung_flur:
                                type: string
                              flurstueck:
                                type: string
                              flurstueckNummer:
                                type: string
                            required:
                              - gemarkung_flur
                              - flurstueck
                              - flurstueckNummer
                            x-apidog-orders:
                              - gemarkung_flur
                              - flurstueck
                              - flurstueckNummer
                            x-apidog-ignore-properties: []
                          geokoordinaten:
                            type: object
                            properties:
                              breitengrad:
                                type: string
                              laengengrad:
                                type: string
                              ostwert:
                                type: string
                              nordwert:
                                type: string
                              zone:
                                type: string
                              hochwert:
                                type: string
                              rechtswert:
                                type: string
                            required:
                              - breitengrad
                              - laengengrad
                              - ostwert
                              - nordwert
                              - zone
                              - hochwert
                              - rechtswert
                            x-apidog-orders:
                              - breitengrad
                              - laengengrad
                              - ostwert
                              - nordwert
                              - zone
                              - hochwert
                              - rechtswert
                            x-apidog-ignore-properties: []
                        required:
                          - boTyp
                          - versionStruktur
                        x-apidog-orders:
                          - boTyp
                          - versionStruktur
                          - marktlokationsId
                          - energierichtung
                          - lokationsadresse
                          - katasterinformation
                          - geokoordinaten
                        x-apidog-ignore-properties: []
                    TRANCHE:
                      type: array
                      items:
                        type: object
                        properties:
                          boTyp:
                            type: string
                          versionStruktur:
                            type: string
                          tranchenId:
                            type: string
                        x-apidog-orders:
                          - boTyp
                          - versionStruktur
                          - tranchenId
                        required:
                          - boTyp
                          - versionStruktur
                        x-apidog-ignore-properties: []
                    MESSLOKATION:
                      type: array
                      items:
                        type: object
                        properties:
                          boTyp:
                            type: string
                          versionStruktur:
                            type: string
                          messlokationsId:
                            type: string
                          messadresse:
                            type: object
                            properties:
                              postleitzahl:
                                type: string
                              ort:
                                type: string
                              strasse:
                                type: string
                              hausnummer:
                                type: string
                              postfach:
                                type: string
                              adresszusatz:
                                type: string
                              coErgaenzung:
                                type: string
                              gewerbekennzeichnung:
                                type: boolean
                              landescode:
                                type: string
                              ortsteil:
                                type: string
                              zusatzInformation:
                                type: object
                                properties:
                                  zusatz1:
                                    type: string
                                  zusatz2:
                                    type: string
                                  zusatz3:
                                    type: string
                                  zusatz4:
                                    type: string
                                  zusatz5:
                                    type: string
                                required:
                                  - zusatz1
                                  - zusatz2
                                  - zusatz3
                                  - zusatz4
                                  - zusatz5
                                x-apidog-orders:
                                  - zusatz1
                                  - zusatz2
                                  - zusatz3
                                  - zusatz4
                                  - zusatz5
                                x-apidog-ignore-properties: []
                            required:
                              - postleitzahl
                              - ort
                              - strasse
                              - hausnummer
                              - postfach
                              - adresszusatz
                              - coErgaenzung
                              - gewerbekennzeichnung
                              - landescode
                              - ortsteil
                              - zusatzInformation
                            x-apidog-orders:
                              - postleitzahl
                              - ort
                              - strasse
                              - hausnummer
                              - postfach
                              - adresszusatz
                              - coErgaenzung
                              - gewerbekennzeichnung
                              - landescode
                              - ortsteil
                              - zusatzInformation
                            x-apidog-ignore-properties: []
                        x-apidog-orders:
                          - boTyp
                          - versionStruktur
                          - messlokationsId
                          - messadresse
                        required:
                          - boTyp
                          - versionStruktur
                        x-apidog-ignore-properties: []
                    ZAEHLER:
                      type: array
                      items:
                        type: object
                        properties:
                          boTyp:
                            type: string
                          versionStruktur:
                            type: string
                          zaehlernummer:
                            type: string
                        x-apidog-orders:
                          - boTyp
                          - versionStruktur
                          - zaehlernummer
                        required:
                          - boTyp
                          - versionStruktur
                        x-apidog-ignore-properties: []
                    ENERGIELIEFERVERTRAG:
                      type: array
                      items:
                        type: object
                        properties:
                          boTyp:
                            type: string
                          versionStruktur:
                            type: string
                          vertragsart:
                            type: string
                          vertragspartner2:
                            type: array
                            items:
                              type: object
                              properties:
                                boTyp:
                                  type: string
                                versionStruktur:
                                  type: string
                                anrede:
                                  type: string
                                name1:
                                  type: string
                                name2:
                                  type: string
                                gewerbekennzeichnung:
                                  type: boolean
                                geschaeftspartnerrolle:
                                  type: array
                                  items:
                                    type: string
                                externeReferenzen:
                                  type: array
                                  items:
                                    type: object
                                    properties:
                                      exRefName:
                                        type: string
                                      exRefWert:
                                        type: string
                                    required:
                                      - exRefName
                                      - exRefWert
                                    x-apidog-orders:
                                      - exRefName
                                      - exRefWert
                                    x-apidog-ignore-properties: []
                              x-apidog-orders:
                                - boTyp
                                - versionStruktur
                                - anrede
                                - name1
                                - name2
                                - gewerbekennzeichnung
                                - geschaeftspartnerrolle
                                - externeReferenzen
                              required:
                                - boTyp
                                - versionStruktur
                              x-apidog-ignore-properties: []
                        required:
                          - boTyp
                          - versionStruktur
                        x-apidog-orders:
                          - boTyp
                          - versionStruktur
                          - vertragsart
                          - vertragspartner2
                        x-apidog-ignore-properties: []
                    NETZNUTZUNGSVERTRAG:
                      type: array
                      items:
                        type: object
                        properties:
                          boTyp:
                            type: string
                          versionStruktur:
                            type: string
                          vertragsart:
                            type: string
                          sparte:
                            type: string
                          vertragsbeginn:
                            type: string
                          vertragsende:
                            type: string
                          vertragskonditionen:
                            type: object
                            properties:
                              haushaltskunde:
                                type: boolean
                            required:
                              - haushaltskunde
                            x-apidog-orders:
                              - haushaltskunde
                            x-apidog-ignore-properties: []
                        x-apidog-orders:
                          - boTyp
                          - versionStruktur
                          - vertragsart
                          - sparte
                          - vertragsbeginn
                          - vertragsende
                          - vertragskonditionen
                        required:
                          - boTyp
                          - versionStruktur
                        x-apidog-ignore-properties: []
                  x-apidog-orders:
                    - MARKTLOKATION
                    - TRANCHE
                    - MESSLOKATION
                    - ZAEHLER
                    - ENERGIELIEFERVERTRAG
                    - NETZNUTZUNGSVERTRAG
                  description: >-
                    Informationscontainer für Stammdaten, die zur
                    Identifizierung genutzt werden
                  x-apidog-ignore-properties: []
                transaktionsdaten:
                  type: object
                  description: |
                    Informationscontainer für Daten zum Vorgang 
                  properties:
                    ausfuehrungsdatum:
                      type: string
                      pattern: >-
                        20(\\d{2}(\\-(0[13578]|1[02])\\-(0[1-9]|[12]\\d|3[01])|\\-02\\-(0[1-9]|1\\d|2[0-8])|\\-(0[469]|11)\\-(0[1-9]|[12]\\d|30))|([02468][048]|[13579][26])\\-02\\-(29))T([01]\\d|2[0-3]):[0-5]\\d:[0-5]\\dZ
                      description: >
                        Zeitpunkt zu dem die Identifikation stattfinden soll in
                        angegeben in Zeitzone UTC. (umgerechnet muss dieser
                        Zeitpunkt ein Tagesbeginn 00:00 Uhr gesetzlicher
                        deutscher Zeit sein) | Format YYYY-MM-DD'T'HH:mm:ss'Z' |
                        Mapping auf identificationDateTime
                      examples:
                        - '2023-08-02T22:00:00Z'
                  required:
                    - ausfuehrungsdatum
                  x-apidog-orders:
                    - ausfuehrungsdatum
                  x-apidog-ignore-properties: []
                zusatzdaten:
                  type: object
                  properties:
                    lokationsTyp:
                      type: string
                      title: Lokationstyp
                      description: >-
                        Gibt an, ob eine Markt- oder Messlokation
                        zurückgeliefert werden soll
                      enum:
                        - MALO
                        - MELO
                      x-apidog-enum:
                        - value: MALO
                          name: Marktlokation
                          description: Marktlokation
                        - value: MELO
                          name: Messlokation
                          description: Messlokation
                  x-apidog-orders:
                    - lokationsTyp
                  x-apidog-refs: {}
                  required:
                    - lokationsTyp
                  description: >-
                    Informationscontainer für Daten zum gewünschten
                    Rückgabeformatt 
                  x-apidog-ignore-properties: []
              required:
                - stammdaten
                - transaktionsdaten
                - zusatzdaten
              x-apidog-orders:
                - stammdaten
                - transaktionsdaten
                - zusatzdaten
              x-apidog-ignore-properties: []
            example:
              stammdaten:
                MARKTLOKATION:
                  - boTyp: MARKTLOKATION
                    versionStruktur: '1'
                    marktlokationsId: '90131677420'
                    energierichtung: EINSP
                    lokationsadresse:
                      postleitzahl: aliquip tempor amet
                      ort: commodo in Excepteur eu dolor
                      strasse: laborum minim proident
                      hausnummer: '50'
                      postfach: quis aliqua
                      adresszusatz: veniam in ea
                      coErgaenzung: id est adipisicing tempor
                      landescode: UK
                      ortsteil: dolore ad esse
                      zusatzInformation:
                        zusatz1: Lorem id Duis anim
                        zusatz2: aliqua laborum minim cillum deserunt
                        zusatz3: proident
                        zusatz4: consectetur sit
                        zusatz5: consequat reprehenderit qui pariatur nulla
                  - boTyp: MARKTLOKATION
                    versionStruktur: '1'
                    marktlokationsId: '03308573585'
                    energierichtung: AUSSP
                    lokationsadresse:
                      postleitzahl: Ut ex enim cupidatat aliquip
                      ort: Duis ea ex sed
                      strasse: elit consequat aliquip
                      hausnummer: '96'
                      postfach: minim Duis fugiat ut
                      adresszusatz: consectetur pariatur officia
                      coErgaenzung: reprehenderit mollit irure
                      landescode: GL
                      ortsteil: eu id
                      zusatzInformation:
                        zusatz1: exercitation
                        zusatz2: elit ad dolor veniam
                        zusatz3: Ut ullamco Duis laboris
                        zusatz4: Ut est non ex
                        zusatz5: irure in deserunt culpa
                TRANCHE:
                  - boTyp: TRANCHE
                    versionStruktur: '1'
                    tranchenId: '25753438709'
                MESSLOKATION:
                  - boTyp: MESSLOKATION
                    versionStruktur: '1'
                    messlokationsId: DE89771071027XDWTLEH0Q9J3J02PYZXW
                    messadresse:
                      postleitzahl: <string>
                      ort: <string>
                      strasse: <string>
                      hausnummer: <string>
                      postfach: <string>
                      adresszusatz: <string>
                      coErgaenzung: <string>
                      gewerbekennzeichnung: true
                      landescode: DE
                      ortsteil: <string>
                      zusatzInformation:
                        zusatz1: <string>
                        zusatz2: <string>
                        zusatz3: <string>
                        zusatz4: <string>
                        zusatz5: <string>
      responses:
        '200':
          description: >-
            Erfolgreiches Lesen der Marktlokation | Successful reading of the
            market location
          content:
            application/json:
              schema:
                type: array
                title: IdentifizierteLokationen
                description: >
                  Ergebnis der Lokationsidentifikation: flaches Array mit 0..n
                  ermittelten Markt- oder Messlokationen des über
                  zusatzdaten.lokationsTyp angeforderten Typs. Trefferanzahl und
                  Paginierung liegen in den Antwort-Headern (Treffer-Offset,
                  Treffer-Anzahl, Treffer-Gesamtanzahl,
                  Treffer-Weitere-Vorhanden). Ein leeres Array ist ein gültiges
                  fachliches Ergebnis.
                minItems: 0
                maxItems: 50
                items:
                  oneOf:
                    - type: object
                      properties:
                        boTyp: &ref_4
                          $ref: '#/components/schemas/BOTyp'
                          default: MARKTLOKATION
                        versionStruktur:
                          type: string
                          default: '1'
                          description: versionStruktur
                          x-apidog-mock: '1'
                          title: Structure version
                        marktlokationsId:
                          type: string
                          description: >-
                            Angabe der ID der Marktlokation, für die die
                            Stammdaten gelten.

                            LOC Z16

                            PI 55016 55001 55002 55077 55078 55600 55602 55604
                            55601 55603 55605 55013 55607 55010 55004 55007
                            55036 55037 55038 55611 55218 55220 55613 55614
                            55126 55156 55674 55675 55672 55673 55688 55689
                            55616 55622 55628 55634 55691 55692 55175 55180
                            55173 55177 55690 55109 55137 55110 55136 55684
                            55685 55640 55645 55650 55655 55660 55665 55557
                            55559 55670 55671 55035 55095 55060 55039 55042
                            55043 55168 55169 55052 55238 55239 55240 55241
                            55242 55243 55074 55075 55076 55065 55066 55195
                            55196 55223 55224 55201 55202

                            Ruhende Malo Zuordnung geringfügiger Verbräuche gem
                            § 10c EEG Anwendung findet Anwendung, nimmt nicht
                            selbst an der Bilanzierung teil. 

                            LOC Z22

                            PI 55001 55002 55010 55004 55007 55175 55180 55173
                            55177 55690 55035 55060 55043 55168 

                            RFF Z18

                            PI 55196 55043 55168 55169 

                            LOC 172

                            44037 44038

                            ORDERS 

                            RFF Z18 

                            PI 17002 17003 17135

                            RFF Z59 Marktlokation Kundenanlage

                            PI 17134 17135 

                            REQOTE LOC 172

                            PI 35001 35002 35003 35004 

                            IFTSTA LOC 172

                            PI 21032 21033 21039 21040 21045

                            QUOTES LOC 172

                            PI 15002 15003 15004

                            RFF Z18

                            PI 15002

                            INVOIC LOC 172 

                            PI 31001 31002 31009 31004 31005 31006 31011
                          x-apidog-mock: '{{$string.numeric(length=10)}}'
                          title: >-
                            ID of the market location to which the master data
                            applies
                        sparte:
                          description: Strom oder Gas
                          title: Utility division
                          $ref: '#/components/schemas/Sparte'
                        energierichtung: &ref_1
                          $ref: '#/components/schemas/Energierichtung'
                          description: >-
                            Angabe, ob eine Malo Energie liefert, also erzeugt
                            Z06 oder ob eine Malo Energie entnimmt, also
                            verbraucht Z09.

                            CCI Z30

                            PI 55043 55168 55169 55195 55196
                        netzbetreiberCodeNr:
                          type: string
                          description: >-
                            Angabe des NBs MP-ID, der das Konzessionsgebiet zur
                            Malo verantwortet und dessen Preisblätter Anwendung
                            finden. 
                          x-apidog-mock: >-
                            {{$helpers.rangeToNumber(min=9900000000000,max=9999999999999)}}
                          title: >-
                            MP-ID of the DSO responsible for the concession area
                            of the market location
                        lokationsadresse: &ref_5
                          $ref: '#/components/schemas/Adresse'
                          description: >-
                            Marktlokationsanschrift

                            DP Lieferanschrift

                            Z59 Erwartete Marktlokationsanschrift

                            Z60 Im System vorhandene Marktlokationsanschrift

                            Z63 Informative Marktlokationsanschrift

                            NAD DP

                            PI 55600 55601 55013 55616 55622 55035 55095 55074
                            55075 55076

                            NAD Z23 Marktlokationsadresse ORDERS

                            PI 17101

                            NAD DP Adresse der Leistungserbringung INVOIC

                            PI 31001 31002 31003 31009 31004 31005 31006 31011
                        referenzMarktlokationsId:
                          type: string
                          description: Referenz auf Marktlokation
                          x-apidog-mock: '{{$string.numeric(length=10)}}'
                          title: Reference to market location
                        gueltigkeitszeitraum:
                          $ref: '#/components/schemas/Zeitraum'
                          description: Referenz auf Zeitraum-ID
                        marktrollen:
                          type: array
                          items:
                            $ref: '#/components/schemas/Marktteilnehmer'
                          description: >-
                            Zugeordnete Marktpartner der Malo mit
                            Zuordnungszeiträumen
                          title: >-
                            Assigned market partners of the market location
                            including assignment periods
                        zaehlwerke:
                          type: array
                          items:
                            $ref: '#/components/schemas/Zaehlwerk'
                          description: Die Zählwerke des Zählers.
                          title: Registers of the meter
                        verbrauchsmenge:
                          type: array
                          items:
                            $ref: '#/components/schemas/Verbrauch'
                          description: für EDIFACT mapping
                          title: For EDIFACT mapping
                        zugehoerigeMesslokationen:
                          type: array
                          items:
                            $ref: '#/components/schemas/Messlokationszuordnung'
                          description: >-
                            Aufzählung der Messlokationen, die zu dieser
                            Marktlokation gehören. Es können 3 verschiedene
                            Konstrukte auftreten:


                            Beziehung 1 : 0 : Hier handelt es sich um
                            Pauschalanlagen ohne Messung. D.h. die
                            Verbrauchsdaten sind direkt über die Marktlokation
                            abgreifbar. Beziehung 1 : 1 : Das ist die
                            Standard-Beziehung für die meisten Fälle. In diesem
                            Fall gibt es zu einer Marktlokation genau eine
                            Messlokation. Beziehung 1 : N : Hier liegt
                            beispielsweise eine Untermessung vor. Der Verbrauch
                            einer Marklokation berechnet sich hier aus mehreren
                            Messungen.


                            Es gibt praktisch auch noch die Beziehung N : 1,
                            beispielsweise bei einer Zweirichtungsmessung bei
                            der durch eine Messeinrichtung die Messung sowohl
                            für die Einspreiseseite als auch für die
                            Aussspeiseseite erfolgt. Da Abrechnung und
                            Bilanzierung jedoch für beide Marktlokationen
                            getrennt erfolgt, werden nie beide Marktlokationen
                            gemeinsam betrachtet. Daher lässt sich dieses
                            Konstrukt auf zwei 1:1-Beziehung zurückführen, wobei
                            die Messlokation in beiden Fällen die gleiche ist.


                            In den Zuordnungen sind ist die arithmetische
                            Operation mit der der Verbrauch einer Messlokation
                            zum Verbrauch einer Marktlokation beitrögt mit
                            aufgeführt. Der Standard ist hier die Addition.
                          title: >-
                            Enumeration of metering locations belonging to this
                            market location
                        marktlokationsTyp:
                          type: array
                          items:
                            $ref: '#/components/schemas/MarktlokationsTypisierung'
                          description: >-
                            Angabe der Typisierung der Marktlokation mit
                            möglicher Angabe zeitlicher Gültigkeit
                          title: >-
                            Classification of the market location with optional
                            validity period
                        zugehoerigeMarktlokationen:
                          type: array
                          items:
                            $ref: '#/components/schemas/MarktlokationsReferenz'
                          description: Referenzen zugehöriger Marktlokationen
                      x-apidog-refs: {}
                      x-apidog-orders:
                        - boTyp
                        - versionStruktur
                        - marktlokationsId
                        - sparte
                        - energierichtung
                        - netzbetreiberCodeNr
                        - lokationsadresse
                        - referenzMarktlokationsId
                        - gueltigkeitszeitraum
                        - marktrollen
                        - zaehlwerke
                        - verbrauchsmenge
                        - zugehoerigeMesslokationen
                        - marktlokationsTyp
                        - zugehoerigeMarktlokationen
                      required:
                        - boTyp
                        - versionStruktur
                      x-apidog-ignore-properties: []
                  description: 'Ermittelte Messlokation oder Marktlokation. '
                  discriminator:
                    propertyName: boTyp
                    mapping:
                      MARKTLOKATION: '#/definitions/5241973'
                      MESSLOKATION: '#/definitions/5241975'
              examples:
                '1':
                  summary: EIne Marktlokation
                  value:
                    - boTyp: MARKTLOKATION
                      versionStruktur: '1'
                      marktlokationsId: '50754496000'
                      marktlokationsTyp:
                        - typ: STANDARD_MARKTLOKATION
                          gueltigAb: '2023-08-01T22:00:00Z'
                          gueltigBis: '2027-08-01T22:00:00Z'
                      sparte: STROM
                      gueltigkeitszeitraum:
                        zeitraumId: null
                        startdatum: null
                        enddatum: null
                      rollencodenummer: '9906464000001'
                      energierichtung: AUSSP
                      netzbetreiberCodeNr: '9900683000008'
                      lokationsadresse:
                        postleitzahl: '65189'
                        ort: Wiesbaden
                        strasse: Korallenweg
                        hausnummer: '10'
                        postfach: null
                        adresszusatz: Wohnung 1
                        coErgaenzung: null
                        landescode: DE
                        ortsteil: Riff
                        zusatzInformation:
                          zusatz1: null
                          zusatz2: null
                          zusatz3: null
                          zusatz4: null
                          zusatz5: null
                      marktrollen:
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-07-01T04:00:00Z'
                          marktrolle: MSB
                          gewerbekennzeichnung: true
                          rollencodenummer: '9906464000001'
                          rollencodetyp: BDEW
                          weiterverpflichtet: false
                          messstellenbetreiberEigenschaft: GRUNDZUSTAENDIGER_MESSSTELLENBETREIBER
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-12-31T23:00:00Z'
                          marktrolle: NB
                          gewerbekennzeichnung: true
                          rollencodenummer: '9900683000008'
                          rollencodetyp: BDEW
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-12-31T23:00:00Z'
                          marktrolle: LF
                          gewerbekennzeichnung: true
                          rollencodenummer: '9904000000005'
                          rollencodetyp: BDEW
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-12-31T23:00:00Z'
                          marktrolle: UENB
                          gewerbekennzeichnung: true
                          rollencodenummer: '4033872000058'
                          rollencodetyp: BDEW
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-12-31T23:00:00Z'
                          marktrolle: BIKO
                          gewerbekennzeichnung: true
                          rollencodenummer: '4033872000027'
                          rollencodetyp: BDEW
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-12-31T23:00:00Z'
                          marktrolle: BKV
                          gewerbekennzeichnung: true
                          rollencodenummer: '4033872000034'
                          rollencodetyp: BDEW
                      zaehlwerke:
                        - zaehlwerkId: '1'
                          bezeichnung: HT
                          richtung: AUSSP
                          obisKennzahl: 1-1:1.9.0
                          wandlerfaktor: 1
                          einheit: KWH
                          schwachlastfaehig: NICHT_SCHWACHLASTFAEHIG
                          verwendungszwecke:
                            - marktrolle: NB
                              zweck:
                                - NETZNUTZUNGSABRECHNUNG
                          verbrauchsart:
                            - KL
                          unterbrechbarkeit: NUV
                          waermenutzung: null
                          konzessionsabgabe:
                            satz: TA
                            kosten: 0
                            kategorie: '1'
                          steuerbefreit: false
                          vorkommastelle: 7
                          nachkommastelle: 3
                          abrechnungsrelevant: true
                          anzahlAblesungen: 1
                          zaehlzeiten:
                            zaehlzeitDefinition: null
                            register: null
                            schwachlastfaehig: null
                          leistungskurvendefinition: null
                          konfiguration: null
                          messprodukt: '9991000000044'
                          wertegranularitaet: JAEHRLICH
                          notwendigkeitZweiteMessung: NICHT_VORHANDEN
                          werteuebermittlungVerwendungszweck: NICHT_VORHANDEN
                          artEMobilitaet: null
                      verbrauchsmenge:
                        - startdatum: '2024-08-01T22:00:00Z'
                          enddatum: '2025-08-01T22:00:00Z'
                          wertermittlungsverfahren: PROGNOSE
                          messwertstatus: PROGNOSEWERT
                          statuszusatzinformationen:
                            - art: PLAUSIBILISIERUNGSHINWEIS
                              status: KUNDENSELBSTABLESUNG
                          obiskennzahl: 1-1:1.9.0
                          wert: 2500
                          einheit: KWH
                      zugehoerigeMesslokationen:
                        - messlokationsId: DE0009697056900614312080040415111
                          arithmetik: ADDITION
                          gueltigSeit: '2023-08-01T22:00:00Z'
                          gueltigBis: '2027-08-01T22:00:00Z'
                '2':
                  summary: Mehrere Marktlokationen
                  value:
                    - boTyp: MARKTLOKATION
                      versionStruktur: '1'
                      marktlokationsId: '50754496000'
                      marktlokationsTyp:
                        - typ: STANDARD_MARKTLOKATION
                          gueltigAb: '2023-08-01T22:00:00Z'
                          gueltigBis: '2027-08-01T22:00:00Z'
                      sparte: STROM
                      gueltigkeitszeitraum:
                        zeitraumId: null
                        startdatum: null
                        enddatum: null
                      rollencodenummer: '9906464000001'
                      energierichtung: AUSSP
                      netzbetreiberCodeNr: '9900683000008'
                      lokationsadresse:
                        postleitzahl: '65189'
                        ort: Wiesbaden
                        strasse: Korallenweg
                        hausnummer: '10'
                        postfach: null
                        adresszusatz: Wohnung 1
                        coErgaenzung: null
                        landescode: DE
                        ortsteil: Riff
                        zusatzInformation:
                          zusatz1: null
                          zusatz2: null
                          zusatz3: null
                          zusatz4: null
                          zusatz5: null
                      marktrollen:
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-07-01T04:00:00Z'
                          marktrolle: MSB
                          gewerbekennzeichnung: true
                          rollencodenummer: '9906464000001'
                          rollencodetyp: BDEW
                          weiterverpflichtet: false
                          messstellenbetreiberEigenschaft: GRUNDZUSTAENDIGER_MESSSTELLENBETREIBER
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-12-31T23:00:00Z'
                          marktrolle: NB
                          gewerbekennzeichnung: true
                          rollencodenummer: '9900683000008'
                          rollencodetyp: BDEW
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-12-31T23:00:00Z'
                          marktrolle: LF
                          gewerbekennzeichnung: true
                          rollencodenummer: '9904000000005'
                          rollencodetyp: BDEW
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-12-31T23:00:00Z'
                          marktrolle: UENB
                          gewerbekennzeichnung: true
                          rollencodenummer: '4033872000058'
                          rollencodetyp: BDEW
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-12-31T23:00:00Z'
                          marktrolle: BIKO
                          gewerbekennzeichnung: true
                          rollencodenummer: '4033872000027'
                          rollencodetyp: BDEW
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-12-31T23:00:00Z'
                          marktrolle: BKV
                          gewerbekennzeichnung: true
                          rollencodenummer: '4033872000034'
                          rollencodetyp: BDEW
                      zaehlwerke:
                        - zaehlwerkId: '1'
                          bezeichnung: HT
                          richtung: AUSSP
                          obisKennzahl: 1-1:1.9.0
                          wandlerfaktor: 1
                          einheit: KWH
                          schwachlastfaehig: NICHT_SCHWACHLASTFAEHIG
                          verwendungszwecke:
                            - marktrolle: NB
                              zweck:
                                - NETZNUTZUNGSABRECHNUNG
                          verbrauchsart:
                            - KL
                          unterbrechbarkeit: NUV
                          waermenutzung: null
                          konzessionsabgabe:
                            satz: TA
                            kosten: 0
                            kategorie: '1'
                          steuerbefreit: false
                          vorkommastelle: 7
                          nachkommastelle: 3
                          abrechnungsrelevant: true
                          anzahlAblesungen: 1
                          zaehlzeiten:
                            zaehlzeitDefinition: null
                            register: null
                            schwachlastfaehig: null
                          leistungskurvendefinition: null
                          konfiguration: null
                          messprodukt: '9991000000044'
                          wertegranularitaet: JAEHRLICH
                          notwendigkeitZweiteMessung: NICHT_VORHANDEN
                          werteuebermittlungVerwendungszweck: NICHT_VORHANDEN
                          artEMobilitaet: null
                      verbrauchsmenge:
                        - startdatum: '2024-08-01T22:00:00Z'
                          enddatum: '2025-08-01T22:00:00Z'
                          wertermittlungsverfahren: PROGNOSE
                          messwertstatus: PROGNOSEWERT
                          statuszusatzinformationen:
                            - art: PLAUSIBILISIERUNGSHINWEIS
                              status: KUNDENSELBSTABLESUNG
                          obiskennzahl: 1-1:1.9.0
                          wert: 2500
                          einheit: KWH
                      zugehoerigeMesslokationen:
                        - messlokationsId: DE0009697056900614312080040415111
                          arithmetik: ADDITION
                          gueltigSeit: '2023-08-01T22:00:00Z'
                          gueltigBis: '2027-08-01T22:00:00Z'
                    - boTyp: MARKTLOKATION
                      versionStruktur: '1'
                      marktlokationsId: '50754496001'
                      marktlokationsTyp:
                        - typ: STANDARD_MARKTLOKATION
                          gueltigAb: '2023-08-01T22:00:00Z'
                          gueltigBis: '2027-08-01T22:00:00Z'
                      sparte: STROM
                      gueltigkeitszeitraum:
                        zeitraumId: null
                        startdatum: null
                        enddatum: null
                      rollencodenummer: '9906464000001'
                      energierichtung: AUSSP
                      netzbetreiberCodeNr: '9900683000008'
                      lokationsadresse:
                        postleitzahl: '65189'
                        ort: Wiesbaden
                        strasse: Korallenweg
                        hausnummer: '10'
                        postfach: null
                        adresszusatz: Wohnung 1
                        coErgaenzung: null
                        landescode: DE
                        ortsteil: Riff
                        zusatzInformation:
                          zusatz1: null
                          zusatz2: null
                          zusatz3: null
                          zusatz4: null
                          zusatz5: null
                      marktrollen:
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-07-01T04:00:00Z'
                          marktrolle: MSB
                          gewerbekennzeichnung: true
                          rollencodenummer: '9906464000001'
                          rollencodetyp: BDEW
                          weiterverpflichtet: false
                          messstellenbetreiberEigenschaft: GRUNDZUSTAENDIGER_MESSSTELLENBETREIBER
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-12-31T23:00:00Z'
                          marktrolle: NB
                          gewerbekennzeichnung: true
                          rollencodenummer: '9900683000008'
                          rollencodetyp: BDEW
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-12-31T23:00:00Z'
                          marktrolle: LF
                          gewerbekennzeichnung: true
                          rollencodenummer: '9904000000005'
                          rollencodetyp: BDEW
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-12-31T23:00:00Z'
                          marktrolle: UENB
                          gewerbekennzeichnung: true
                          rollencodenummer: '4033872000058'
                          rollencodetyp: BDEW
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-12-31T23:00:00Z'
                          marktrolle: BIKO
                          gewerbekennzeichnung: true
                          rollencodenummer: '4033872000027'
                          rollencodetyp: BDEW
                        - boTyp: MARKTTEILNEHMER
                          versionStruktur: '1'
                          gueltigkeitszeitraum:
                            zeitraumId: 1
                            startdatum: '2022-12-31T23:00:00Z'
                            enddatum: '2027-12-31T23:00:00Z'
                          marktrolle: BKV
                          gewerbekennzeichnung: true
                          rollencodenummer: '4033872000034'
                          rollencodetyp: BDEW
                      zaehlwerke:
                        - zaehlwerkId: '1'
                          bezeichnung: HT
                          richtung: AUSSP
                          obisKennzahl: 1-1:1.9.0
                          wandlerfaktor: 1
                          einheit: KWH
                          schwachlastfaehig: NICHT_SCHWACHLASTFAEHIG
                          verwendungszwecke:
                            - marktrolle: NB
                              zweck:
                                - NETZNUTZUNGSABRECHNUNG
                          verbrauchsart:
                            - KL
                          unterbrechbarkeit: NUV
                          waermenutzung: null
                          konzessionsabgabe:
                            satz: TA
                            kosten: 0
                            kategorie: '1'
                          steuerbefreit: false
                          vorkommastelle: 7
                          nachkommastelle: 3
                          abrechnungsrelevant: true
                          anzahlAblesungen: 1
                          zaehlzeiten:
                            zaehlzeitDefinition: null
                            register: null
                            schwachlastfaehig: null
                          leistungskurvendefinition: null
                          konfiguration: null
                          messprodukt: '9991000000044'
                          wertegranularitaet: JAEHRLICH
                          notwendigkeitZweiteMessung: NICHT_VORHANDEN
                          werteuebermittlungVerwendungszweck: NICHT_VORHANDEN
                          artEMobilitaet: null
                      verbrauchsmenge:
                        - startdatum: '2024-08-01T22:00:00Z'
                          enddatum: '2025-08-01T22:00:00Z'
                          wertermittlungsverfahren: PROGNOSE
                          messwertstatus: PROGNOSEWERT
                          statuszusatzinformationen:
                            - art: PLAUSIBILISIERUNGSHINWEIS
                              status: KUNDENSELBSTABLESUNG
                          obiskennzahl: 1-1:1.9.0
                          wert: 2500
                          einheit: KWH
                      zugehoerigeMesslokationen:
                        - messlokationsId: DE0009697056900614312080040415111
                          arithmetik: ADDITION
                          gueltigSeit: '2023-08-01T22:00:00Z'
                          gueltigBis: '2027-08-01T22:00:00Z'
                '3':
                  summary: keine Marktlokation
                  value: []
          headers: {}
          x-apidog-name: OK
        '400':
          description: Fehlerhafte Anfrage | Bad Request
          content:
            application/json:
              schema:
                type: object
                properties: {}
                x-apidog-orders: []
                x-apidog-ignore-properties: []
          headers: {}
          x-apidog-name: Bad Request
      security:
        - bearer: []
      x-apidog-folder: Schnittstellen/BO4E Lesen (Backend)
      x-apidog-status: released
      x-run-in-apidog: https://app.apidog.com/web/project/816353/apis/api-40403306-run
components:
  schemas:
    MarktlokationsReferenz:
      title: MarktlokationsReferenz
      type: object
      properties:
        marktlokationsId:
          type: string
          description: Identifikationsnummer einer Marktlokation
        typ: &ref_0
          $ref: '#/components/schemas/MarktlokationsTyp'
      x-apidog-orders:
        - marktlokationsId
        - typ
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    MarktlokationsTyp:
      $id: >-
        https://raw.githubusercontent.com/conuti-gmbh/bo4e-schema/master/schemas/v1/enum/MarktlokationsTyp.schema.json
      title: MarktlokationsTyp
      type: string
      enum:
        - STANDARD_MARKTLOKATION
        - RUHENDE_MARKTLOKATION
        - KUNDENANLAGE
      description: MarktlokationsTyp
      x-apidog-folder: ''
    MarktlokationsTypisierung:
      title: MarktlokationsTypisierung
      type: object
      properties:
        typ: *ref_0
        gueltigAb:
          type: string
          format: date-time
          description: Startdatum der Typisierung der Marktlokation
        gueltigBis:
          type: string
          format: date-time
          description: Enddatum der Typisierung der Marktlokation
      x-apidog-orders:
        - typ
        - gueltigAb
        - gueltigBis
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    Messlokationszuordnung:
      title: Messlokationszuordnung
      type: object
      properties:
        messlokationsId:
          type: string
          description: MesslokationsId
        arithmetik:
          $ref: '#/components/schemas/ArithmetischeOperation'
          description: nicht in Benutzung
        gueltigSeit:
          type: string
          format: date-time
          description: Zuordnung gültig ab
        gueltigBis:
          type: string
          format: date-time
          description: Zuordnung gültig bis
      x-apidog-orders:
        - messlokationsId
        - arithmetik
        - gueltigSeit
        - gueltigBis
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    ArithmetischeOperation:
      type: string
      title: ArithmetischeOperation
      description: Mit dieser Aufzählung können arithmetische Operationen festgelegt werden
      enum:
        - ADDITION
        - SUBTRAKTION
        - DIVISION
        - DIVIDEND
        - MULTIPLIKATION
        - POSITIVWERT
      x-apidog-enum:
        - value: ADDITION
          name: Addition
          description: Z69
        - value: SUBTRAKTION
          name: Subtraktion
          description: Z70
        - value: DIVISION
          name: Divisor
          description: Z80
        - value: DIVIDEND
          name: Dividend
          description: Z81
        - value: MULTIPLIKATION
          name: Faktor
          description: Z82
        - value: POSITIVWERT
          name: Positivwert
          description: Z83
      x-apidog-folder: ''
    Verbrauch:
      title: Verbrauch
      type: object
      properties:
        startdatum:
          type: string
          format: date-time
          description: >-
            Beginn Messperiode

            DTM 163

            PI 13019 13016 13015 13028 13002 13009 13018 13025 13008 13010 13012
            13003 13023 13005 13026 13020 13022 13021 13007 13014 13027 
        enddatum:
          type: string
          format: date-time
          description: >-
            Ende Messperiode

            DTM 164

            PI 13019 13016 13015 13028 13002 13009 13018 13025 13008 13010 13012
            13003 13023 13005 13026 13020 13022 13021 13007 13014 13027 
        wertermittlungsverfahren:
          $ref: '#/components/schemas/Wertermittlungsverfahren'
          description: Messwert oder Prognosewert - bezieht sich auf die Statusangabe
        messwertstatus:
          $ref: '#/components/schemas/Messwertstatus'
          description: >-
            Statusangaben

            PI 13017 13019 13016 13015 13002 13009 13018 13025 13008 13003 13022
            13021 13007 13027 13010 13011 13012 13003 13023 13005 13026 13020
            13013 13014 13028 
        obiskennzahl:
          type: string
          description: >-
            Produktidentifikation unter Verwendung des OBIS-Kennzeichens

            PIA 5

            SRW OBIS-Kennzahl

            PI 13017 13019 13016 13015 13028 13002 13009 13018 13025 13008 13010
            13011 13012 13003 13005 13007 13027

            Z02 BDEW OBIS-ähnliche Kennzahl

            PI 13016 13011 13013 13014

            Z08 Medium

            PI 13023 13026 13020 13022 13021 
        wert:
          type: number
          format: float
          description: |-
            Energiemenge, Mengenangabe MSCONS
            QTY 136 Erreichte Menge in dem Zeitintervall
            PI 21045
        einheit: &ref_2
          $ref: '#/components/schemas/Mengeneinheit'
          description: |-
            Maßeinheit
            PI 13021 13023 13026 13020 13022
        type:
          $ref: '#/components/schemas/Verbrauchsmengetyp'
          description: nicht in Benutzung
        tarifstufe:
          $ref: '#/components/schemas/Tarifstufe'
          description: nicht in Benutzung
        nutzungszeitpunkt:
          type: string
          format: date-time
          description: |-
            Nutzungszeitpunkt - eindeutige Zählerstandszuordnung
            DTM 7
            PI 13017 13002 13027 
        ausfuehrungszeitpunkt:
          type: string
          format: date-time
          description: |-
            Ausführungs- / Änderungszeitpunkt - Konstruktionsänderungsdatum
            DTM 60
            PI 13017 13002
        position:
          type: integer
          description: >-
            Positionsdaten -  zeigt den Beginn eines Positionsteils, Hochzählung

            LIN 1

            PI 13017 13019 13016 13015 13028 13002 13009 13018 13025 13008 13010
            13011 13012 13003 13023 13005 13026 13020 13022 13021 13007 13013
            13014 13027
        ablesedatum:
          type: string
          format: date-time
          description: |-
            Ablesedatum
            DTM 9
            PI 13017 13002 
        leistungsperiode:
          type: string
          description: |-
            Leistungsperiode
            DTM 306
            PI 13016 13015 13013
        statuszusatzinformationen:
          type: array
          items:
            $ref: '#/components/schemas/StatusZusatzInformation'
          description: Plausibilisierungshinweis
      x-apidog-orders:
        - startdatum
        - enddatum
        - wertermittlungsverfahren
        - messwertstatus
        - obiskennzahl
        - wert
        - einheit
        - type
        - tarifstufe
        - nutzungszeitpunkt
        - ausfuehrungszeitpunkt
        - position
        - ablesedatum
        - leistungsperiode
        - statuszusatzinformationen
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    StatusZusatzInformation:
      title: StatusZusatzInformation
      type: object
      properties:
        art:
          $ref: '#/components/schemas/StatusArt'
          description: |-
            Z33 Plausibilisierungshinweis
            STS Z33
        status:
          $ref: '#/components/schemas/Status'
          description: |-
            Statusanlaß
            STS Z34
            PI 13017 13019 13016 13002 13009 13018 13025 13008 13002 13007
      x-apidog-orders:
        - art
        - status
      description: .
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    Status:
      type: string
      title: Status
      description: Status
      enum:
        - KUNDENSELBSTABLESUNG
        - LEERSTAND
        - REALER_ZAEHLERUEBERLAUF_GEPRUEFT
        - PLAUSIBEL_WG_KONTROLLABLESUNG
        - PLAUSIBEL_WG_KUNDENHINWEIS
        - AUSTAUSCH_DES_ERSATZWERTES
        - RECHENWERT
        - BASIS_MME
        - VERGLEICHSMESSUNG_GEEICHT
        - VERGLEICHSMESSUNG_NICHT_GEEICHT
        - MESSWERTNACHBILDUNG_AUS_GEEICHTEN_WERTEN
        - MESSWERTNACHBILDUNG_AUS_NICHT_GEEICHTEN_WERTEN
        - INTERPOLATION
        - HALTEWERT
        - BILANZIERUNG_NETZABSCHNITT
        - HISTORISCHE_MESSWERTE
        - STATISTISCHE_METHODE
        - AUFTEILUNG
        - VERWENDUNG_VON_WERTEN_DES_STOERMENGENZAEHLWERKS
        - UMGANGS_UND_KORREKTURMENGEN
        - ANGABEN_MESSLOKATION
        - KEIN_ZUGANG
        - KOMMUNIKATIONSSTOERUNG
        - NETZAUSFALL
        - SPANNUNGSAUSFALL
        - STATUS_GERAETEWECHSEL
        - KALIBRIERUNG
        - GERAET_ARBEITET_AUSSERHALB_DER_BETRIEBSBEDINGUNGEN
        - MESSEINRICHTUNG_GESTOERT_DEFEKT
        - UNSICHERHEIT_MESSUNG
        - BERUECKSICHTIGUNG_STOERMENGENZAEHLWERK
        - MENGENUMWERTUNG_VOLLSTAENDIG
        - UHRZEIT_GESTELLT_SYNCHRONISATION
        - MESSWERT_UNPLAUSIBEL
        - FALSCHER_WANDLERFAKTOR
        - FEHLERHAFTE_ABLESUNG
        - AENDERUNG_DER_BERECHNUNG
        - UMBAU_DER_MESSLOKATION
        - DATENBEARBEITUNGSFEHLER
        - BRENNWERTKORREKTUR
        - Z_ZAHL_KORREKTUR
        - STOERUNG_DEFEKT_MESSEINRICHTUNG
        - AENDERUNG_TARIFSCHALTZEITEN
        - TARIFSCHALTGERAET_DEFEKT
        - IMPULSWERTIGKEIT_NICHT_AUSREICHEND
        - ENERGIEMENGE_IN_UNGEMESSENEM_ZEITINTERVALL
        - ENERGIEMENGE_AUS_DEM_UNGEPAIRTEN_ZEITINTERVALL
        - WARTUNGSARBEITEN_AN_GEEICHTEM_MESSGERAET
        - GESTOERTE_WERTE
        - WARTUNGSARBEITEN_AN_EICHRECHTSKONFORMEN_MESSGERAETEN
        - KONSISTENZ_UND_SYNCHRONPRUEFUNG
        - GRUND_ANGABEN_MESSLOKATION
        - >-
          ANFORDERUNG_IN_DIE_VERGANGENHEIT_ZUM_ANGEFORDERTEN_ZEITPUNKT_LIEGT_KEIN_WERT_VOR
        - UMSTELLUNG_GASQUALITAET
        - >-
          ZAEHLERSTAND_ZUM_BEGINN_DER_ANGEGEBENEN_ENERGIEMENGE_VORHANDEN_UND_KOMMUNIZIERT
        - >-
          ZAEHLERSTAND_ZUM_ENDE_DER_ANGEGEBENEN_ENERGIEMENGE_VORHANDEN_UND_KOMMUNIZIERT
        - >-
          ZAEHLERSTAND_ZUM_BEGINN_DER_ANGEGEBENEN_ENERGIEMENGE_NICHT_VORHANDEN_DA_MENGENABGRENZUNG
        - >-
          ZAEHLERSTAND_ZUM_ENDE_DER_ANGEGEBENEN_ENERGIEMENGE_NICHT_VORHANDEN_DA_MENGENABGRENZUNG
        - GESCHEITERT
        - AUSGEBAUT
      x-apidog-enum:
        - value: KUNDENSELBSTABLESUNG
          name: Kundenselbstablesung
          description: Z83
        - value: LEERSTAND
          name: Leerstand
          description: Z84
        - value: REALER_ZAEHLERUEBERLAUF_GEPRUEFT
          name: Realer Zählerüberlauf geprüf
          description: Z85
        - value: PLAUSIBEL_WG_KONTROLLABLESUNG
          name: Plausibel wg. Kontrollablesung
          description: Z86
        - value: PLAUSIBEL_WG_KUNDENHINWEIS
          name: Plausibel wg. Kundenhinweis
          description: Z87
        - value: AUSTAUSCH_DES_ERSATZWERTES
          name: Austausch des Ersatzwertes
          description: ZC3
        - value: RECHENWERT
          name: Rechenwert
          description: ZR5
        - value: BASIS_MME
          name: Wert auf Basis der modernen Messeinrichtung
          description: ZS2
        - value: VERGLEICHSMESSUNG_GEEICHT
          name: Vergleichsmessung (geeicht)
          description: Z88
        - value: VERGLEICHSMESSUNG_NICHT_GEEICHT
          name: Vergleichsmessung (nicht geeicht)
          description: Z89
        - value: MESSWERTNACHBILDUNG_AUS_GEEICHTEN_WERTEN
          name: Messwertnachbildung aus geeichten Werten
          description: Z90
        - value: MESSWERTNACHBILDUNG_AUS_NICHT_GEEICHTEN_WERTEN
          name: Messwertnachbildung aus nicht geeichten Werten
          description: Z91
        - value: INTERPOLATION
          name: Interpolation
          description: Z92
        - value: HALTEWERT
          name: Haltewert
          description: Z93
        - value: BILANZIERUNG_NETZABSCHNITT
          name: Bilanzierung Netzabschnit
          description: Z94
        - value: HISTORISCHE_MESSWERTE
          name: Historische Messwerte
          description: Z95
        - value: STATISTISCHE_METHODE
          name: Statistische Methode
          description: ZJ2
        - value: AUFTEILUNG
          name: Aufteilung
          description: ZQ8
        - value: VERWENDUNG_VON_WERTEN_DES_STOERMENGENZAEHLWERKS
          name: Verwendung von Werten des Störmengenzählwerks
          description: ZQ9
        - value: UMGANGS_UND_KORREKTURMENGEN
          name: Umgangs- und Korrekturmengen
          description: ZR0
        - value: ANGABEN_MESSLOKATION
          name: Ersatzwertbildungsverfahren gemäß Angaben auf Ebene der Messlokation
          description: ZS0
        - value: KEIN_ZUGANG
          name: kein Zugang
          description: Z74
        - value: KOMMUNIKATIONSSTOERUNG
          name: Kommunikationsstörung
          description: Z75
        - value: NETZAUSFALL
          name: Netzausfall
          description: Z76
        - value: SPANNUNGSAUSFALL
          name: Spannungsausfall
          description: Z77
        - value: STATUS_GERAETEWECHSEL
          name: Gerätewechsel
          description: Z78
        - value: KALIBRIERUNG
          name: Kalibrierung
          description: Z79
        - value: GERAET_ARBEITET_AUSSERHALB_DER_BETRIEBSBEDINGUNGEN
          name: Gerät arbeitet außerhalb der Betriebsbedingungen
          description: Z80
        - value: MESSEINRICHTUNG_GESTOERT_DEFEKT
          name: Messeinrichtung gestört/defekt
          description: Z81
        - value: UNSICHERHEIT_MESSUNG
          name: Unsicherheit Messung
          description: Z82
        - value: BERUECKSICHTIGUNG_STOERMENGENZAEHLWERK
          name: Berücksichtigung Störmengenzählwerk
          description: Z98
        - value: MENGENUMWERTUNG_VOLLSTAENDIG
          name: Mengenumwertung unvollständig
          description: Z99
        - value: UHRZEIT_GESTELLT_SYNCHRONISATION
          name: Uhrzeit gestellt /Synchronisation
          description: ZA0
        - value: MESSWERT_UNPLAUSIBEL
          name: Messwert unplausibel
          description: ZA1
        - value: FALSCHER_WANDLERFAKTOR
          name: Falscher Wandlerfaktor
          description: ZA3
        - value: FEHLERHAFTE_ABLESUNG
          name: Fehlerhafte Ablesung
          description: ZA4
        - value: AENDERUNG_DER_BERECHNUNG
          name: Änderung der Berechnung
          description: ZA5
        - value: UMBAU_DER_MESSLOKATION
          name: Umbau der Messlokation
          description: ZA6
        - value: DATENBEARBEITUNGSFEHLER
          name: Datenbearbeitungsfehler
          description: ZA7
        - value: BRENNWERTKORREKTUR
          name: Brennwertkorrektur
          description: ZA8
        - value: Z_ZAHL_KORREKTUR
          name: Z-Zahl-Korrektur
          description: ZA9
        - value: STOERUNG_DEFEKT_MESSEINRICHTUNG
          name: Störung / Defekt Messeinrichtung
          description: ZB0
        - value: AENDERUNG_TARIFSCHALTZEITEN
          name: Änderung Tarifschaltzeiten
          description: ZB9
        - value: TARIFSCHALTGERAET_DEFEKT
          name: Tarifschaltgerät defekt
          description: ZC2
        - value: IMPULSWERTIGKEIT_NICHT_AUSREICHEND
          name: Impulswertigkeit nicht ausreichend
          description: ZC4
        - value: ENERGIEMENGE_IN_UNGEMESSENEM_ZEITINTERVALL
          name: Energiemenge in ungemessenem Zeitintervall
          description: ZJ8
        - value: ENERGIEMENGE_AUS_DEM_UNGEPAIRTEN_ZEITINTERVALL
          name: Energiemenge aus dem ungepairten Zeitintervall
          description: ZJ9
        - value: WARTUNGSARBEITEN_AN_GEEICHTEM_MESSGERAET
          name: Wartungsarbeiten an geeichtem Messgerät
          description: ZR1
        - value: GESTOERTE_WERTE
          name: gestörte Werte
          description: ZR2
        - value: WARTUNGSARBEITEN_AN_EICHRECHTSKONFORMEN_MESSGERAETEN
          name: Wartungsarbeiten an eichrechtskonformen Messgeräten
          description: ZR3
        - value: KONSISTENZ_UND_SYNCHRONPRUEFUNG
          name: Konsistenz- und Synchronprüfung
          description: ZR4
        - value: GRUND_ANGABEN_MESSLOKATION
          name: Grund der Ersatzwertbildung gemäß Angaben auf Ebene der Messlokation
          description: ZS9
        - value: >-
            ANFORDERUNG_IN_DIE_VERGANGENHEIT_ZUM_ANGEFORDERTEN_ZEITPUNKT_LIEGT_KEIN_WERT_VOR
          name: >-
            Anforderung in die Vergangenheit, zum angeforderten Zeitpunkt liegt
            kein Wert vor
          description: ZT8
        - value: UMSTELLUNG_GASQUALITAET
          name: Umstellung Gasqualität
          description: ZG3
        - value: >-
            ZAEHLERSTAND_ZUM_BEGINN_DER_ANGEGEBENEN_ENERGIEMENGE_VORHANDEN_UND_KOMMUNIZIERT
          name: >-
            Zählerstand zum Beginn der angegebenen Energiemenge vorhanden und
            kommuniziert
          description: Z36
        - value: >-
            ZAEHLERSTAND_ZUM_ENDE_DER_ANGEGEBENEN_ENERGIEMENGE_VORHANDEN_UND_KOMMUNIZIERT
          name: >-
            Zählerstand zum Ende der angegebenen Energiemenge vorhanden und
            kommuniziert
          description: Z37
        - value: >-
            ZAEHLERSTAND_ZUM_BEGINN_DER_ANGEGEBENEN_ENERGIEMENGE_NICHT_VORHANDEN_DA_MENGENABGRENZUNG
          name: >-
            Zählerstand zum Beginn der angegebenen Energiemenge nicht vorhanden
            da Mengenabgrenzung
          description: Z38
        - value: >-
            ZAEHLERSTAND_ZUM_ENDE_DER_ANGEGEBENEN_ENERGIEMENGE_NICHT_VORHANDEN_DA_MENGENABGRENZUNG
          name: >-
            Zählerstand zum Ende der angegebenen Energiemenge nicht vorhanden da
            Mengenabgrenzung
          description: Z39
        - value: GESCHEITERT
          name: ''
          description: ''
        - value: AUSGEBAUT
          name: ''
          description: ''
      x-apidog-folder: ''
    StatusArt:
      type: string
      title: StatusArt
      description: StatusArt
      enum:
        - PLAUSIBILISIERUNGSHINWEIS
        - ERSATZWERTBILDUNGSVERFAHREN
        - KORREKTURGRUND
        - GRUND_ERSATZWERTBILDUNGSVERFAHREN
        - GASQUALITAET
        - MESSKLASSIFIZIERUNG
      x-apidog-enum:
        - value: PLAUSIBILISIERUNGSHINWEIS
          name: Plausibilisierungshinweis
          description: Z33
        - value: ERSATZWERTBILDUNGSVERFAHREN
          name: Ersatzwertbildungsverfahren
          description: Z32
        - value: KORREKTURGRUND
          name: Korrekturgrund
          description: Z34
        - value: GRUND_ERSATZWERTBILDUNGSVERFAHREN
          name: Grund der Ersatzwertbildung
          description: Z40
        - value: GASQUALITAET
          name: Gasqualität
          description: Z31
        - value: MESSKLASSIFIZIERUNG
          name: Messklassifizierung
          description: '10'
      x-apidog-folder: ''
    Tarifstufe:
      type: string
      title: Tarifstufe
      description: Tarifstufe
      enum:
        - TARIFSTUFE_0
        - TARIFSTUFE_1
        - TARIFSTUFE_2
        - TARIFSTUFE_3
        - TARIFSTUFE_4
        - TARIFSTUFE_5
        - TARIFSTUFE_6
        - TARIFSTUFE_7
        - TARIFSTUFE_8
        - TARIFSTUFE_9
      x-apidog-enum:
        - value: TARIFSTUFE_0
          name: Tarifstufe 0
          description: Z20
        - value: TARIFSTUFE_1
          name: Tarifstufe 1
          description: Z21
        - value: TARIFSTUFE_2
          name: Tarifstufe 2
          description: Z22
        - value: TARIFSTUFE_3
          name: Tarifstufe 3
          description: Z23
        - value: TARIFSTUFE_4
          name: Tarifstufe 4
          description: Z24
        - value: TARIFSTUFE_5
          name: Tarifstufe 5
          description: Z25
        - value: TARIFSTUFE_6
          name: Tarifstufe 6
          description: Z26
        - value: TARIFSTUFE_7
          name: Tarifstufe 7
          description: Z27
        - value: TARIFSTUFE_8
          name: Tarifstufe 8
          description: Z28
        - value: TARIFSTUFE_9
          name: Tarifstufe 9
          description: Z29
      x-apidog-folder: ''
    Verbrauchsmengetyp:
      title: Verbrauchsmengetyp
      type: string
      enum:
        - ARBEITLEISTUNGTAGESPARAMETERABHMALO
        - VERANSCHLAGTEJAHRESMENGE
        - TUMKUNDENWERT
      description: Verbrauchsmengetyp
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
    Messwertstatus:
      type: string
      title: Messwertstatus
      description: Der Status eines Zählerstandes
      enum:
        - ABGELESEN
        - ERSATZWERT
        - VORSCHLAGSWERT
        - NICHT_VERWENDBAR
        - PROGNOSEWERT
        - ENERGIEMENGESUMMIERT
        - VOLAEUFIGERWERT
        - FEHLT
        - ANGABE_FUER_LIEFERSCHEIN
        - GRUNDLAGE_POG_ERMITTLUNG
      x-apidog-enum:
        - value: ABGELESEN
          name: Wahrer Wert
          description: '220'
        - value: ERSATZWERT
          name: Ersatzwert
          description: '67'
        - value: VORSCHLAGSWERT
          name: Vorschlagswert
          description: '201'
        - value: NICHT_VERWENDBAR
          name: Nicht verwendbarer Wert
          description: '20'
        - value: PROGNOSEWERT
          name: Prognosewert
          description: '187'
        - value: ENERGIEMENGESUMMIERT
          name: Energiemenge summiert (Summenwert, Bilanzsumme)
          description: '79'
        - value: VOLAEUFIGERWERT
          name: Vorläufiger Wert
          description: Z18
        - value: FEHLT
          name: Fehlender Wert
          description: Z30
        - value: ANGABE_FUER_LIEFERSCHEIN
          name: Angabe für Lieferschein
          description: Z31
        - value: GRUNDLAGE_POG_ERMITTLUNG
          name: Grundlage POG-Ermittlung
          description: Z47
      x-apidog-folder: ''
    Wertermittlungsverfahren:
      title: Wertermittlungsverfahren
      type: string
      enum:
        - PROGNOSE
        - MESSUNG
      description: Wertermittlungsverfahren
      x-apidog-folder: ''
    Zaehlwerk:
      title: Zaehlwerk
      type: object
      properties:
        zaehlwerkId:
          type: string
          description: >-
            Identifikation des Zählwerks (Registers) innerhalb des Zählers.
            Oftmals eine laufende Nummer hinter der

            Zählernummer. Z.B. 47110815_1
        bezeichnung:
          type: string
          description: >-
            Bezeichnung des Zählwerks auf dem Gerät, dient zur Identifizierung
            und Beschreibung der lokalen Kennzeichnung auf dem Gerät (z. B. HT
            oder NT)

            CCI Z63

            PI 55643 55648 55653 55658 55663 55669 55553 55555 55168 55169
        richtung: *ref_1
        obisKennzahl:
          type: string
          description: >-
            Produktidentifikation bei Austausch von Daten der Energiemengen
            werden gewährleistet durch OBIS Kennzahlen.

            PIA 5 OBIS-Kennzahl der Netzlokation

            PI 55639 55644 55649 55654 55659 55664 55060 55043 55168 55169

            PIA 5 OBIS-Kennzahl der Marktlokation

            PI 55684 55685 55640 55645 55650 55655 55660 55665 55553 55555 55035
            55095 55060 55043 55168 55169 55239 55074 55075 55076 55195 55196 

            RFF Z10 Referenz auf die OBIS-Kennzahl der Marktlokation

            PI 55616 55622 

            PIA 5 OBIS-Daten der Marktlokation der beteiligten Marktrolle

            PI 55196

            PIA 5 OBIS-Kennzahl der Tranche

            PI 55686 55687 55642 55647 55652 55657 55662 55667 55095 55074 55075
            55076 55195 55196

            PIA 5 OBIS-Kennzahl der Zähleinrichtung /Smartmeter-Gateway

            PI 55643 55648 55653 55658 55663 55669 55553 55555 55035 55095 55060
            55043 55168 55169 55074 55075 55076
        wandlerfaktor:
          type: number
          format: float
          description: >-
            Mit diesem Faktor wird eine Zählerstandsdifferenz multipliziert, um
            zum eigentlichen Verbrauch im Zeitraum zu

            kommen.
        einheit: *ref_2
        schwachlastfaehig: &ref_3
          $ref: '#/components/schemas/Schwachlastfaehig'
          description: >-
            Schwachlastfähigkeit, die Beschreibung der Schwachlastfähigkeit wird
            für die Konzessionsabgabe genutzt. 

            CCI Z10

            PI 55643 55648 55653 55658 55663 55669
        verbrauchsart:
          type: array
          items:
            $ref: '#/components/schemas/Verbrauchsart'
          description: >-
            Angabe für welchen Verwendungszweck die Stromentnahme an der
            OBIS-Kennzahl der Marktlokation erfolgt. Definiert den
            Verwendungszweck des Stroms: 

            CAV Z64

            PI 55616 55622 55035 
        unterbrechbarkeit:
          $ref: '#/components/schemas/Unterbrechbarkeit'
          description: >-
            Unterbrechbarkeit Marktlokation, Angabe, ob eine Unterbrechung der
            Verbrauchseinrichtung durch den Netzbetreiber möglich ist.

            CAV Z62

            PI 55616 55622 55035
        waermenutzung:
          $ref: '#/components/schemas/Waermenutzung'
          description: >-
            Wärmenutzung Marktlokation, im Falle der Wärmenutzung wird eine
            genauere Angabe über die Wärmenutzung definiert.

            CAV Z56

            PI 55616 55622 55617 55623 55629 55635 55035 55060 55043 55168 55169
        konzessionsabgabe:
          $ref: '#/components/schemas/Konzessionsabgabe'
          description: |-
            Konzessionsabgabedaten
            CCI Z08
            PI 44112 44139 44142 44001 44002 44013 44014 44035
        steuerbefreit:
          type: boolean
          description: Steuerbefreit
        vorkommastelle:
          type: integer
          description: >-
            Angabe der Vorkommastelle des Zählwerks

            CAV Wert

            PI 55643 55648 55653 55658 55663 55669 55553 55555 55043 55168 55169
            55074 55075 55076
        nachkommastelle:
          type: integer
          description: >-
            Angabe der Nachkommastelle des Zählwerks

            CAV Wert

            PI 55643 55648 55653 55658 55663 55669 55553 55555 55043 55168 55169
            55074 55075 55076
        abrechnungsrelevant:
          type: boolean
          description: Abrechnungsrelevant
        anzahlAblesungen:
          type: integer
          description: Anzahl Ablesungen
        zaehlzeiten:
          $ref: '#/components/schemas/Zaehlzeitregister'
          description: Zugeordnete Zählzeitdefinition
        konfiguration:
          type: string
          description: >-
            Angabe der Konfigurations-ID

            RFF AGK

            PI 55643 55648 55653 55658 55663 55669 55553 55555 55035 55095 55060
            55043 55168 55169 55074 55075 55076
        messprodukt:
          type: string
          description: |-
            Erforderliches Messprodukt Z11 der Malo/ Tranche/ Melo
            PIA 5
            PI 55043 55168 55169 
            Messprodukt der Tranche
            PI 55060 55043 55168 55169 
            Messprodukt der Messlokation
            PI 55060 55043 55168 55169
            Erforderliches Produkt der Marktlokation ORDERS 
            PI 17123 17121 17134
            Erforderliches Produkt der Tranche ORDERS 
            PI 17121 17134 
            Erforderliches Produkt der Messlokation ORDERS 
            PI 17121 17118 17003 17134 17135
            Erforderliches Produkt der Netzlokation ORDERS
            PI 17121 17003
        wertegranularitaet:
          $ref: '#/components/schemas/Wertegranularitaet'
          description: >-
            Mit der Wertegranularität wird angegeben in welchem Intervall Werte
            der im PIA+5 genannten OBIS-Kennzahl im Markt

            bereitgestellt werden. ZD9 Jährlich ZE8 Halbjährlich ZE9
            Quartalsweise ZB7 Monatlich

            CCI ZE4

            PI 55640 55645 55650 55655 55660 55665 55643 55648 55653 55658 55663
            55669 55553 55555 55035 55095 55060 55043 55168 55169 55074 55075
            55076
        notwendigkeitZweiteMessung:
          $ref: '#/components/schemas/NotwendigkeitZweiteMessung'
          description: >-
            Weitere Beschreibung erforderliches Messprodukt, Notwendigkeit einer
            zweiten Messung vorhanden oder nicht vorhanden. Der Wert dient dem
            MSB zur Ermittlung, Plausibilisierung oder auch Ersatzwertbildung an
            der Melo. 

            CAV ZC9

            PI 55060 55043 55168 55169

            ORDERS PI 17121 17118
        werteuebermittlungVerwendungszweck:
          $ref: '#/components/schemas/WerteuebermittlungVerwendungszweck'
          description: >-
            Werteübermitlung an den NB aufgrund weiterem Verwendungszweck
            vorhanden oder nicht vorhanden. Das wird benötigt, da noch nicht
            alle Berechnungsformeln für Abrechnungszwecke ausgetauscht werden
            können.  

            CCI Z88

            PI 55060 55043 55168 55169

            ORDERS PI 17121 17118
        artEMobilitaet:
          $ref: '#/components/schemas/ArtEmobilitaet'
          description: >-
            Art der E-Mobilität, im Falle der E-Mobilität wird eine genauere
            Angabe über die Art definitiert. 

            CAV Z87

            PI 55616 55622 55617 55623 55629 55635 55035 55060 55043 55168 55169
        konfigurationsprodukt:
          type: string
          description: Konfigurationsprodukt
        keinKonfigurationsprodukt:
          type: boolean
          description: Kein Konfigurationsprodukt
        leistungskurvendefinition:
          type: string
          description: Leistungskurvendefinition
        verwendungszwecke:
          type: array
          items:
            $ref: '#/components/schemas/Verwendungszweck'
          description: Verwendungungszweck der Werte Marktlokation, Tranche
        verwendungszweckNB:
          type: string
          description: Codes gemäß Codeliste der Verwendungszwecke Verwendungszweck NB
        verwendungszweckLF:
          type: string
          description: Codes gemäß Codeliste der Verwendungszwecke Verwendungszweck LF
        verwendungszweckUENB:
          type: string
          description: Codes gemäß Codeliste der Verwendungszwecke Verwendungszweck ÜNB
        keinProdukt:
          type: boolean
          description: 'CCI+11++ZF6: keinProdukt zugeordnet'
      x-apidog-orders:
        - zaehlwerkId
        - bezeichnung
        - richtung
        - obisKennzahl
        - wandlerfaktor
        - einheit
        - schwachlastfaehig
        - verbrauchsart
        - unterbrechbarkeit
        - waermenutzung
        - konzessionsabgabe
        - steuerbefreit
        - vorkommastelle
        - nachkommastelle
        - abrechnungsrelevant
        - anzahlAblesungen
        - zaehlzeiten
        - konfiguration
        - messprodukt
        - wertegranularitaet
        - notwendigkeitZweiteMessung
        - werteuebermittlungVerwendungszweck
        - artEMobilitaet
        - konfigurationsprodukt
        - keinKonfigurationsprodukt
        - leistungskurvendefinition
        - verwendungszwecke
        - verwendungszweckNB
        - verwendungszweckLF
        - verwendungszweckUENB
        - keinProdukt
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    Verwendungszweck:
      title: Verwendungszweck
      type: object
      properties:
        marktrolle: &ref_6
          $ref: '#/components/schemas/Marktrolle'
          description: >-
            Identifizierung der Marktrolle

            CCI ZA8

            PI 55639 55644 55659 55664 55043 55168 55169 55649 55654 55684 55685
            55686 55687 55660 55665 55662 55667 

            ORDERS PI 17121 17134
        zweck:
          type: array
          items:
            $ref: '#/components/schemas/VerwendungszweckValue'
          description: >-
            Verwendungszweck der Werte

            CAV Z47

            PI 55639 55644 55659 55664 55043 55168 55169 55649 55654 55640 55645
            55660 55665 55650 55655 

            PI 55684 55685 55686 55687 55662 55667 

            ORDERS

            PI 17121 17134
      x-apidog-orders:
        - marktrolle
        - zweck
      description: .
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    VerwendungszweckValue:
      type: string
      title: VerwendungszweckValue
      description: VerwendungszweckValue
      enum:
        - NETZNUTZUNGSABRECHNUNG
        - BILANZKREISABRECHNUNG
        - MEHRMINDERMENGENABRECHNUNG
        - ENDKUNDENABRECHNUNG
        - UEBERMITTLUNG_AN_DAS_HKNR
        - BLINDARBEITSABRECHNUNG
        - ERMITTLUNG_AUSGEGLICHENHEIT_BILANZKREIS
        - BLINDARBEITABRECHNUNG_BETRIEBSFUEHRUNG
        - ES_LIEGT_KEIN_VERWENDUNGSZWECK_VOR
      x-apidog-enum:
        - value: NETZNUTZUNGSABRECHNUNG
          name: Netznutzungsabrechnung
          description: Z84
        - value: BILANZKREISABRECHNUNG
          name: Bilanzkreisabrechnung
          description: Z85
        - value: MEHRMINDERMENGENABRECHNUNG
          name: Mehrmindermengenabrechnung
          description: Z86
        - value: ENDKUNDENABRECHNUNG
          name: Endkundenabrechnung
          description: Z47
        - value: UEBERMITTLUNG_AN_DAS_HKNR
          name: Übermitlung an das HKNR
          description: Z92
        - value: BLINDARBEITSABRECHNUNG
          name: ''
          description: ''
        - value: ERMITTLUNG_AUSGEGLICHENHEIT_BILANZKREIS
          name: Zur Ermitlung der Ausgeglichenheit von Bilanzkreisen
          description: ZB5
        - value: BLINDARBEITABRECHNUNG_BETRIEBSFUEHRUNG
          name: Blindarbeitabrechnung / Betriebsführung
          description: ZD1
        - value: ES_LIEGT_KEIN_VERWENDUNGSZWECK_VOR
          name: Es liegt kein Verwendungszweck vor
          description: ZE1
      x-apidog-folder: ''
    Marktrolle:
      type: string
      title: Marktrolle
      description: Diese Rollen kann ein Marktteilnehmer einnehmen
      enum:
        - NB
        - LF
        - MSB
        - MSBA
        - GMSB
        - MDL
        - DL
        - BKV
        - UENB
        - KUNDE-SELBST-NN
        - MGV
        - EIV
        - RB
        - KUNDE
        - INTERESSENT
        - KN
        - UBA
        - BIKO
        - ESA
      x-apidog-enum:
        - value: NB
          name: Netzbetreiber
          description: Z88
        - value: LF
          name: Lieferant
          description: Z89
        - value: MSB
          name: Messstellenbetreiber
          description: Z91
        - value: MSBA
          name: Messstellenbetreiber Alt
          description: ZB4
        - value: GMSB
          name: Grundzuständiger Messstellenbetreiber
          description: ZF0
        - value: MDL
          name: ''
          description: ''
        - value: DL
          name: ''
          description: ''
        - value: BKV
          name: ''
          description: ''
        - value: UENB
          name: Übertragungsnetzbetreiber
          description: Z90
        - value: KUNDE-SELBST-NN
          name: ''
          description: ''
        - value: MGV
          name: ''
          description: ''
        - value: EIV
          name: ''
          description: ''
        - value: RB
          name: ''
          description: ''
        - value: KUNDE
          name: ''
          description: ''
        - value: INTERESSENT
          name: ''
          description: ''
        - value: KN
          name: ''
          description: ''
        - value: UBA
          name: ''
          description: ''
        - value: BIKO
          name: ''
          description: ''
        - value: ESA
          name: ''
          description: ''
      x-apidog-folder: ''
    ArtEmobilitaet:
      type: string
      title: ArtEmobilitaet
      description: ArtEmobilitaet
      enum:
        - WB
        - LS
        - LP
      x-apidog-enum:
        - value: WB
          name: Wallbox
          description: ZE6
        - value: LS
          name: E-Mobilitätsladesäule
          description: Z87
        - value: LP
          name: Ladepark
          description: ZE7
      x-apidog-folder: ''
    WerteuebermittlungVerwendungszweck:
      type: string
      title: WerteuebermittlungVerwendungszweck
      description: Werteübermitlung an den NB aufgrund weiterem Verwendungszweck
      enum:
        - VORHANDEN
        - NICHT_VORHANDEN
      x-apidog-enum:
        - value: VORHANDEN
          name: vorhanden
          description: Z06
        - value: NICHT_VORHANDEN
          name: nicht vorhanden
          description: Z07
      x-apidog-folder: ''
    NotwendigkeitZweiteMessung:
      type: string
      title: NotwendigkeitZweiteMessung
      description: NotwendigkeitZweiteMessung
      enum:
        - VORHANDEN
        - NICHT_VORHANDEN
      x-apidog-enum:
        - value: VORHANDEN
          name: vorhanden
          description: Z06
        - value: NICHT_VORHANDEN
          name: nicht vorhanden
          description: Z07
      x-apidog-folder: ''
    Wertegranularitaet:
      type: string
      title: Wertegranularitaet
      description: Wertegranularitaet
      enum:
        - JAEHRLICH
        - HALBJAEHRLICH
        - QUARTALSWEISE
        - MONATLICH
      x-apidog-enum:
        - value: JAEHRLICH
          name: Jährlich
          description: ZD9
        - value: HALBJAEHRLICH
          name: Halbjährlich
          description: ZE8
        - value: QUARTALSWEISE
          name: Quartalsweise
          description: ZE9
        - value: MONATLICH
          name: Monatlich
          description: ZB7
      x-apidog-folder: ''
    Zaehlzeitregister:
      title: Zaehlzeitregister
      type: object
      properties:
        register:
          type: string
          description: >-
            Code des Zählzeitregisters

            CCI Z38 

            PI 55218 55220 55640 55645 55650 55655 55660 55665 55643 55648 55653
            55658 55663 55669 55553 55555 55035 55060 55043 55168 55169 

            UTILTS CCI Z38

            PI 25004
        zaehlzeitDefinition:
          type: string
          description: >-
            Code der Zählzeitdefinition

            CCI Z39

            PI 55218 55220 55035 55640 55645 55650 55655 55660 55665 55643 55648
            55653 55658 55663 55669 55553 55555 55060 55043 55168 55169

            CCI Z41 Keine Zählzeit für Messprodukt erforderlich

            PI 55060 55043 55168 55169

            Z39 Code der Zählzeitdefinition ORDERS

            Z41 Keine Zählzeit für Messprodukt erforderlich ORDERS

            CCI Z39

            PI 17123 17121 17118 17134 17135

            UTILTS RFF Z27

            PI 25004
        schwachlastfaehig: *ref_3
      x-apidog-orders:
        - register
        - zaehlzeitDefinition
        - schwachlastfaehig
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    Konzessionsabgabe:
      title: Konzessionsabgabe
      type: object
      properties:
        satz:
          $ref: '#/components/schemas/AbgabeArt'
          description: |-
            Gruppen der KAV
            CAV KAS
        kosten:
          type: number
          format: float
          description: Konzessionsabgabe in Euro/kWh
        kategorie:
          type: string
          description: >-
            Gebührenkategorie der Konzessionsabgabe - Übermittlung von
            zusätzlichen Informationen
      x-apidog-orders:
        - satz
        - kosten
        - kategorie
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    AbgabeArt:
      type: string
      title: AbgabeArt
      description: Art der Konzessionsabgabe
      enum:
        - KAS
        - SA
        - SAS
        - TA
        - TAS
        - TK
        - TKS
        - TS
        - TSS
      x-apidog-enum:
        - value: KAS
          name: >-
            für alle konzessionsvertraglichen Sonderregelungen, die nicht in die
            Systematik der KAV eingegliedert sind
          description: KAS
        - value: SA
          name: >-
            Sondervertragskunden < 1 kV nach § 2 (7) und > 1 kV, Preis nach § 2
            (3) (für Strom 0,11 ct/ kWh und für Gas 0,03 ct/kWh)
          description: SA
        - value: SAS
          name: >-
            Kennzeichnung, dass ein abweichender Preis für Sondervertragskunden
            vorliegt
          description: SAS
        - value: TA
          name: >-
            Tarifkunden, für Strom § 2. (2) 1b HT bzw. ET (hohe KA) und für Gas
            § 2 (2) 2b
          description: TA
        - value: TAS
          name: Kennzeichnung, dass ein abweichender Preis für Tarifkunden vorliegt
          description: TAS
        - value: TK
          name: >-
            für Gas nach KAV § 2 (2) 2a bei ausschließlicher Nutzung zum Kochen
            und Warmwassererzeugung
          description: TK
        - value: TKS
          name: >-
            Kennzeichnung, wenn nach KAV § 2 (2) 2a ein anderer Preis zu
            verwenden ist
          description: TKS
        - value: TS
          name: ''
          description: ''
        - value: TSS
          name: ''
          description: ''
      x-apidog-folder: ''
    Waermenutzung:
      type: string
      title: Waermenutzung
      description: Waermenutzung
      enum:
        - SPEICHERHEIZUNG
        - WAERMEPUMPE
        - DIREKTHEIZUNG
        - WAERMEPUMPE_WAERME_KAELTE
        - WAERMEPUMPE_KAELTE
        - WAERMEPUMPE_WAERME
      x-apidog-enum:
        - value: SPEICHERHEIZUNG
          name: Speicherheizung
          description: Z56
        - value: WAERMEPUMPE
          name: Wärmepumpe (unspezifiziert)
          description: Z57
        - value: DIREKTHEIZUNG
          name: Direktheizung
          description: Z61
        - value: WAERMEPUMPE_WAERME_KAELTE
          name: Wärmepumpe (Wärme und Kälte)
          description: ZV5
        - value: WAERMEPUMPE_KAELTE
          name: Wärmepumpe (Kälte)
          description: ZV6
        - value: WAERMEPUMPE_WAERME
          name: Wärmepumpe (Wärme)
          description: ZV7
      x-apidog-folder: ''
    Unterbrechbarkeit:
      type: string
      title: Unterbrechbarkeit
      description: Unterbrechbarkeit
      enum:
        - UV
        - NUV
      x-apidog-enum:
        - value: UV
          name: unterbrechbare Verbrauchseinrichtung
          description: Z62
        - value: NUV
          name: nicht-unterbrechbare Verbrauchseinrichtung
          description: Z63
      x-apidog-folder: ''
    Verbrauchsart:
      type: string
      title: Verbrauchsart
      description: Verbrauchsart
      enum:
        - KL
        - W
        - EMOB
        - SB
        - SW
        - WK
      x-apidog-enum:
        - value: KL
          name: Kraft/Licht
          description: Z64
        - value: W
          name: ''
          description: ''
        - value: EMOB
          name: E-Mobilität
          description: ZE5
        - value: SB
          name: Straßenbeleuchtung
          description: ZA8
        - value: SW
          name: Steuerung Wärmeabgabe
          description: ZB3
        - value: WK
          name: Wärme/Kälte
          description: Z65
      x-apidog-folder: ''
    Schwachlastfaehig:
      type: string
      title: Schwachlastfaehig
      description: Schwachlastfaehig
      enum:
        - SCHWACHLASTFAEHIG
        - NICHT_SCHWACHLASTFAEHIG
      x-apidog-enum:
        - value: SCHWACHLASTFAEHIG
          name: Schwachlast fähig
          description: Z60
        - value: NICHT_SCHWACHLASTFAEHIG
          name: Nicht-Schwachlast fähig
          description: Z59
      x-apidog-folder: ''
    Marktteilnehmer:
      title: Marktteilnehmer
      type: object
      properties:
        boTyp: *ref_4
        versionStruktur:
          type: string
          default: '1'
          description: versionStruktur
        geschaeftspartnerrolle:
          $ref: '#/components/schemas/Geschaeftspartnerrolle'
          description: Rolle, die der Geschäftspartner hat (z.B. Interessent, Kunde).
        anrede:
          type: string
          description: Anrede
        name1:
          type: string
          description: 'Erster Teil des Namens - Name des Unternehmens '
        name2:
          type: string
          description: Zweiter Teil des Namens
        name3:
          type: string
          description: Dritter Teil des Namens
        name4:
          type: string
          description: Vierter Teil des Namens
        partneradresse: *ref_5
        gewerbekennzeichnung:
          type: boolean
          description: >-
            Kennzeichnung ob es sich um einen Gewerbe/Unternehmen
            (gewerbeKennzeichnung = true) oder eine Privatperson handelt.
            (gewerbeKennzeichnung = false)
        externeKundenummerLieferant:
          type: string
          description: externe Kundenummer Lieferant
        marktrolle: *ref_6
        rollencodenummer:
          type: string
          description: |-
            Gibt die Codenummer der Marktrolle an - MP ID
            ORDERS NAD Z31 Übertragungsnetzbetreiber 
            PI 17134
            ORDERS NAD DEB Messstellenbetreiber
            PI 17003 17134 17135
            IFTSTA NAD DEB Messstellenbetreiber 
            PI 21007 21015 21018
        rollencodetyp:
          $ref: '#/components/schemas/Rollencodetyp'
          description: >-
            Gibt den Typ des Codes an - Verantwortliche Stelle für die
            Codepflege

            9 GS1

            293 DE, BDEW (Bundesverband der Energie- und Wasserwirtschaft e.V.)

            332 DE, DVGW Service & Consult GmbH 
        umsatzsteuerId:
          type: string
          description: |-
            Umsatzsteuernummer
            RFF VA
            PI 37000 37001 37002 37005 37004 37003 37006
        steuernummer:
          type: string
          description: |-
            Steuernummer
            RFF FC
            PI 37000 37001 37002 37005 37004 37003 37006
        ansprechpartner:
          $ref: '#/components/schemas/Ansprechpartner'
          description: |-
            Ansprechpartner innerhalb des im vorangegangenen NAD-Segment
            CTA IC 
        makoadresse:
          type: string
          description: >-
            Die 1:1-Kommunikationsadresse des Marktteilnehmers. Diese wird in
            der Marktkommunikation verwendet.
        downloadlinkZertifikat:
          type: string
          description: Downloadlink Zertifikat
        amtsgericht:
          type: string
          description: |-
            Amtsgericht - Angabe des Gerichtes
            FTX Z15
            PI 37000 37001 37002 37005 37004 37003 37006
        hrnummer:
          type: string
          description: Handelsregister-Nummer
        website:
          type: string
          description: |-
            Internetseite (URL) 
            FTX Z13
            PI 37000 37001 37002 37005 37004 37003 37006
        faxnummer:
          type: string
          description: |-
            Faxnummer des Unternehmens
            RFF Z25
            PI 37000 37001 37002 37005 37004 37003 37006
        kommunikationsrolle:
          $ref: '#/components/schemas/Kommunikationsrolle'
          description: Ansprechpartner für den Themenbereich
        weiterverpflichtet:
          type: boolean
          description: >-
            Art der Leistungserbringung

            Z19 Auf vertraglicher Grundlage gegenüber Anschlussnutzer /
            Anschlussnehmer

            Z20 In der Ausübung der Weiterverpflichtung durch den gMSB

            PI 55002 55078 55602 55603 55013 55616 55622 55628 55634 55690 55035
            55095 55060 55043 55168 55169
        kommunikationsparameter:
          $ref: '#/components/schemas/Kommunikationsparameter'
          description: nicht in Benutzung
        messstellenbetreiberEigenschaft:
          $ref: '#/components/schemas/MSBEigenschaft'
          description: >-
            Eigenschaft des Messstellenbetreiber an der Lokation

            CAV Z39

            PI 55002 55078 55602 55603 55013 55616 55622 55628 55634 55690 55035
            55095 55060 55043 55168 55169
        bankverbindung:
          type: array
          items:
            $ref: '#/components/schemas/Bankverbindung'
          description: |-
            Bankverbindung
            FII BK
            PI 37000 37001 37002 37005 37004 37003 37006
        erreichbarkeit:
          type: array
          items:
            $ref: '#/components/schemas/Erreichbarkeit'
          description: |-
            Erreichbarkeit des Unternehmens  an Werktagen
            CCI Z40
            PI 37000 37001 37002 37005 37004 37003 37006
        ipAdresse:
          type: string
          description: |-
            IP-Adresse des Absenders
            FTX Z27
        ipRange:
          $ref: '#/components/schemas/IpRange'
          description: |-
            IP-Range des Absenders
            FTX Z28
        zuordnungVon:
          type: string
          format: date-time
          description: Startdatum der Zuordnung des Marktteilnehmers
        zuordnungBis:
          type: string
          format: date-time
          description: Enddatum der Zuordnung des Marktteilnehmers
        bilanzkreis:
          type: string
          description: Bilanzkreis
        verwendungszweckBilanzkreis:
          $ref: '#/components/schemas/VerwendungszweckBilanzkreis'
          description: Verwendungszweck des Bilanzkreises
      required:
        - boTyp
        - versionStruktur
      x-apidog-orders:
        - boTyp
        - versionStruktur
        - geschaeftspartnerrolle
        - anrede
        - name1
        - name2
        - name3
        - name4
        - partneradresse
        - gewerbekennzeichnung
        - externeKundenummerLieferant
        - marktrolle
        - rollencodenummer
        - rollencodetyp
        - umsatzsteuerId
        - steuernummer
        - ansprechpartner
        - makoadresse
        - downloadlinkZertifikat
        - amtsgericht
        - hrnummer
        - website
        - faxnummer
        - kommunikationsrolle
        - weiterverpflichtet
        - kommunikationsparameter
        - messstellenbetreiberEigenschaft
        - bankverbindung
        - erreichbarkeit
        - ipAdresse
        - ipRange
        - zuordnungVon
        - zuordnungBis
        - bilanzkreis
        - verwendungszweckBilanzkreis
      examples:
        - $ref: >-
            https://raw.githubusercontent.com/conuti-gmbh/bo4e-schema/master/docs/examples/bo/Marktteilnehmer.json
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    VerwendungszweckBilanzkreis:
      type: string
      title: VerwendungszweckBilanzkreis
      enum:
        - VERBRAUCHENDE_MARKTLOKATION
        - ERZEUGENDE_MARKTLOKATION_EEG
        - ERZEUGENDE_MARKTLOKATION_KWKG
        - SONSTIGE_ERZEUGENDE_MARKTLOKATION
      description: VerwendungszweckBilanzkreis
      x-apidog-folder: ''
    IpRange:
      title: IpRange
      type: object
      properties:
        untereGrenze:
          type: string
          description: untere Grenze der IP-Range des Absenders
        obereGrenze:
          type: string
          description: obere Grenze der IP-Range des Absenders
      x-apidog-orders:
        - untereGrenze
        - obereGrenze
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    Erreichbarkeit:
      title: Erreichbarkeit
      type: object
      properties:
        verfuegbarkeit:
          $ref: '#/components/schemas/Verfuegbarkeit'
          description: |-
            Erreichbarkeit des Unternehmens an den Werktagen
            DTM Z36
            PI 37000 37001 37002 37005 37004 37003 37006
        zeit:
          type: string
          description: |-
            Zeit der Erreichbarkeit
            501 HHMMHHMM
      x-apidog-orders:
        - verfuegbarkeit
        - zeit
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    Verfuegbarkeit:
      type: string
      title: Verfuegbarkeit
      description: Verfuegbarkeit
      enum:
        - MONTAG
        - DIENSTAG
        - MITTWOCH
        - DONNERSTAG
        - FREITAG
        - PAUSE
      x-apidog-enum:
        - value: MONTAG
          name: Verfügbarkeit Montag
          description: Z36
        - value: DIENSTAG
          name: Verfügbarkeit Dienstag
          description: Z37
        - value: MITTWOCH
          name: Verfügbarkeit Mittwoch
          description: Z38
        - value: DONNERSTAG
          name: Verfügbarkeit Donnerstag
          description: Z39
        - value: FREITAG
          name: Verfügbarkeit Freitag
          description: Z40
        - value: PAUSE
          name: Mittagspause (= Ausschluss der Verfügbarkeit)
          description: Z41
      x-apidog-folder: ''
    Bankverbindung:
      title: Bankverbindung
      type: object
      properties:
        verwendungszweck:
          $ref: '#/components/schemas/BankverbindungVerwendungszweck'
          description: nicht in Benutzung
        iban:
          type: string
          description: IBAN
        kontoinhaber:
          type: string
          description: Der Kontoinhaber
        bic:
          type: string
          description: BIC Code
        kreditinstitut:
          type: string
          description: Name des Kreditinstitut
      x-apidog-orders:
        - verwendungszweck
        - iban
        - kontoinhaber
        - bic
        - kreditinstitut
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    BankverbindungVerwendungszweck:
      title: BankverbindungVerwendungszweck
      type: string
      enum:
        - BV_ZAHLUNG_NNA
        - BV_ZAHLUNG_MMMA
        - BV_ZAHLUNG_MSB_ABRECHNNUNG
        - BV_ZAHLUNG_ENT_SPERREN_ABRECHNUNG
        - BV_SONSTIGE
      description: BankverbindungVerwendungszweck
      x-apidog-folder: ''
    MSBEigenschaft:
      type: string
      title: MSBEigenschaft
      description: MSBEigenschaft
      enum:
        - GRUNDZUSTAENDIGER_MESSSTELLENBETREIBER
        - WETTBEWERBLICHER_MESSSTELLENBETREIBER
        - AUFFANGMESSSTELLENBETREIBER
      x-apidog-enum:
        - value: GRUNDZUSTAENDIGER_MESSSTELLENBETREIBER
          name: Grundzuständiger Messstellenbetreiber
          description: Z39
        - value: WETTBEWERBLICHER_MESSSTELLENBETREIBER
          name: Wetbewerblicher Messstellenbetreiber
          description: Z40
        - value: AUFFANGMESSSTELLENBETREIBER
          name: Auffangmessstellenbetreiber
          description: Z41
      x-apidog-folder: ''
    Kommunikationsparameter:
      title: Kommunikationsparameter
      type: object
      properties:
        zieladresse:
          $ref: '#/components/schemas/Zieladresse'
          description: nicht in Benutzung
        zertifikatsAussteller:
          $ref: '#/components/schemas/ZertifikatsAussteller'
          description: nicht in Benutzung
        zertifikatsNutzer:
          $ref: '#/components/schemas/ZertifikatsNutzer'
          description: nicht in Benutzung
      x-apidog-orders:
        - zieladresse
        - zertifikatsAussteller
        - zertifikatsNutzer
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    ZertifikatsNutzer:
      title: ZertifikatsNutzer
      type: object
      properties:
        zertifikatsNutzer1:
          type: string
          description: Zertifikatsnutzer 1
        zertifikatsNutzer2:
          type: string
          description: Zertifikatsnutzer 2
        zertifikatsNutzer3:
          type: string
          description: Zertifikatsnutzer 3
        zertifikatsNutzer4:
          type: string
          description: Zertifikatsnutzer 4
        zertifikatsNutzer5:
          type: string
          description: Zertifikatsnutzer 5
      x-apidog-orders:
        - zertifikatsNutzer1
        - zertifikatsNutzer2
        - zertifikatsNutzer3
        - zertifikatsNutzer4
        - zertifikatsNutzer5
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    ZertifikatsAussteller:
      title: ZertifikatsAussteller
      type: object
      properties:
        zertifikatsAussteller1:
          type: string
          description: Zertifikats Aussteller 1
        zertifikatsAussteller2:
          type: string
          description: Zertifikats Aussteller 2
        zertifikatsAussteller3:
          type: string
          description: Zertifikats Aussteller 3
        zertifikatsAussteller4:
          type: string
          description: Zertifikats Aussteller 4
        zertifikatsAussteller5:
          type: string
          description: Zertifikats Aussteller 5
      x-apidog-orders:
        - zertifikatsAussteller1
        - zertifikatsAussteller2
        - zertifikatsAussteller3
        - zertifikatsAussteller4
        - zertifikatsAussteller5
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    Zieladresse:
      title: Zieladresse
      type: object
      properties:
        zieladresse1:
          type: string
          description: Zieladresse URI IPv4 für die Bereitstellung der Werte
        zieladresse2:
          type: string
          description: Zieladresse URI IPv6 für die Bereitstellung der Werte
        zieladresse3:
          type: string
          description: Zieladresse 3
        zieladresse4:
          type: string
          description: Zieladresse 4
        zieladresse5:
          type: string
          description: Zieladresse 5
      x-apidog-orders:
        - zieladresse1
        - zieladresse2
        - zieladresse3
        - zieladresse4
        - zieladresse5
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    Kommunikationsrolle:
      type: string
      title: Kommunikationsrolle
      description: Kommunikationsrolle
      enum:
        - DATENAUSTAUSCH
        - RAHMENVERTRAEGE
        - KUENDIGUNGSPROZESSE
        - WECHSELPROZESSE
        - STAMMDATENPROZESSE
        - EINSPEISEPROZESSE
        - ABRECHNUNGSPROZESSE
        - MMMA_PROZESSE
        - BEWEGUNGSDATEN
        - ENT_SPERR_PROZESSE
        - BILANZIERUNGSPROZESSE
        - NETZANSCHLUSS_ANLAGEN
      x-apidog-enum:
        - value: DATENAUSTAUSCH
          name: Ansprechpartner Übertragungsweg / Datenaustausch
          description: Z10
        - value: RAHMENVERTRAEGE
          name: Ansprechpartner Rahmenverträge
          description: Z11
        - value: KUENDIGUNGSPROZESSE
          name: Ansprechpartner Kündigungsprozesse
          description: Z12
        - value: WECHSELPROZESSE
          name: Ansprechpartner Wechselprozesse
          description: Z13
        - value: STAMMDATENPROZESSE
          name: Ansprechpartner Stammdatenprozesse
          description: Z14
        - value: EINSPEISEPROZESSE
          name: Ansprechpartner Einspeiseprozesse
          description: Z16
        - value: ABRECHNUNGSPROZESSE
          name: Ansprechpartner Abrechnungsprozesse
          description: Z17
        - value: MMMA_PROZESSE
          name: Ansprechpartner MMMA-Prozesse
          description: Z18
        - value: BEWEGUNGSDATEN
          name: Ansprechpartner Bewegungsdaten
          description: Z19
        - value: ENT_SPERR_PROZESSE
          name: Ansprechpartner Sperr-/Entsperrprozesse
          description: Z20
        - value: BILANZIERUNGSPROZESSE
          name: Ansprechpartner Bilanzierungsprozesse / Bilanzkreismanagement
          description: Z21
        - value: NETZANSCHLUSS_ANLAGEN
          name: >-
            Ansprechpartner technischer Netzanschluss für Neuanlagen und
            Anlagenumbau
          description: Z33
      x-apidog-folder: ''
    Ansprechpartner:
      title: Ansprechpartner
      type: object
      properties:
        boTyp: *ref_4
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
      x-apidog-ignore-properties: []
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
      x-apidog-ignore-properties: []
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
    Rollencodetyp:
      type: string
      title: Rollencodetyp
      description: Rollencodetyp
      enum:
        - BDEW
        - GS1
        - GLN
        - DVGW
      x-apidog-enum:
        - value: BDEW
          name: DE, BDEW (Bundesverband der Energie- und Wasserwirtschaft e.V.)
          description: '293'
        - value: GS1
          name: GS1
          description: '9'
        - value: GLN
          name: ''
          description: ''
        - value: DVGW
          name: DE, DVGW Service & Consult GmbH
          description: '332'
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
    Zeitraum:
      title: Zeitraum
      type: object
      properties:
        zeiteinheit: &ref_7
          $ref: '#/components/schemas/Zeiteinheit'
          description: nicht in Benutzung
        dauer:
          type: integer
          description: Zeitspanne, Wert
        startdatum:
          type: string
          format: date-time
          description: |-
            Datum aus 
            DTM Z25 Verwendung der Daten ab 
            DTM 163 Verarbeitung, Beginndatum/-zeit
            DTM 155 Rechnungsperiode, Beginndatum
            DTM Z42 vorläufiger Abrechnungszeitraum Beginn
        enddatum:
          type: string
          format: date-time
          description: |-
            Datum aus 
            DTM Z26 Verwendung der Daten bis 
            DTM164 Verarbeitung, Endedatum/-zeit
            DTM 156 Rechnungsperiode, Endedatum
            DTM Z43 vorläufiger Abrechnungszeitraum Ende
        einheit: *ref_7
        ableseZeitraum:
          type: string
          description: |-
            Turnusablesung des NB
            DTM 752
            PI 44113 44140 44142 44043 44168 44169 44060 
        abrechnungsZeitraum:
          type: string
          description: |-
            Termin, zu dem die Netznutzungsabrechnung des NB erfolgt
            DTM Z21
            PI 44112 44139 44142 44002 44013 44014 44035
        zeitraumText:
          type: string
          description: ZeitraumText
          x-apidog-mock: "DTM+Z01:03MQ:Z01'\r\nNachfolgend noch einige Beispiele zur Übermittlung der Kündigungsfrist in der\r\nKommunikation von LF zu LF:\r\nBeispiel 1:\r\nDTM+Z01:30TM:Z01'\r\nDies entspricht der Kündigungsfrist von 30 Tagen zum Monatsende.\r\nBeispiel 2:\r\nDTM+Z01:03MJ:Z01'\r\nDies entspricht der Kündigungsfrist von 3 Monaten zum Jahresende. Somit hat die Kündigung\r\n3 Monate vor dem 31.12. zu erfolgen.\r\nBeispiel 3:\r\nDTM+Z01:01MQ:Z01'\r\nDies entspricht der Kündigungsfrist von 1 Monat zum Quartalsende.\r\nBeispiel 4:\r\nDTM+Z01:01MM:Z01'\r\nDies entspricht der Kündigungsfrist von 1 Monat zum Monatsende.\r\nBeispiel 5:\r\nDTM+Z01:01MT:Z01'\r\nDTM+Z10:201211152300?+00:303'\r\nDies entspricht der Kündigungsfrist von 1 Monat zum 16.11.2012 00:00 Uhr.\r\nBeispiel 6:\r\nDTM+Z01:02WT:Z01'\r\nDTM+Z10:1120:106'\r\nDies entspricht der Kündigungsfrist von 2 Wochen zum 20. eines Monats 00:00 Uhr ab\r\nNovember.\r\nBeispiel 7:\r\nDTM+Z01:14TR:Z01'\r\nDies entspricht einer rollierenden Kündigungsfrist von 14 Tagen in der Zukunft."
        zeitraumId:
          type: integer
          description: |-
            Referenz auf Zeitraum-ID
            RFF Z46
            PI 25001
      x-apidog-orders:
        - zeiteinheit
        - dauer
        - startdatum
        - enddatum
        - einheit
        - ableseZeitraum
        - abrechnungsZeitraum
        - zeitraumText
        - zeitraumId
      required:
        - enddatum
      x-apidog-ignore-properties: []
      x-apidog-folder: ''
    Zeiteinheit:
      type: string
      title: Zeiteinheit
      description: Zeiteinheit
      enum:
        - SEKUNDE
        - MINUTE
        - STUNDE
        - VIERTEL_STUNDE
        - TAG
        - WOCHE
        - MONAT
        - QUARTAL
        - HALBJAHR
        - JAHR
      x-apidog-enum:
        - value: SEKUNDE
          name: ''
          description: ''
        - value: MINUTE
          name: ''
          description: ''
        - value: STUNDE
          name: ''
          description: ''
        - value: VIERTEL_STUNDE
          name: ''
          description: ''
        - value: TAG
          name: Tag
          description: '804'
        - value: WOCHE
          name: Woche
          description: '803'
        - value: MONAT
          name: Monat
          description: '802'
        - value: QUARTAL
          name: ''
          description: ''
        - value: HALBJAHR
          name: ''
          description: ''
        - value: JAHR
          name: ''
          description: ''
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
      x-apidog-ignore-properties: []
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
      x-apidog-ignore-properties: []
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
