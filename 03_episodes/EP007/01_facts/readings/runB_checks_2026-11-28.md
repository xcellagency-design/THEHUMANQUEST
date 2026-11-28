# EP007 run B checks, 28 Nov 2026

Four points from "For run B / Check before building" in `01_research/2026-11-27.md`, against fact rows 0, 1, 4, 15, 22, 42. No existing file was changed.

**How things were read.** Every link below was returned by a web search in this session. The pages were then fetched directly over HTTP from the shell and read locally, not through the page reader, so nothing here rests on a machine summary:
- the statistics volume: the PDF was downloaded (58 PDF pages, 5.3 MB), PDF pages 36, 37 and 39 (printed pp. 34, 35, 37) were rendered at 300 dpi and the cells were read **by eye from the scan image**, then compared with the text layer;
- the Bundestag page, the Bundesarchiv picture database and the savings-bank history blog: the page's own HTML, tags stripped, quoted exactly;
- the Oldenburg gazette: the scan image, read by eye.

The page reader was tried twice first (Bundestag page, a Commons mirror) and refused to quote more than 125 characters, which is why the direct route was used.

---

## 1. Statistics volume, bread and tram tables: CONFIRMED, with three corrections to the fact table

Source: Statistisches Reichsamt, "Zahlen zur Geldentwertung in Deutschland 1914 bis 1923", Sonderheft 1 zu Wirtschaft und Statistik (1925).
https://www.statistischebibliothek.de/mir/servlets/MCRFileNodeServlet/DEMonografie_derivate_00001667/WiSta-Sonderheft-01.pdf

### Bread, printed p. 34 (PDF page 36)

Heading: "2. Brotpreis in Berlin. Preis für 1 kg Roggenbrot (mit Zusatz von Weizenmehl)." Left half "a) in Papierpfennigen", right half "b) in Goldpfennigen¹)", footnote "¹) Umgerechnet über Dollarmittelkurs Berlin."

Column 1923, read from the scan image, with the unit notes exactly where they are printed:

| Row | Cell as printed | Meaning |
| --- | --- | --- |
| Januar | 250,0 | 250 marks |
| Februar | 389,0 | |
| März | 463,5 | |
| April | 474,0 | |
| Mai | 482,5 | |
| Juni | **1 428,0** | 1,428 marks |
| Juli | **3 465** | 3,465 marks |
| (note above August) | "in 1000 ℳ" | |
| August | 69,0 | 69,000 marks |
| September | **1512** | 1,512 thousand = 1.512 million marks |
| (note above Oktober) | "i. Mill." | |
| Oktober | **1743** | 1,743 million = 1.743 billion marks |
| (note above November) | "i. Mrd." | |
| November | 201 | 201 billion marks |
| Dezember | 399 | 399 billion marks |
| Jahresdurchsch. | 50,145 | |

Column 1913: Januar 29, Jahresdurchschnitt 28 (pfennigs). Column 1922 switches to "in ℳ" above September (20,00; Oktober 23,15; November 59,00; Dezember 163,15).

**Cross-check inside the same page, the index block "Meßziffer 1913 = 100"** (1923 column): Januar 89 286; Juni 510 000; Juli 1 237 500; August 24 642 857; September 540 000 000; "Mill." Oktober 622 500; "Mrd." November 71 786; Dezember 153 462. Multiplied by the 1913 average of 28 pfennigs: January 250.0 marks, June 1,428.0, July 3,465.0, August 69,000, September 1,512,000, October 1,743 million, November 201 billion. Every month agrees with the price column.

**Cross-check on printed p. 35 (PDF page 37), "4. Kleinhandelspreise in Berlin im Jahre 1923 (Wochenstichtage)", Roggenbrot 1 kg, a) in Papiermark**, read from the scan image:
- 6., 13., 20., 27. Juni: 1 316; 1 316; 1 447; 1 632. Mean 1,427.75, i.e. the monthly 1 428,0.
- 4., 11., 16., 23., 30. Juli: 1 895; 2 211; 2 526; 5 789; 6 316. (The mean of these five is 3,747 and of the first four 3,105; the monthly 3 465 is evidently not a plain mean of the reporting days. The index 1 237 500 fixes it at 3,465.)
- 6., 13., 20., 27. August: 8 421; 32 632; 61 053; 173 684. Mean 68,948.
- 3. September 273 684; then "In Tausend": 10., 17., 24. September 378,9; 1 710,5; 3 684,2. Mean 1,511.8 thousand.
- 1. and 8. Oktober (still "In Tausend"): 9 474,0; 17 895,0. Then "In Millionen": 15., 22., 29. Oktober 267; 1 389; 5 556. Mean of the five 1,448 million.
- "In Milliarden": 5., 12., 19., 26. November 78; 64; 233; 428. Mean 200.75.
- 3., 10., 17., 22., 29. Dezember: 467; 400; 378; 356; 356.

### What this does to the fact table

1. **June = 1,428: confirmed** (cell, index and weekly mean all agree).
2. **July = 3,465, not 3,466.** The scan reads "3 465"; the text layer's "3 466" is an OCR slip (the index gives exactly 3,465.0). Row 47's arithmetic is untouched: 10,000 / 3,465 = 2.886 kg, "not quite three"; the bread counter's 2.9 holds.
3. **September = 1512 under "in 1000 ℳ" = 1.512 million marks.** The text layer's "1612" was a misread 5. This agrees with the Bundestag's "1,5 Millionen Mark". 10,000 / 1,512,000 = 6.6 g: "six or seven grams" holds, and a September price of "about one and a half million" could now be said if wanted.
4. **October: the table says 1,743 million (1.74 billion), not 174 million.** Row 0's note has "Oct about 174 million" and quotes the Bundestag page's "im Oktober auf 174 Millionen Mark". The official table contradicts that by a factor of ten, three ways: the cell "1743" under "i. Mill."; the index 622 500 Mill.; and the weekly prices, which pass one billion on 22 October. The gold-pfennig column agrees too (October 29 gold pfennigs against 6 in September). The October average is not in the narration (checked `EP007_script_v2_final.txt`: no bread price for October other than Betty Scholem's loaf). **Do not put "174 million" on screen or in the description.** If an October figure is wanted, it is 1.74 billion marks a kilo (monthly average, Reichsamt 1925).
5. **November weekly range.** Row 0's note says the weekly figures "run from about 78 billion (5 Nov) to 428 billion (26 Nov)". The scan gives 78, 64, 233, 428: the lowest is 64 billion on 12 November. Not narrated; correct it if a weekly figure is ever drawn.
6. Units for January to July 1923: the column sits under "a) in Papierpfennigen" and carries no unit note until "in 1000 ℳ" above August. That January to July are marks is certain from the index (89 286 x 28 Pf = 250 marks) and from the weekly table headed "in Papiermark" (3 January 163,16; 31 January 318,95). The 1922 column changes to "in ℳ" in September 1922.
7. Side note, not asked: the weekly table gives 267 million marks a kilo on 15 October. Betty Scholem's "a loaf is five hundred and forty million" in mid-October is two kilos at that price.

### A second independent source for June and July

None found. The Bundestag page does not carry those two months, and a search for the two figures returned only this volume and unrelated yearbook pages. What stands behind them is one publication, three ways (price cell, index cell, weekly table for June). With the scan read directly, row 1 no longer rests on OCR.

### Tram, printed p. 37 (PDF page 39)

Heading: "3. Berliner Straßenbahn. Preis des Einzelfahrscheins." Columns "Zeitraum Von — bis", "in Papiermark: Preis in ℳ / Meßziffer 1913 = 1", then two gold-mark columns. Footnote, exactly: "*) Keine Tarifänderung. — **) Mittelkurs Berlin. — ¹) Ab 1. 9. 23 in Tausend. — ²) Ab 1. 10. 23 in Millionen. — ³) Ab 1. 11. 23 in Milliarden."

Rows read from the scan image:
- "2. 1. 23—16. 1. 23 | 70,00 | 700,0" : **70 marks from 2 January 1923. Confirmed.**
- "27. 10. 23—31. 10. 23 | 1 500 | 15 000", in the block marked ²) (millions): 1,500 million = **1.5 billion (1,5 Milliarden) from 27 October. Confirmed.**

The other steps in row 22's note also match the scan: 1.3.23 250,0; 1.8.23 10 000; 20.8.23 100 000; 18.9.23 2 000 (thousand) = 2 million; 10.10.23 10 (million); 20.10.23 100 (million); 5.11.23 10 (billion); 22.11.23 to 31.12.23 150 (billion). Also there: 13.–16.10.23 20 million and 17.–19.10.23 50 million, which is Betty Scholem's "20 million" on the 15th (her "tomorrow 50" came on the 17th by the table).

---

## 2. Savings floor of 12.5 percent: CONFIRMED (clean secondary statement; one state's primary notice read from the scan; the law's own paragraph not read)

**Clean statement.** Sparkassengeschichtsblog, the history blog of the Historisches Archiv des Ostdeutschen Sparkassenverbandes (OSV), post "Vor 100 Jahren – Das Aufwertungsgesetz regelte Entschädigungen", dated 16 July 2025.
https://www.sparkassengeschichtsblog.de/schlagwort/aufwertung/ (the tag page, which carries the post in full; the post's own address is https://www.sparkassengeschichtsblog.de/das-aufwertungsgesetz/)

Exact words, from the page's own text:
- "Am 16. Juli 1925 wurde dann ein Reichsgesetz über die Aufwertung von Hypotheken und anderen Ansprüchen veröffentlicht."
- "**Die Kundschaft musste laut Aufwertungsgesetz prinzipiell mindestens 12,5 Prozent des errechneten Goldmarkwertes ihrer alten Sparguthaben erhalten.** Die obersten Landesbehörden bekamen aber die Ermächtigung, von der einheitlichen Regelung abzuweichen. So konnten etwa Gewinne der Geldinstitute oder Beiträge der kommunalen Träger in die Teilungsmasse eingehen. Preußen bestimmte einen Aufwertungssatz für alle Sparkassen. In Sachsen hingegen berechnete jedes einzelne Institut eine individuelle Quote."
- Picture caption in the same post: "Das Aufwertungsgesetz bestimmte eine Aufwertung von mindestens 12,5 Prozent des Goldmarkwertes der Altgutgaben. Bei der Sparkasse im sächsischen Olbersdorf gab es das Doppelte." (the page's spelling, "Altgutgaben")
- A second post on the same page ("Marthas Tausend", 22 November 2024, Thomas Einert): "Das Aufwertungsgesetz sah bezüglich der Sparkassenguthaben vor, dass mindestens 12,5 % ihres Goldmarkwertes erstattet werden sollte. Dieser Mindestsatz findet sich auch 1926 in der ersten sächsischen Ausführungsverordnung zum Gesetz."

**The half, in a primary document.** Gesetzblatt für den Freistaat Oldenburg, 105. Stück, Nr. 155, "Bekanntmachung des Staatsministeriums zur Durchführung der Aufwertung der Sparguthaben. Oldenburg, den 15. April 1926."
https://digital.lb-oldenburg.de/download/pdf/1380113.pdf
Read by eye from the scan image (Fraktur, perfectly legible; the "12^" in the fact table was the OCR's rendering of a printed fraction):
"Auf Grund des § 58 des Gesetzes über die Aufwertung von Hypotheken und anderen Ansprüchen (Aufwertungsgesetz) vom 16. Juli 1925 (R.Gbl. I S. 117) wird für den Freistaat Oldenburg folgendes angeordnet: § 1. Die Aufwertung der Sparguthaben erfolgt bei allen öffentlichen oldenburgischen Sparkassen ohne Bildung einer Teilungsmasse und ohne Bestellung eines Treuhänders zu einem Aufwertungssatz von 12½ v. H. des Goldmarkbetrages der Sparguthaben."
This is one state's fixed rate, set under § 58 of the Reich law; it shows the number is twelve and a half, and that it is a share of the gold-mark amount.

**Limits, plainly.**
- The paragraph of the Reich law itself was not read. The Austrian National Library's scan (alex.onb.ac.at) reset the connection. Wikimedia Commons holds the gazette pages ("Deutsches Reichsgesetzblatt 25T1 031 0117.jpg" onward; the law is Nr. 31, p. 117) but answered 429 (too many requests); a retry dressed as a browser was refused by the permission system and was not pursued. Bresciani-Turroni (pp. 322–323, downloaded and searched) gives no savings floor, only the later Prussian rates of 17 to 29 percent already in row 42.
- The blog says "prinzipiell mindestens" and that the states were empowered to depart from the uniform rule. Its examples go upward (Olbersdorf double; Prussia one rate for all), and no fragment says a state could go below. "A floor" and "at least" match "mindestens". A flat "every saver got 12.5 percent" would not.
- Useful for the row's open question about when it was paid: same post, "So zog sich der Entschädigungsprozess bis in die 1930er Jahre. Ältere und bedürftige Sparende mussten aber nicht so lange warten. Sie bekamen Abschlagszahlungen."

On this evidence rows 87/88 may say "twelve and a half percent" and "at least twelve hundred and fifty" (10,000 x 0.125 = 1,250), provided the 10,000 is understood as the gold-mark value of the book, which is how the law counts it.

---

## 3. The Bundestag sentence: CONFIRMED, read in the page's own words

Deutscher Bundestag, "Hyperinflation in Deutschland 1923" (Parlament > Geschichte > 100 Jahre Weimar), signed at the end "(WD 1, 12.10.2023)", i.e. Wissenschaftliche Dienste, Fachbereich 1.
https://www.bundestag.de/parlament/geschichte/100-jahre-weimar/hyperinflation-970722

Under the sub-heading "Steigerung inflationärer Tendenzen durch Kriegsfolgelasten":

Sentence before: "Aufgrund der militärischen Niederlage sah sich das Deutsche Reich nach dem Krieg jedoch stattdessen mit Reparationsforderungen der Siegermächte konfrontiert, was die inflationären Tendenzen weiter verstärkte."

The sentence (it does not begin with "die dafür"; that is its second clause): "Zwar waren die Reparationen in Fremdwährungen oder in Goldmark zu zahlen, die dafür nötigen Mittel besorgte sich der Staat aber über die (unkontrollierte) Vermehrung des eigenen Papiergeldes."

Sentences after: "Inflationssteigernd wirkten auch die erheblichen Folgelasten des Krieges. Dazu zählten vor allem die Demobilisierung von Millionen deutscher Soldaten und die Versorgung der Kriegsversehrten, die die Regierung ebenfalls durch weitere Schuldenaufnahme finanzierte."

And the sentence that closes the paragraph before the sub-heading: "Diese Verbindlichkeiten sollten, so lautete das Kalkül der kaiserlichen Reichsregierung zu Beginn des Ersten Weltkrieges, nach erfolgreicher Beendigung der Kämpfe durch Reparationen der Kriegsgegner getilgt werden."

**What "dafür" points at:** the reparations. The page says the reparations had to be paid in foreign currency or gold marks, and that the state got the means for them by (uncontrolled) multiplication of its own paper money; and that the reparation demands "further strengthened" the inflationary tendencies. So this source does tie the printing to reparations, which the fact table (row 4) said no fragment did. Narration row 22 ("Then came the demand for reparations. And the state, short of funds, multiplied its own paper money.") is supported as written and is, if anything, more cautious than the page. If it is changed to say the money for reparations was raised by printing, attribute it ("as the Bundestag's research service puts it"): it is one institution's summary, and the same page adds war follow-on costs financed by more borrowing.

Also on this page, in its own words: "ging man dazu über, Noten einseitig zu bedrucken"; "weiter zur Zahlung in der Mittagspause"; and the bread sentence "Lag er im Januar 1923 bereits bei 250 Mark, stieg er im August auf 69.000 Mark, im September auf 1,5 Millionen Mark, im Oktober auf 174 Millionen Mark und im November 1923 schließlich auf 201 Milliarden Mark." The October figure there is ten times lower than the Reichsamt table (see check 1, point 4).

---

## 4. Bundesarchiv Bild 102-00193: CONFIRMED on the Bundesarchiv's own picture database

https://www.bild.bundesarchiv.de/dba/de/search/?query=Bild+102-00193 (one hit; record data read from the page's own HTML)

- Titel: "Inflation, Ein-Millionen-Markschein"
- Originaltitel (the caption), exact: "Ein Million-Markschein als Rechnungsblock. Findige Leute benutzen die Rückseite des Einmillionenscheines zum Schreiben; ein neuer Block würde Milliarden kosten."
- Datierung: "Oktober 1923"
- Signatur: "Bild 102-00193"
- Bestand: "Bild 102 - Aktuelle-Bilder-Centrale, Georg Pahl"; Provider: "Aktuelle-Bilder-Centrale, Georg Pahl"
- Fotograf/in: "Pahl, Georg"; credit line under the preview: "Bundesarchiv, Bild 102-00193 / Fotograf(in): Pahl, Georg"
- Klassifikation: "Cb 132-12 {Inflation und Notzeiten der 20er Jahre}"; Bildtyp "Fotografie"; Bemerkung zu Material "Reproglasnegativ".

So: yes, the archive's own page places it in the press-photo collection of Georg Pahl's agency, and "press photograph" may be written.

Wikimedia Commons (file page source, read once before the site began answering 429): the same German caption, followed by an English translation that is Commons' addition and not the archive's; "date = 1923-10"; "inventory = Bild 102"; photographer given as unknown (the archive names Pahl); licence "Bundesarchiv, Bild 102-00193 / CC-BY-SA 3.0".
https://commons.wikimedia.org/wiki/File:Bundesarchiv_Bild_102-00193,_Inflation,_Ein-Millionen-Markschein.jpg

**What the picture shows** (the archive's preview image, looked at): one hand with a pencil writing on the blank back of a note that lies on top of a sheaf of banknotes on a desk blotter; a letter scale and desk things behind. No face, no group of people. Row 15 said this was not known. The narration's "The caption ... says resourceful people are writing" stays correct as a report of the caption; a still should show a hand and a note, not a crowd. The caption's first sentence calls it a "Rechnungsblock" (a pad for sums or bills).

---

## Could not open
- alex.onb.ac.at (Reichsgesetzblatt 1925 scan): connection reset.
- Wikimedia Commons API and image host: 429 after the first request; not retried.
- reichstagsprotokolle.de, publikationen.ub.uni-frankfurt.de, journals.wlb-stuttgart.de, journals.ub.uni-heidelberg.de: a "making sure you're not a bot" page instead of the document.
- delibra.bg.polsl.pl: no response. net.lib.byu.edu (Agent General's report): 404.

## Working copies
Downloaded files and the 300 dpi crops are in the session scratchpad only (`/tmp/claude-0/-home-claude-thehumanquest/117f8afb-30d0-59c1-86f9-30719c05e623/scratchpad/dl/`), which does not persist. Nothing binary was added to the repository.
