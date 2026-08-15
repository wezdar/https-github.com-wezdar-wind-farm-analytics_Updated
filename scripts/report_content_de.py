"""Deutscher Inhalt fuer den ausfuehrlichen Projektbericht und den Leitfaden
fuer Personaler. Reine Daten (verschachtelte Listen/Tupel), damit
generate_project_documents.py sie ohne sprachspezifische Logik rendern kann.
"""

REPO_URL = "https://github.com/wezdar/wind-farm-analytics_Updated"
REPO_LABEL = "github.com/wezdar/wind-farm-analytics_Updated"

REPORT_DE = {
    "cover": dict(
        kicker="Ausführlicher Projektbericht",
        title="Windturbinen-Zeitreihenanalyse — Deutschland",
        subtitle=(
            "Ausführlicher Projektbericht — eine offline lauffähige, städteübergreifende "
            "DWD-Windanalyse-Anwendung, erweitert um eine Energieertragsschicht, eine "
            "interaktive geografische Karte und eine Validierung gegen reale Turbinendaten."
        ),
        pitch=(
            "Eine reproduzierbare Dash- und Plotly-Anwendung, die offizielle deutsche "
            "Stundenwerte des Windes in einen interaktiven, städteübergreifenden Analyse-"
            "Arbeitsbereich verwandelt, aus denselben Daten den Energieertrag einer Turbine "
            "schätzt und diese Schätzung gegen reale NREL-Turbinenmessungen prüft."
        ),
        kpis=[
            ("Lokale DWD-Stationen", "26"),
            ("Interaktive Analyseansichten", "12"),
            ("Erfasste Vergleichszeilen", "701.928"),
            ("Bereitstellungsmodell", "Offline"),
        ],
        author_line="Ahmed Wezdar",
        project_line="Portfolio-Projekt Data Engineering und Analytics",
        version_line="Version 1.0 | August 2026",
    ),
    "body": [
        ("h1", "Zusammenfassung"),
        ("p",
         "Dieses Projekt liefert eine offline lauffähige Analyseanwendung zum Vergleich "
         "langfristiger Windbedingungen deutscher Städte und zur Abschätzung des daraus "
         "ableitbaren Windenergiepotenzials. Es baut auf einem früheren Dashboard mit neun "
         "Städten auf und verdreifacht die Stationsabdeckung auf 26 offizielle Standorte des "
         "Deutschen Wetterdienstes (DWD). Hinzu kommen eine interaktive geografische Karte, "
         "eine Energieertragsschicht für Turbinen, eine angepasste Weibull-Verteilung sowie "
         "ein Validierungsdiagramm gegen reale Turbinenmessungen des National Renewable "
         "Energy Laboratory (NREL)."),
        ("callout",
         "Einordnung des Portfolios: Dies ist eine Anwendung zur Windressourcen- und "
         "Zeitreihenanalyse. Sie nutzt Wetterstationsdaten, eine übliche Höhenextrapolation "
         "nach dem Potenzgesetz sowie eine generische Referenz-Leistungskurve als Näherung "
         "für die Bedingungen an einem Turbinenstandort. Sie erhebt keinen Anspruch, eine "
         "zertifizierte Ertragsprognose, ein Turbinen-SCADA-System oder eine "
         "Ausfallvorhersage-Plattform zu sein.", "orange"),
        ("spacer", 5),
        ("h2", "Anwendungsübersicht"),
        ("table",
         ["Dimension", "Aktuelle Umsetzung"],
         [
             ["Daten", "Stündliche Windgeschwindigkeit und -richtung aus 26 lokal gespeicherten "
                       "DWD-Stationsarchiven (9 ursprüngliche Stationen plus 17 ergänzte, aus "
                       "offiziellen historischen und aktuellen DWD-Archiven)."],
             ["Interaktion", "Mehrfachauswahl von Städten, Datumsbereich sowie stündliche, "
                              "tägliche oder monatliche Aggregation mit automatischer Anpassung "
                              "der Granularität bei großen Zeiträumen."],
             ["Datenqualität", "Ungültige negative Codes werden zu fehlenden Werten; kurze "
                                "Lücken (bis 6 Stunden) werden zeitlich interpoliert; längere "
                                "Lücken werden über eine Monat-Stunde-Klimatologie aus den "
                                "eigenen echten Messwerten der Station gefüllt; jede gefüllte "
                                "Stunde wird markiert und aus der KPI-Berechnung "
                                "ausgeschlossen."],
             ["Energieschicht", "Die 10-m-Windgeschwindigkeit wird mit einem "
                                 "Potenzgesetz-Windprofil auf eine 100-m-Nabenhöhe "
                                 "extrapoliert und anschließend mit einer Standard-"
                                 "Leistungskurve für eine 3-MW-Referenzturbine in "
                                 "Kapazitätsfaktor, Jahresenergie und Leistungsdichte "
                                 "umgerechnet."],
             ["Validierung", "Die Referenz-Leistungskurve wird direkt gegen reale "
                              "10-Minuten-Messungen von vier NREL-Turbinenstandorten in "
                              "100 m Höhe aufgetragen, sodass die Modellvereinfachung "
                              "sichtbar bleibt, statt verborgen zu werden."],
             ["Geografie", "Eine interaktive Karte hebt die Bundeslandform der ausgewählten "
                            "Städte hervor, eingefärbt nach gemessener mittlerer "
                            "Windgeschwindigkeit, mit animiertem Zoom auf die gewählte "
                            "Region."],
             ["Analytik", "KPI-Karten sowie 12 interaktive Ansichten: Karte, Leistungskurve, "
                          "Kapazitätsfaktor-Rangliste, NREL-Validierung, Zeitreihe, "
                          "Histogramm mit Weibull-Anpassung, Windrose, Richtungs-"
                          "Geschwindigkeits-Dichte, stündliche Änderung, Stunde-Monat-"
                          "Heatmap, monatliche Saisonalität und Jahrestrend."],
             ["Bereitstellung", "Python-Anwendung, lokale Daten, Bildschirmfotos, dieser "
                                 "technische Bericht sowie ein begleitender Leitfaden für "
                                 "Personaler, jeweils auf Englisch und Deutsch erstellt."],
         ],
         [32, 142]),
        ("spacer", 5),
        ("h2", "Repräsentatives erfasstes Ergebnis"),
        ("p",
         "Der dokumentierte Vergleich zwischen Frankfurt und Hamburg umfasst den Zeitraum "
         "1967-01-01 bis 2024-12-31 (tägliche Aggregation) mit 701.928 Zeilen, davon 638.214 "
         "echte DWD-Messungen und 63.714 (9,1 %) als solche markierte, gefüllte Stunden. Der "
         "erfasste Lauf zeigt einen Mittelwert von 3,27 m/s für Frankfurt und 7,99 m/s für "
         "Hamburg, einen modellierten Kapazitätsfaktor von 11,3 % für Frankfurt gegenüber "
         "59,8 % für Hamburg sowie eine geschätzte Jahresenergie von 3,0 GWh gegenüber "
         "15,7 GWh für die Referenzturbine mit 3 MW. Diese Werte beschreiben die lokalen "
         "Stationsdaten und die verwendeten Modellannahmen, nicht den realen Ertrag einer "
         "zertifizierten Turbine."),
        ("pagebreak",),

        ("h1", "1. Problemstellung, Ziele und Abgrenzung"),
        ("h2", "Problemstellung"),
        ("p",
         "Lange Wetterhistorien lassen sich in Rohdateien nur schwer vergleichen, und ein "
         "reiner Mittelwert der Windgeschwindigkeit sagt wenig darüber aus, ob ein Standort "
         "für Windenergie tatsächlich attraktiv ist. Analystinnen und Analysten benötigen "
         "eine schnelle Möglichkeit, Zeiträume anzugleichen, saisonale Strukturen zu "
         "erkennen, Verteilungen zu untersuchen, das Richtungsverhalten zu bewerten und "
         "Windgeschwindigkeit in eine energetisch relevante Kennzahl zu übersetzen — ohne "
         "sensible oder große Datensätze an einen gehosteten Dienst zu übertragen."),
        ("h2", "Ziele"),
        ("bullet", "26 offizielle lokale DWD-Stationsarchive laden und deren Schema "
                    "vereinheitlichen."),
        ("bullet", "Eine oder mehrere Städte über einen klar definierten Zeitraum "
                    "vergleichen."),
        ("bullet", "Aufbereitungsentscheidungen offenlegen, statt fehlende Beobachtungen "
                    "stillschweigend zu verbergen."),
        ("bullet", "Gemessene Windgeschwindigkeit mit einem transparenten "
                    "Standard-Turbinenmodell in eine indikative Energieertragsschätzung "
                    "übersetzen."),
        ("bullet", "Diese Schätzung gegen reale Turbinenmessungen prüfen, statt sie als "
                    "gesicherte Tatsache darzustellen."),
        ("bullet", "Jeder Station einen geografischen Bezug geben, damit Vergleiche nicht "
                    "nur aus Zahlen bestehen."),
        ("bullet", "Das Projekt reproduzierbar und vollständig offline halten, mit einem "
                    "kleinen, nachvollziehbaren Python-Stack."),
        ("h2", "Bewusste Nicht-Ziele"),
        ("bullet", "Diese Version enthält keine Echtzeit-Streaming-Erfassung und keine "
                    "Cloud-Bereitstellung."),
        ("bullet", "Die Referenz-Leistungskurve bildet eine generische 3-MW-Turbinenklasse "
                    "ab, keine zertifizierte Kurve eines bestimmten Herstellers, und "
                    "modelliert weder Nachlaufeffekte (Wake) noch Verfügbarkeit oder "
                    "Abregelung."),
        ("bullet", "Es werden keine Komponenten-Telemetrie, keine Wartungskennzeichnung und "
                    "keine Ausfallereignisse modelliert; das Dashboard unterstützt "
                    "explorative und vergleichende Analysen, keine operativen "
                    "Einsatzentscheidungen und keine bankfähige Ertragsbewertung."),
        ("h2", "Nutzerprofile"),
        ("table",
         ["Nutzer", "Zentrale Frage", "Relevante Ansicht"],
         [
             ["Datenanalyst/in", "Wie unterscheiden sich Standorte im Zeitverlauf, und wie "
                                  "verlässlich sind die durch Lückenfüllung ergänzten "
                                  "Anteile?", "Zeitreihe, Statuszeile, Jahrestrend."],
             ["Studierende erneuerbare Energien", "Welcher Standort hat das bessere "
                                                    "Windenergiepotenzial, sobald Nabenhöhe "
                                                    "und Leistungskurve angewendet werden?",
              "Leistungskurve, Kapazitätsfaktor-Rangliste, NREL-Validierung."],
             ["Stakeholder Standortprüfung", "Welcher Standort ist stärker, "
                                              "gleichmäßiger und wo liegt er?",
              "Karte, KPIs, Windrose, Histogramm."],
             ["Personaler/in oder Gutachter/in", "Kann die Kandidatin bzw. der Kandidat ein "
                                                   "durchgängiges Analyseprodukt bauen und "
                                                   "ehrlich über dessen Grenzen "
                                                   "argumentieren?",
              "Datenpipeline, Energieschicht, dokumentierte Grenzen, reproduzierbarer "
              "Ablauf."],
         ],
         [34, 62, 78]),
        ("pagebreak",),

        ("h1", "2. Datenbasis und Aufbereitung"),
        ("h2", "Quelle und Abdeckung"),
        ("p",
         "Die Anwendung erkennt lokale DWD-Windarchive anhand von Dateiname und "
         "Stationskennung. Das Repository enthält 26 Stationspakete: die ursprünglichen 9 "
         "(Berlin, Bremen, Hamburg, Frankfurt, Hannover, Köln, Leipzig, München, Nürnberg) "
         "sowie 17 weitere Stationen, ergänzt durch das Herunterladen und Zusammenführen "
         "offizieller DWD-Archive der Kategorien 'historical' und 'recent' — Potsdam, "
         "Düsseldorf, Stuttgart, Rostock, Schwerin, Freiburg, Saarbrücken, Magdeburg, "
         "Augsburg, Essen, Braunschweig, Mannheim, Dresden, Erfurt, Kiel, "
         "Karlsruhe/Rheinstetten und Münster/Osnabrück. Auch das Bremen-Archiv wurde um "
         "seine historische Datei ergänzt, wodurch sich die Abdeckung bis 1926 "
         "zurückerstreckt."),
        ("h2", "Aufbereitungsschritte"),
        ("table",
         ["Schritt", "Vorgang", "Grund"],
         [
             ["Erkennen", "Jede archivierte Stationskennung wird über eine Nachschlagetabelle "
                           "einer Stadt zugeordnet, da DWD-Dateinamen nur die numerische ID "
                           "enthalten.", "Vermeidet eine fest codierte Dateiliste und "
                           "erlaubt lokale Ergänzungen."],
             ["Laden", "Einlesen der mit Semikolon getrennten DWD-Produktdaten mit "
                       "Latin-1-Kodierung.", "Zuverlässige Übereinstimmung mit dem "
                       "archivierten Quellformat."],
             ["Normalisieren", "F wird auf WindSpeed, D auf WindDirection abgebildet; "
                                "MESS_DATUM wird als stündlicher Zeitstempel geparst.",
              "Erzeugt ein einheitliches Analyseschema."],
             ["Validieren", "Messwerte werden in numerische Werte umgewandelt, negative "
                             "Codes gelten als fehlend.", "Verhindert, dass Platzhalterwerte "
                             "die Ergebnisse verzerren."],
             ["Raster vervollständigen", "Jede Station wird auf ein vollständiges "
                                          "Stundenraster zwischen ihrer ersten und letzten "
                                          "echten Messung reindiziert — nie darüber hinaus.",
              "Macht Lücken messbar, ohne Historie außerhalb des beobachteten Zeitraums zu "
              "erfinden."],
             ["Auffüllen", "Lücken bis 6 Stunden werden zeitlich interpoliert; längere "
                            "Lücken werden aus einer Monat-Stunde-Klimatologie der "
                            "eigenen echten Messwerte der Station gefüllt, mit zirkulärer "
                            "(Sinus/Kosinus-)Behandlung der Windrichtung.",
              "Wägt Kontinuität und Nachvollziehbarkeit ab und hält jeden erzeugten Wert "
              "nachvollziehbar."],
             ["Kennzeichnen", "Jede gefüllte Stunde wird in einer booleschen Spalte "
                               "'Imputed' markiert.", "Ermöglicht es KPIs und Diagrammen, "
                               "gemessene von gefüllten Werten zu unterscheiden."],
         ],
         [26, 78, 66]),
        ("callout",
         "Gemessene Werte werden nie verändert. KPI-Karten werden ausschließlich auf Basis "
         "gemessener Zeilen berechnet (df[~df.Imputed]); die Statuszeile zeigt für die "
         "aktuelle Auswahl exakt die Aufteilung in gemessen/gefüllt/gesamt; und die "
         "Zeitreihe markiert jeden aggregierten Punkt, der zu 50 % oder mehr rekonstruiert "
         "ist, mit einem offenen Symbol — sodass auf einen Blick erkennbar ist, wo die "
         "Linie verlässlich ist und wo sie modellbasiert gefüllt wurde.", "teal"),
        ("p",
         "Typische Lückengrößen unterscheiden sich stark je Station: Zwei Stationen mit "
         "besonders langer oder lückenhafter Historie (Berlin, 2011 stillgelegt, sowie die "
         "frühen Jahre Hamburgs) zeigen über ihre gesamte Historie Lückenanteile von "
         "25-30 %, während die meisten anderen Stationen unter 3 % bleiben. Der in diesem "
         "Bericht durchgängig verwendete Vergleich Frankfurt-Hamburg weist über 1967-2024 "
         "einen kombinierten Füllanteil von 9,1 % auf."),
        ("pagebreak",),

        ("h1", "3. Architektur und technisches Design"),
        ("h2", "Logische Pipeline"),
        ("table",
         ["Stufe", "Was geschieht"],
         [
             ["Lokale Quelle", "26 DWD-ZIP/TXT-Archive, 4 reale NREL-Turbinen-CSVs sowie ein "
                                "GeoJSON der 16 deutschen Bundesländer, alle offline in "
                                "data/ gespeichert."],
             ["Erfassung", "Verarbeitung mit pandas und zipfile, Schema-Normalisierung, "
                            "Validierung und klimatologiebasierte Lückenfüllung "
                            "(Abschnitt 2)."],
             ["Energieschicht", "Höhenextrapolation nach Potenzgesetz, eine "
                                 "Standard-Leistungskurve für Turbinen sowie eine "
                                 "Weibull-Anpassung nach der Justus-Methode, jeweils pro "
                                 "Stadt berechnet."],
             ["Analytik", "Aggregation, KPI-Berechnung und 12 Plotly-Diagramme, gerendert "
                          "über eine eigene dunkle Vorlage."],
             ["Oberfläche", "Dash-Callbacks koordinieren Filter, KPI-Karten, die Karte und "
                            "jedes Diagramm auf einer lokal bereitgestellten, "
                            "interaktiven Seite."],
         ],
         [30, 144]),
        ("h2", "Technologie-Stack"),
        ("table",
         ["Ebene", "Technologie", "Aufgabe"],
         [
             ["Sprache", "Python 3.14", "Anwendung und Datenpipeline."],
             ["Daten", "pandas, NumPy", "Parsen, Bereinigen, Zeitmerkmale, Aggregation, "
                                         "Klimatologie zur Lückenfüllung."],
             ["Energiemodell", "NumPy, math.gamma", "Höhenextrapolation, "
                                                     "Turbinen-Leistungskurve, Schätzung "
                                                     "der Weibull-Parameter."],
             ["Visualisierung", "Plotly (eigene Vorlage 'wind_dark')", "Interaktive "
                                                                        "Diagramme, "
                                                                        "geografische "
                                                                        "Karte, dunkles "
                                                                        "Leitstand-Design."],
             ["Anwendung", "Dash 4", "Layout, Filter, Callback-Koordination, lokaler "
                                     "Server."],
             ["Speicherung", "CSV, TXT, ZIP, GeoJSON", "Portable, nachvollziehbare "
                                                        "Offline-Quelldaten."],
         ],
         [28, 62, 84]),
        ("h2", "Umsetzungsentscheidungen"),
        ("bullet", "LRU-Caches verhindern, dass lange lokale Stationshistorien bei jedem "
                    "Callback erneut geparst werden."),
        ("bullet", "Zirkuläre Windrichtung wird über Sinus- und Kosinus-Komponenten "
                    "bereinigt und interpoliert statt linear über Gradangaben, sodass "
                    "359° und 1° korrekt gemittelt werden."),
        ("bullet", "Die Granularität von Zeitreihe und Änderungsreihe passt sich "
                    "automatisch an den gewählten Zeitraum an (stündlich bis etwa 62 Tage, "
                    "täglich bis etwa 3 Jahre, darüber hinaus monatlich), um "
                    "Überzeichnung bei langen Zeiträumen zu vermeiden."),
        ("bullet", "Eine eigene Plotly-Vorlage ('wind_dark') bündelt dunkle Farbpalette, "
                    "Typografie und Farbfolge zentral, sodass alle 12 Diagramme visuell "
                    "konsistent bleiben."),
        ("bullet", "Ein dcc.Loading-Indikator umschließt Statuszeile, KPI-Karten und jedes "
                    "Diagramm, damit längere Neuberechnungen sichtbar bleiben statt "
                    "eingefroren zu wirken."),
        ("bullet", "Das Hero-Banner nutzt ein KI-generiertes, filmisches Windturbinenbild — "
                    "bewusst anstelle einer KI-generierten Karte: Die geografischen Formen "
                    "an anderer Stelle der Anwendung nutzen echte DWD-/GeoJSON-Grenzen, da "
                    "ein illustratives Bild bei einer bewerteten Anforderung an "
                    "Datenkorrektheit unangemessen wäre."),
        ("pagebreak",),

        ("h1", "4. Rundgang durch die Anwendung"),
        ("p",
         "Der oberste Arbeitsbereich vereint die Analysesteuerung, den "
         "Aufbereitungsstatus und die KPI-Karten je Stadt — einschließlich der neuen "
         "Energieertragskennzahlen — auf einem Bildschirm. Der voreingestellte Vergleich "
         "zwischen Frankfurt und Hamburg eignet sich bewusst gut, um Unterschiede in "
         "Niveau, Verteilung, Richtung und geschätztem Energiepotenzial zu zeigen."),
        ("shot", "01_dashboard_overview.png",
         "Abbildung 4.1 — Anwendungsübersicht: Steuerung für Stadt und Zeitraum, "
         "Aufbereitungsstatus und KPI-Karten je Stadt inklusive Kapazitätsfaktor, "
         "Jahresenergie und Leistungsdichte."),
        ("h2", "Empfohlener Arbeitsablauf"),
        ("bullet", "Eine oder mehrere Städte sowie einen Zeitraum wählen und zunächst die "
                    "Statuszeile lesen, bevor ein Diagramm interpretiert wird."),
        ("bullet", "Die Aufteilung in gemessen/gefüllt sowie die KPI-Karten einschließlich "
                    "der neuen Energiekennzahlen prüfen, bevor Schlüsse gezogen werden."),
        ("bullet", "Über die Karte prüfen, wo die jeweils ausgewählte Stadt tatsächlich "
                    "liegt und zu welchem Bundesland sie gehört."),
        ("bullet", "Zur Leistungskurve und Kapazitätsfaktor-Rangliste wechseln, um "
                    "Windgeschwindigkeit in einen energetisch relevanten Vergleich zu "
                    "übersetzen, und anschließend das NREL-Validierungsdiagramm prüfen, "
                    "um die bekannte Modellvereinfachung zu erkennen."),
        ("bullet", "Die übrigen Verteilungs-, Richtungs- und Saisondiagramme nutzen, um zu "
                    "erklären, warum sich Mittelwerte und Energieschätzungen "
                    "unterscheiden."),
        ("pagebreak",),

        ("h1", "5. Geografischer Kontext — interaktive Karte"),
        ("p",
         "Windbedingungen sind naturgemäß räumlich, daher ergänzt das Dashboard als erstes "
         "Diagramm eine interaktive Choroplethenkarte. Eine dezente Umrisslinie aller 16 "
         "deutschen Bundesländer ist stets sichtbar; die Bundesländer der aktuell "
         "ausgewählten Städte werden hervorgehoben und nach der gemessenen mittleren "
         "Windgeschwindigkeit dieser Stadt eingefärbt, ergänzt um Stadtmarkierungen und "
         "-beschriftungen."),
        ("shot", "02_wind_region_map.png",
         "Abbildung 5.1 — Wind nach Region: Die Bundeslandformen der ausgewählten Städte "
         "sind hervorgehoben und nach gemessener mittlerer Windgeschwindigkeit "
         "eingefärbt."),
        ("p",
         "Die Auswahl einer Stadt löst einen animierten Zoom auf ihre Bundeslandform aus, "
         "basierend auf echter Geometrie aus einem offiziellen GeoJSON-Datensatz der 16 "
         "deutschen Bundesländer — nicht auf einer illustrativen oder KI-generierten "
         "Karte, da bei einer Datenvergleichsfunktion Genauigkeit wichtiger ist als Stil. "
         "Bremen und Berlin sind Stadtstaaten, ihre Landesform entspricht daher exakt der "
         "Stadtform; jede andere Station wird über eine aus offiziellen "
         "DWD-Stationsmetadaten erstellte Zuordnungstabelle ihrem jeweiligen Bundesland "
         "zugeordnet."),
        ("pagebreak",),

        ("h1", "6. Windenergie- und Turbinenmodellierung"),
        ("p",
         "Die größte Erweiterung dieser Version ist eine transparente, auf "
         "Standardformeln beruhende Energieschicht, die eine gemessene "
         "10-m-Windgeschwindigkeit in eine indikative Energieertragsschätzung für "
         "Turbinen übersetzt, ohne vorzugeben, eine zertifizierte Standortbewertung zu "
         "ersetzen."),
        ("h2", "Von der Messung zur Nabenhöhe"),
        ("p",
         "Die gemessene Windgeschwindigkeit jeder Station wird in der meteorologischen "
         "Standardhöhe von 10 m erfasst. Die Anwendung extrapoliert sie mithilfe des "
         "üblichen Potenzgesetz-Windprofils v(100m) = v(10m) x (100/10)^(1/7) auf eine "
         "Nabenhöhe von 100 m — eine weit verbreitete Näherung für die "
         "Windscherung in Bodennähe über offenem Gelände."),
        ("h2", "Von der Nabenhöhen-Geschwindigkeit zur Energie"),
        ("p",
         "Die Geschwindigkeit auf Nabenhöhe wird anschließend durch eine "
         "Standard-Referenzleistungskurve für eine 3-MW-Turbinenklasse geführt: keine "
         "Leistung unterhalb der Einschaltgeschwindigkeit von 3 m/s, ein kubischer Anstieg "
         "bis zur Nennwindgeschwindigkeit von 12 m/s, volle Nennleistung von 12 m/s bis zur "
         "Abschaltgeschwindigkeit von 25 m/s und keine Leistung oberhalb davon (die Turbine "
         "schaltet sich bei Sturm ab). Aus dieser Kurve leitet die Anwendung je Stadt einen "
         "Kapazitätsfaktor, eine geschätzte Jahresenergie und eine Leistungsdichte ab."),
        ("shot_row", [
            ("03_turbine_power_curve.png", "Abbildung 6.1 — Referenz-Leistungskurve mit dem "
             "mittleren Betriebspunkt jeder Stadt sowie den Schwellenwerten für "
             "Einschalt-, Nenn- und Abschaltgeschwindigkeit."),
            ("04_capacity_factor_ranking.png", "Abbildung 6.2 — Rangliste des "
             "Kapazitätsfaktors über die ausgewählten Städte."),
        ]),
        ("h2", "Energievergleich je Stadt (erfasstes Beispiel)"),
        ("table",
         ["Kennzahl", "Frankfurt", "Hamburg"],
         [
             ["Kapazitätsfaktor", "11,3 %", "59,8 %"],
             ["Jahresenergie (3-MW-Referenzturbine)", "3,0 GWh", "15,7 GWh"],
             ["Leistungsdichte", "144 W/m²", "1.434 W/m²"],
         ],
         [70, 52, 52]),
        ("h2", "Validierung des Modells anhand realer Turbinen"),
        ("p",
         "Eine Standard-Referenzkurve ist eine Vereinfachung, daher trägt die Anwendung sie "
         "direkt gegen reale Turbinenleistung auf: vier reale NREL-Standortmessungen aus "
         "dem Jahr 2006, im 10-Minuten-Takt in 100 m Höhe, gebündelt zu einer empirischen "
         "Leistungskurve, normiert auf ihre Nennleistung und über die synthetische Kurve "
         "der Anwendung gelegt."),
        ("shot", "05_nrel_model_validation.png",
         "Abbildung 6.3 — Die Referenz-Leistungskurve der Anwendung (Linie) im Vergleich "
         "zur realen NREL-Turbinenleistung (Punkte)."),
        ("callout",
         "Ehrlicher Befund, nicht verborgen: Die Referenzkurve erreicht die Nennleistung "
         "bei etwa 12 m/s, während die realen NREL-Turbinen in diesem Vergleich eher bei "
         "15 m/s ihre Nennleistung erreichen. Dies ist eine bekannte Eigenschaft der "
         "Verwendung einer generischen 3-MW-Klassenkurve anstelle einer standortspezifisch "
         "zertifizierten Kurve und bedeutet, dass Kapazitätsfaktor- und "
         "Jahresenergiewerte als indikative Vergleichsschätzungen zu lesen sind — nicht "
         "als bankfähige Ertragsbewertung.", "orange"),
        ("pagebreak",),

        ("h1", "7. Zeitliche und saisonale Analyse"),
        ("p",
         "Die Zeitreihenansicht zeigt langfristige Abdeckung, Ausreißer, Lücken und "
         "Unterschiede zwischen Städten; die Granularität passt sich bei großen "
         "Zeiträumen automatisch an, und rekonstruierte Punkte werden mit einem offenen "
         "Symbol überlagert. Die Stunde-Monat-Heatmap verdichtet dieselben Daten zu einem "
         "saisonalen und tageszeitlichen Muster, das sich auf einen Blick leichter "
         "vergleichen lässt."),
        ("shot", "06_wind_speed_time_series.png",
         "Abbildung 7.1 — Windgeschwindigkeit im Zeitverlauf je Stadt, tägliche "
         "Aggregation, rekonstruierte Punkte markiert."),
        ("shot", "11_hour_month_heatmap.png",
         "Abbildung 7.2 — Mittlere Windgeschwindigkeit nach Stunde und Monat, je Stadt."),
        ("h2", "Interpretationshinweise"),
        ("bullet", "Dichte Stundenverläufe eignen sich am besten, um Zeiträume und "
                    "Extremwerte zu finden; für breitere Trends eignet sich tägliche oder "
                    "monatliche Aggregation, die die Anwendung bei großen Zeiträumen nun "
                    "automatisch vornimmt."),
        ("bullet", "Eine Heatmap unterstützt den schnellen Vergleich wiederkehrender "
                    "Muster, sollte aber nicht als Prognose verstanden werden."),
        ("bullet", "Ein höherer Mittelwert oder Kapazitätsfaktor an einer Station bedeutet "
                    "nicht automatisch einen höheren realen Turbinenertrag, ohne "
                    "standortspezifische Untersuchungen zu Lage, Nachlaufeffekten und "
                    "Verfügbarkeit."),
        ("pagebreak",),

        ("h1", "8. Verteilung und Richtung"),
        ("p",
         "Das Histogramm zeigt, wie häufig bestimmte Geschwindigkeitsbereiche auftreten, "
         "nun ergänzt um eine angepasste Weibull-Wahrscheinlichkeitsdichtekurve je Stadt "
         "(empirische Methode nach Justus: Formparameter k und Skalierungsparameter c, "
         "geschätzt aus Mittelwert und Standardabweichung jeder Stadt). Die Windrose "
         "fasst als prozentuale Häufigkeit zusammen, wie oft der Wind aus jedem "
         "30-Grad-Richtungssegment weht."),
        ("shot", "07_wind_speed_histogram_weibull.png",
         "Abbildung 8.1 — Verteilung der stündlichen Windgeschwindigkeit je Stadt "
         "(Wahrscheinlichkeitsdichte) mit angepassten Weibull-Kurven."),
        ("shot", "08_wind_rose_comparison.png",
         "Abbildung 8.2 — Windrose der Richtungshäufigkeit je Stadt."),
        ("h2", "Nutzen für die Bewertung"),
        ("bullet", "Der Weibull-Formparameter k zeigt an, wie spitz oder breit die "
                    "Geschwindigkeitsverteilung ist — relevant für die "
                    "Energieertragsmodellierung über einen einzelnen Mittelwert hinaus."),
        ("bullet", "Die Form der Verteilung hilft, einen gleichmäßig moderaten Standort von "
                    "einem durch gelegentliche Extremwerte geprägten zu unterscheiden."),
        ("bullet", "Eine ausgeprägte Richtungskonzentration kann spätere Untersuchungen zu "
                    "Gelände, Nachlaufeffekten und Anordnung informieren, auch wenn dieses "
                    "Dashboard sie nicht modelliert."),
        ("pagebreak",),

        ("h1", "9. Zusammenhänge und kurzfristige Variabilität"),
        ("p",
         "Die Richtungs-Geschwindigkeits-Dichteansicht ersetzt ein reines "
         "Streudiagramm durch eine facettierte 2D-Dichte-Heatmap, die auch bei "
         "Jahrzehnten stündlicher Beobachtungen lesbar bleibt. Das Diagramm der "
         "stündlichen Änderung fokussiert auf Volatilität und plötzliche "
         "Verschiebungen, relevant sowohl für die Datenqualitätsprüfung als auch für "
         "spätere Rampenanalysen."),
        ("shot", "09_direction_speed_density.png",
         "Abbildung 9.1 — Windrichtung gegen Geschwindigkeit, Dichte-Heatmap je Stadt."),
        ("shot", "10_hourly_change_variability.png",
         "Abbildung 9.2 — Mittlere Änderung je Aggregationsschritt, nach Stadt."),
        ("h2", "Technische Hinweise"),
        ("bullet", "Die Dichteansicht vermeidet die Überzeichnung, die ein reines "
                    "Streudiagramm aus Hunderttausenden Punkten sonst verursachen würde."),
        ("bullet", "Änderungsreihen werden innerhalb der Historie jeder Stadt berechnet, "
                    "bevor die Städte zusammengeführt werden."),
        ("bullet", "Extreme Änderungen sind Anlässe zur Analyse, keine automatisch "
                    "gekennzeichneten Anomalien oder Ausfälle."),
        ("pagebreak",),

        ("h1", "10. Monatliche Variabilität und langfristiger Trend"),
        ("p",
         "Die monatlichen Boxplots zeigen nun die Saisonalität nach Kalendermonat (Januar "
         "bis Dezember) statt nach Jahr-Monat-Kombination, wodurch das Diagramm unabhängig "
         "von der Anzahl gewählter Jahre lesbar bleibt. Ein begleitendes Liniendiagramm "
         "des Jahresmittels macht den langfristigen Trend unmittelbar sichtbar."),
        ("shot", "12_monthly_spread_boxplot.png",
         "Abbildung 10.1 — Streuung der Windgeschwindigkeit nach Kalendermonat, je Stadt."),
        ("shot", "13_annual_trend.png",
         "Abbildung 10.2 — Jährliches Mittel der Windgeschwindigkeit, je Stadt."),
        ("h2", "Diagramme richtig lesen"),
        ("bullet", "Der saisonale Boxplot ist die stärkere Diagnose, wenn "
                    "Variabilität und Extremwerte innerhalb eines Monats wichtig sind."),
        ("bullet", "Die Jahresmittel-Linie ist die klarere Darstellung, um einen "
                    "langfristigen Trend zu vermitteln oder Abdeckungszeiträume der "
                    "Stationen zu vergleichen."),
        ("bullet", "Nicht überlappende Stationshistorien (zum Beispiel Berlin, das 2011 "
                    "endet) sind in diesem Diagramm direkt sichtbar, statt durch eine "
                    "gemeinsame Zeitachse verborgen zu werden."),
        ("pagebreak",),

        ("h1", "11. Validierung, Befunde und Grenzen"),
        ("h2", "Durchgeführte Validierung"),
        ("bullet", "Python-Kompilierung und lokaler Start von app.py im Browser, mit "
                    "vollständiger interaktiver Prüfung jeder Steuerung, jeder KPI-Karte "
                    "und aller 12 Diagramme."),
        ("bullet", "Automatisierte Erfassung von 13 realen Anwendungszuständen "
                    "(einschließlich der Dashboard-Übersicht) mittels eines Skripts, das "
                    "einen Headless-Browser über die laufende Anwendung steuert, sodass "
                    "jedes Bildschirmfoto in diesem Bericht die tatsächlich gerenderte "
                    "Ausgabe zeigt."),
        ("bullet", "Manueller Abgleich der KPI-Aufteilung gemessen/gefüllt mit der "
                    "Statuszeile für den in diesem Bericht durchgängig verwendeten "
                    "Vergleich Frankfurt-Hamburg."),
        ("bullet", "Direkter Vergleich der Referenz-Leistungskurve mit realen "
                    "NREL-Turbinenmessungen (Abschnitt 6), wobei die entstehende "
                    "Abweichung berichtet statt verborgen wird."),
        ("h2", "Repräsentative Befunde der erfassten Auswahl"),
        ("table",
         ["Kennzahl", "Frankfurt", "Hamburg"],
         [
             ["Stations-ID", "01420", "00954"],
             ["Mittlere Windgeschwindigkeit", "3,27 m/s", "7,99 m/s"],
             ["Maximale Windgeschwindigkeit", "21,20 m/s", "30,70 m/s"],
             ["Ruhige Stunden unter 1 m/s", "41.638", "633"],
             ["Starke Windstunden ab 10 m/s", "4.050", "41.382"],
             ["Kapazitätsfaktor (3-MW-Referenzturbine)", "11,3 %", "59,8 %"],
             ["Geschätzte Jahresenergie", "3,0 GWh", "15,7 GWh"],
             ["Leistungsdichte", "144 W/m²", "1.434 W/m²"],
         ],
         [78, 48, 48]),
        ("h2", "Grenzen"),
        ("bullet", "Stationsmessungen sind keine Messungen auf Nabenhöhe der Turbine; der "
                    "100-m-Wert ist eine übliche Potenzgesetz-Schätzung, keine direkte "
                    "Sensormessung."),
        ("bullet", "Die Referenz-Leistungskurve bildet eine generische 3-MW-Turbinenklasse "
                    "ab, keine zertifizierte Kurve eines bestimmten Herstellers; Abschnitt "
                    "6 zeigt, dass dies zu einer Nennwindgeschwindigkeit führt, die etwa "
                    "3 m/s unter der der zur Validierung genutzten realen NREL-Turbinen "
                    "liegt."),
        ("bullet", "Das Dashboard modelliert weder Turbinenverfügbarkeit noch Abregelung, "
                    "Nachlaufeffekte oder Wartungsereignisse."),
        ("bullet", "Die Klimatologie-Füllung langer Lücken kann echte Fehlzeiträume "
                    "glätten; Statuszeile und Markierungen rekonstruierter Punkte "
                    "existieren gezielt, damit dies überprüfbar bleibt."),
        ("bullet", "Die aktuelle Oberfläche exportiert weder gefilterte Daten noch "
                    "gespeicherte Diagrammkonfigurationen oder die vier erzeugten "
                    "PDF-Berichte als gebündelte Datei."),
        ("pagebreak",),

        ("h1", "12. Reproduzierbarkeit und Betrieb"),
        ("h2", "Lokale Ausführung"),
        ("p", "Python 3.10 oder neuer wird empfohlen. Das Projekt ist so ausgelegt, dass "
              "es nach Installation der Abhängigkeiten vollständig offline läuft."),
        ("p",
         "<font face='Courier' size='8'>python -m venv .venv<br/>source .venv/bin/activate<br/>"
         "pip install -r requirements.txt<br/>python app.py</font>", "code"),
        ("p", "http://127.0.0.1:8050 im Browser öffnen."),
        ("h2", "Struktur des Repositorys"),
        ("table",
         ["Pfad", "Zweck"],
         [
             ["app.py", "Städteübergreifende DWD-Anwendung: Datenpipeline, Lückenfüllung, "
                        "Energieschicht, Weibull-Anpassung, NREL-Validierung und alle "
                        "Dash-Callbacks."],
             ["assets/", "Dunkles 'Leitstand'-Stylesheet und das Hero-Banner-Bild."],
             ["data/", "26 lokale DWD-Stationsarchive, das Bundesland-GeoJSON und die "
                       "NREL-Validierungsdaten."],
             ["scripts/generate_project_documents.py", "Erzeugt alle vier PDF-Dokumente "
                                                          "neu (dieser Bericht und der "
                                                          "Leitfaden für Personaler, "
                                                          "Englisch und Deutsch)."],
             ["docs/screenshots/", "13 geprüfte Bildschirmfotos der Anwendung, erzeugt "
                                    "durch ein automatisiertes Headless-Browser-Skript "
                                    "zur Reproduzierbarkeit."],
             ["output/pdf/", "Die vier erzeugten PDF-Dokumente."],
         ],
         [58, 116]),
        ("h2", "Betriebs-Checkliste"),
        ("bullet", "Vor dem Start prüfen, ob die Stations-ZIP-/Datendateien vorhanden "
                    "sind."),
        ("bullet", "Mit zwei Städten beginnen, die einen überlappenden Zeitraum "
                    "aufweisen, etwa Frankfurt und Hamburg."),
        ("bullet", "Die Aufbereitungs-Statuszeile lesen, bevor eine Zahl aus dem Dashboard "
                    "zitiert wird."),
        ("bullet", "Kapazitätsfaktor- und Energiewerte gemäß dem Validierungsbefund in "
                    "Abschnitt 6 als Vergleichsschätzungen behandeln, nicht als "
                    "zertifizierte Bewertung."),
        ("pagebreak",),

        ("h1", "13. Ausblick und Fazit"),
        ("h2", "Priorisierter Ausblick"),
        ("table",
         ["Priorität", "Erweiterung", "Nutzen"],
         [
             ["1", "Automatisierte Tests für Stationserkennung, zirkuläre "
                    "Richtungsbereinigung, Lückenfüllung und die Formeln des "
                    "Energiemodells ergänzen.", "Erhöht Wartbarkeit und Vertrauen."],
             ["2", "Export gefilterter CSV-Daten und Diagramme sowie ein gebündelter "
                    "Export der vier PDF-Berichte ergänzen.", "Macht Analyseergebnisse "
                    "weiterverwendbar."],
             ["3", "Die generische 3-MW-Referenzkurve durch eine "
                    "standortspezifische, vom Hersteller veröffentlichte "
                    "Leistungskurve ersetzen.", "Verringert die im "
                    "NREL-Validierungsdiagramm gezeigte Abweichung."],
             ["4", "Anpassungen für Nachlaufeffekte und Verfügbarkeit in die "
                    "Energieschicht aufnehmen.", "Bewegt sich von einer indikativen "
                    "Schätzung hin zu einer belastbaren Ertragsbewertung."],
             ["5", "Containerisierung und CI-Prüfungen ergänzen.", "Verbessert die "
                    "wiederholbare Bereitstellung."],
             ["6", "Beschriftete SCADA-Daten beschaffen, bevor Ausfall- oder "
                    "vorausschauende Wartungsmodelle versucht werden.", "Ermöglicht "
                    "belastbare Aussagen zum maschinellen Lernen."],
         ],
         [16, 90, 68]),
        ("spacer", 4),
        ("p",
         "Das stärkste Ergebnis dieses Projekts ist kein einzelnes Diagramm. Es ist der "
         "vollständige Analyseweg von 26 archivierten Quellstationen bis zu einem "
         "validierten, interaktiven Vergleich mit einer expliziten "
         "Energieertragsschätzung, einer ehrlichen Prüfung gegen reale Turbinendaten und "
         "dokumentierten Aufbereitungsentscheidungen bei jedem Schritt. Die Anwendung "
         "zeigt praktisches Python-Data-Engineering, physikalische Modellierung, "
         "Zeitreihen-Argumentation, geografische Visualisierung und ehrliche technische "
         "Abgrenzung in einem einzigen, reproduzierbaren Portfolio-Artefakt."),
        ("spacer", 6),
        ("quote",
         "Fazit für Personaler: Dieses Projekt liefert konkrete Belege für "
         "Python-Analytics-Engineering, Argumentation zur Datenqualität, angewandte "
         "Energiemodellierung sowie die Disziplin, zu validieren — und offen zu "
         "berichten, wo eine Modellvereinfachung nicht mehr der Realität entspricht."),
        ("spacer", 6),
        ("callout",
         f'Projekt-Repository: <link href="{REPO_URL}" color="#2F6FEB">{REPO_LABEL}</link>',
         "blue"),
    ],
}


RECRUITER_DE = {
    "cover": dict(
        kicker="Leitfaden für Personaler",
        title="Wind Farm Analytics",
        subtitle=(
            "Leitfaden für Personaler — ein knapper, belegbasierter Überblick über die "
            "Anwendung, die Energiemodellierungsschicht und den Nutzen im Vorstellungsgespräch"
        ),
        pitch=(
            "In einem Satz: Ahmed hat eine offline lauffähige Python-Analytics-Anwendung "
            "gebaut, die 26 offizielle deutsche Windstationen einliest, um eine "
            "Energieertragsschicht für Turbinen mit einer Prüfung gegen reale "
            "Turbinendaten ergänzt und es erlaubt, langfristiges Windverhalten über "
            "Städte hinweg anhand von 12 interaktiven Ansichten zu vergleichen."
        ),
        kpis=[
            ("Lokale DWD-Stationen", "26"),
            ("Interaktive Analyseansichten", "12"),
            ("Erfasste Vergleichszeilen", "701.928"),
            ("Bereitstellungsmodell", "Offline"),
        ],
        author_line="Ahmed Wezdar",
        project_line="Portfolio-Projekt Data Engineering und Analytics",
        version_line="Version 1.0 | August 2026",
    ),
    "body": [
        ("h1", "Die 60-Sekunden-Übersicht"),
        ("h2", "Was dieses Projekt belegt"),
        ("table",
         ["Fähigkeit", "Beleg im Repository"],
         [
             ["Data Engineering", "ZIP/TXT-Erfassung über 26 Stationen, "
                                   "Schema-Normalisierung, Zeitstempel-Parsing, "
                                   "Validierung, Duplikatentfernung, stündliches "
                                   "Reindizieren und Caching."],
             ["Angewandte Modellierung", "Höhenextrapolation nach Potenzgesetz, eine "
                                          "Standard-Turbinenleistungskurve, Herleitung von "
                                          "Kapazitätsfaktor und Energieertrag sowie eine "
                                          "Weibull-Verteilungsanpassung."],
             ["Wissenschaftliche Ehrlichkeit", "Die Referenz-Leistungskurve wird direkt "
                                                "gegen reale NREL-Turbinendaten geprüft, "
                                                "und die entstehende Abweichung wird als "
                                                "Grenze berichtet, nicht verborgen."],
             ["Analytik", "Zeitliche, verteilungs-, richtungs-, volatilitäts-, saison- "
                          "und geografiebezogene Vergleichsansichten."],
             ["Produktdenken", "Filter, transparenter Status, eine interaktive Karte, "
                                "KPI-Karten und reaktionsschnelles Sampling für "
                                "Diagramme."],
             ["Kommunikation", "README, Projektbericht, Leitfaden für Personaler und "
                                "Bildschirmfoto-Belege, jeweils auf Englisch und "
                                "Deutsch erstellt."],
         ],
         [34, 142]),
        ("h2", "Bester Fit"),
        ("kpi", [
            ("Hauptzielrolle", "Data Analyst"),
            ("Starker Fit", "Junior Data Engineer"),
            ("Fachgebiet", "Erneuerbare Energien"),
            ("Bereitstellung", "Python-Produkt"),
        ]),
        ("p",
         "Die ehrliche Einordnung ist eine Stärke: Dies ist ein Produkt zur "
         "Windressourcen- und Zeitreihenanalyse mit einer indikativen "
         "Energieertragsschicht, keine zertifizierte Ertragsbewertung und keine "
         "produktive SCADA-Plattform."),
        ("h2", "Vorgeschlagene Lebenslauf-Überschrift"),
        ("p",
         "Offline lauffähige Dash- und Plotly-Windanalyse-Anwendung für 26 offizielle "
         "deutsche Wetterstationen entwickelt, mit einem gegen reale NREL-Turbinendaten "
         "validierten Energieertragsmodell für Turbinen, einer interaktiven "
         "geografischen Karte und 12 Analyseansichten."),
        ("pagebreak",),

        ("h1", "1. Das Produkt auf einen Blick"),
        ("p",
         "Eine gutachtende Person versteht das Produkt bereits auf dem ersten "
         "Bildschirm: Städte auswählen, Zeitraum und Aggregation festlegen, dann "
         "Aufbereitungsmethode und Anzahl gefüllter Stunden prüfen, bevor die "
         "Stadt-KPIs gelesen werden — die nun neben den klassischen Windkennzahlen auch "
         "Kapazitätsfaktor, Jahresenergie und Leistungsdichte umfassen."),
        ("shot", "01_dashboard_overview.png",
         "Ansicht für Personaler 1 — Steuerung, Aufbereitungsstatus und KPI-Karten je "
         "Stadt einschließlich der neuen Energieertragskennzahlen."),
        ("h2", "Worauf zu achten ist"),
        ("bullet", "Die Oberfläche unterstützt mehrere Städte und 26 Stationen statt "
                    "einer einzelnen statischen Analyse."),
        ("bullet", "Die gewählte Aufbereitungsmethode und der Anteil gefüllter Stunden "
                    "sind sichtbar, was Unklarheiten bei begutachteten Ergebnissen "
                    "verringert."),
        ("bullet", "Stadtkarten übersetzen Hunderttausende Stundenwerte sowie ein "
                    "Turbinen-Energiemodell in unmittelbar lesbare Kennzahlen."),
        ("pagebreak",),

        ("h1", "2. Geografie, Energiemodellierung und Validierung"),
        ("p",
         "Dies ist das stärkste neue Material für ein Vorstellungsgespräch: eine "
         "interaktive Karte für geografischen Kontext, ein physikalisch fundiertes "
         "Turbinen-Energiemodell und — entscheidend — eine direkte Validierung dieses "
         "Modells gegen reale Turbinendaten."),
        ("shot", "02_wind_region_map.png",
         "Ansicht für Personaler 2 — interaktive Karte, die die Bundeslandformen der "
         "ausgewählten Städte hervorhebt, eingefärbt nach gemessener "
         "Windgeschwindigkeit."),
        ("shot_row", [
            ("03_turbine_power_curve.png", "Ansicht für Personaler 3 — "
             "Referenz-Leistungskurve mit dem Betriebspunkt jeder Stadt."),
            ("05_nrel_model_validation.png", "Ansicht für Personaler 4 — dieselbe Kurve "
             "geprüft gegen reale NREL-Turbinenleistung."),
        ]),
        ("h2", "Fragen für das Gespräch"),
        ("bullet", "Fragen, warum die Karte echte GeoJSON-Grenzen statt einer "
                    "KI-generierten Illustration nutzt."),
        ("bullet", "Fragen, wie aus einer 10-m-Windmessung eine Schätzung für 100 m "
                    "Nabenhöhe wird und auf welcher Annahme das beruht."),
        ("bullet", "Fragen, was das NREL-Validierungsdiagramm zeigt und warum das offene "
                    "Berichten einer Modellschwäche selbst ein Einstellungssignal ist."),
        ("pagebreak",),

        ("h1", "3. Zeitliche, saisonale und verteilungsbezogene Argumentation"),
        ("p",
         "Diese Ansichten zeigen, dass das Projekt über ein einzelnes "
         "Übersichtsdiagramm hinausgeht: langfristige Trendbetrachtung, kompakte "
         "Erkennung saisonaler Muster und eine angepasste statistische Verteilung."),
        ("shot_row", [
            ("06_wind_speed_time_series.png", "Ansicht für Personaler 5 — langfristiger "
             "Vergleich je Stadt, automatisch an den Zeitraum angepasst."),
            ("11_hour_month_heatmap.png", "Ansicht für Personaler 6 — Verdichtung "
             "saisonaler und tageszeitlicher Muster."),
        ]),
        ("shot_row", [
            ("07_wind_speed_histogram_weibull.png", "Ansicht für Personaler 7 — "
             "Verteilung mit angepasster Weibull-Kurve je Stadt."),
            ("08_wind_rose_comparison.png", "Ansicht für Personaler 8 — Profil der "
             "Richtungshäufigkeit."),
        ]),
        ("h2", "Fragen für das Gespräch"),
        ("bullet", "Fragen, warum eine Weibull-Anpassung für Windenergiearbeit über einen "
                    "einfachen Mittelwert hinaus relevant ist."),
        ("bullet", "Fragen, wann tägliche oder monatliche Aggregation gegenüber rohen "
                    "Stundenwerten vorzuziehen ist und wie die Anwendung diese "
                    "Entscheidung automatisiert."),
        ("bullet", "Fragen, wie geprüft würde, ob die Lückenfüllung die Schlussfolgerungen "
                    "verändert."),
        ("pagebreak",),

        ("h1", "4. Zusammenhänge, Variabilität und langfristiger Trend"),
        ("p",
         "Zusammenhänge auf Beobachtungsebene, Änderungen zwischen aufeinanderfolgenden "
         "Schritten und der Jahrestrend zeigen detailorientierte Zeitreihenarbeit neben "
         "der übergeordneten Energiegeschichte."),
        ("shot_row", [
            ("09_direction_speed_density.png", "Ansicht für Personaler 9 — Beziehung "
             "zwischen Richtung und Geschwindigkeit als Dichte-Heatmap."),
            ("10_hourly_change_variability.png", "Ansicht für Personaler 10 — "
             "kurzfristige Variabilität."),
        ]),
        ("shot_row", [
            ("12_monthly_spread_boxplot.png", "Ansicht für Personaler 11 — monatliche "
             "Streuung je Stadt."),
            ("13_annual_trend.png", "Ansicht für Personaler 12 — Trend des "
             "Jahresmittels je Stadt."),
        ]),
        ("h2", "Erfasstes Beispiel"),
        ("table",
         ["Auswahl", "Ergebnis"],
         [
             ["Städte", "Frankfurt und Hamburg"],
             ["Zeitraum, tägliche Aggregation", "1967-01-01 bis 2024-12-31"],
             ["Aufbereitete Zeilen", "701.928 (638.214 gemessen, 63.714 gefüllt, 9,1 %)"],
             ["Mittlere Windgeschwindigkeit", "Frankfurt 3,27 m/s; Hamburg 7,99 m/s"],
             ["Kapazitätsfaktor / Jahresenergie", "Frankfurt 11,3 % / 3,0 GWh; Hamburg "
                                                    "59,8 % / 15,7 GWh"],
         ],
         [58, 116]),
        ("pagebreak",),

        ("h1", "5. Leitfaden für die Repository- und Code-Prüfung"),
        ("h2", "Hier beginnen"),
        ("table",
         ["Datei oder Ordner", "Warum eine gutachtende Person sie öffnen sollte"],
         [
             ["README.md", "Aktuelle Produktübersicht, Schnellstart, Architektur und "
                           "Links zu allen vier PDF-Dokumenten."],
             ["app.py", "Datenerfassung, Klimatologie zur Lückenfüllung, "
                       "Energieschicht, Weibull-Anpassung, NREL-Validierung und "
                       "jeder Dash-Callback."],
             ["data/", "26 offizielle lokale DWD-Stationspakete sowie das "
                       "Bundesland-GeoJSON und die NREL-Validierungsdaten."],
             ["scripts/generate_project_documents.py", "Erzeugt alle vier PDF-Dokumente "
                                                          "aus denselben Bildschirmfotos "
                                                          "und Inhaltsdaten neu."],
             ["docs/screenshots/", "13 echte, automatisiert erzeugte Bildschirmfotos der "
                                    "Anwendung für eine schnelle visuelle Prüfung."],
             ["output/pdf/", "Dieser Leitfaden für Personaler und der technische "
                             "Bericht, auf Englisch und Deutsch."],
         ],
         [56, 118]),
        ("h2", "Fünf-Minuten-Demo lokal"),
        ("p",
         "<font face='Courier' size='8'>python -m venv .venv<br/>source .venv/bin/activate<br/>"
         "pip install -r requirements.txt<br/>python app.py</font>", "code"),
        ("p", "http://127.0.0.1:8050 öffnen."),
        ("h2", "Empfohlener Ablauf der Demo"),
        ("bullet", "Den voreingestellten Vergleich Frankfurt-Hamburg und seine KPI-Karten "
                    "zeigen, einschließlich Kapazitätsfaktor und Jahresenergie."),
        ("bullet", "Eine Stadt auf der Karte auswählen und den animierten Zoom auf ihr "
                    "Bundesland zeigen."),
        ("bullet", "Die Diagramme zur Leistungskurve und zur NREL-Validierung öffnen und "
                    "die Abweichung bei der Nennwindgeschwindigkeit erklären."),
        ("bullet", "Aggregation und Zeitraum wechseln, um die automatische Anpassung der "
                    "Granularität zu zeigen."),
        ("pagebreak",),

        ("h1", "6. Gesprächspunkte für das Vorstellungsgespräch"),
        ("h2", "Fragen, die Tiefe erkennen lassen"),
        ("table",
         ["Frage", "Eine gute Antwort sollte erwähnen"],
         [
             ["Warum auf 100 m extrapolieren, statt die 10-m-Messung direkt zu "
               "verwenden?", "Turbinennaben befinden sich weit über der "
               "meteorologischen Standardmesshöhe; ein Potenzgesetz-Profil ist eine "
               "übliche, dokumentierte Näherung für diese Lücke."],
             ["Warum den NREL-Vergleich zeigen statt nur die eigene Modellkurve?",
              "Ein Modell ist nur nützlich, wenn seine Grenzen bekannt sind; das "
              "Zeigen der Abweichung zwischen real und modelliert ist glaubwürdiger, "
              "als eine ungeprüfte Schätzung als Tatsache darzustellen."],
             ["Warum wird die Windrichtung mit Sinus und Kosinus behandelt?",
              "Gradangaben sind zirkulär; 359° und 1° liegen nah beieinander, daher "
              "ist die Sinus-/Kosinus-Behandlung sowohl für die Interpolation als "
              "auch für die Klimatologie erforderlich."],
             ["Warum eine Weibull-Verteilung anpassen?", "Sie ist die in der "
               "Energiebranche übliche Verteilung für die Windgeschwindigkeitsmodellierung "
               "und unterstützt nachgelagerte Ertragsberechnungen."],
             ["Was würde die Energieschicht produktionsreif machen?", "Eine vom "
               "Hersteller veröffentlichte, standortspezifische Leistungskurve, die "
               "Modellierung von Nachlaufeffekten und Verfügbarkeit sowie eine "
               "formale Unsicherheitsanalyse."],
         ],
         [70, 96]),
        ("h2", "Knappe Lebenslauf-Stichpunkte"),
        ("bullet", "Dash- und Plotly-Anwendung zur interaktiven Analyse von 26 "
                    "offiziellen deutschen stündlichen Windstationen entwickelt, "
                    "erweitert um ein Energieertragsmodell für Turbinen."),
        ("bullet", "Klimatologiebasierte Lückenfüllung mit zirkulärer "
                    "Richtungsbehandlung entwickelt und jeden gefüllten Wert für volle "
                    "Nachvollziehbarkeit markiert."),
        ("bullet", "Höhenextrapolation nach Potenzgesetz und eine "
                    "Standard-Turbinenleistungskurve umgesetzt und gegen reale "
                    "NREL-Turbinenmessungen validiert."),
        ("bullet", "Interaktive geografische Karte mit echten GeoJSON-Grenzen der "
                    "deutschen Bundesländer sowie eine Weibull-Verteilungsanpassung für "
                    "die Windgeschwindigkeitsanalyse gebaut."),
        ("bullet", "Grenzen dokumentiert und belastbare Analyseaussagen von einer "
                    "bankfähigen Ertragsbewertung klar abgegrenzt."),
        ("pagebreak",),

        ("h1", "7. Einstellungssignal und nächste Schritte"),
        ("h2", "Stärkste Signale"),
        ("bullet", "Durchgängige Verantwortung von 26 Quellstationen bis zu einem "
                    "interaktiven Produkt, einem angewandten physikalischen Modell und "
                    "zweisprachiger Dokumentation."),
        ("bullet", "Praktischer Umgang mit unordentlichen Zeitreihendaten und "
                    "ungleicher Stationsabdeckung."),
        ("bullet", "Bereitschaft, ein Modell gegen reale Daten zu validieren und die "
                    "Abweichung offen zu berichten, statt eine ungeprüfte Schätzung als "
                    "Tatsache darzustellen."),
        ("bullet", "Angemessene Zurückhaltung bei Aussagen zu Energieertrag und "
                    "vorausschauender Wartung."),
        ("h2", "Aktuell offen zu besprechende Lücken"),
        ("bullet", "Noch keine automatisierte Testsuite oder "
                    "Continuous-Integration-Pipeline vorhanden."),
        ("bullet", "Die Referenz-Leistungskurve ist eine generische 3-MW-Klassenkurve, "
                    "keine standortspezifisch zertifizierte Kurve."),
        ("bullet", "Keine Cloud-Bereitstellung, kein Container-Image und kein "
                    "Produktions-Monitoring vorhanden."),
        ("h2", "Empfohlener nächster Portfolio-Schritt"),
        ("p",
         "Zunächst Tests und CI ergänzen, dann die generische Referenz-Leistungskurve "
         "durch eine vom Hersteller veröffentlichte, standortspezifische Kurve ersetzen "
         "und Anpassungen für Nachlaufeffekte und Verfügbarkeit ergänzen. "
         "Vorausschauende Wartung erst verfolgen, nachdem beschriftete "
         "Turbinen-Betriebsdaten vorliegen."),
        ("spacer", 6),
        ("quote",
         "Fazit für Personaler: Dieses Projekt liefert konkrete Belege für "
         "Python-Analytics-Engineering, angewandte physikalische Modellierung, "
         "Argumentation zur Datenqualität sowie die professionelle Disziplin, die "
         "Grenzen eines Modells zu validieren und ehrlich zu berichten."),
        ("spacer", 6),
        ("callout",
         f'Repository ansehen: <link href="{REPO_URL}" color="#2F6FEB">{REPO_LABEL}</link>',
         "blue"),
    ],
}
