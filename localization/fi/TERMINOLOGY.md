# Finnish terminology

English and the implementation are authoritative. Swedish is a contextual
cross-reference, including where it contains errors. Use sentence case, concise
imperatives for actions, and Finnish compounds. Preserve product names, material
codes, units, G-code, placeholders and keyboard shortcuts.

## Evidence and scope

Research date: 2026-09-16. These are editorial decisions informed by usage;
the sources do not establish a universal Finnish standard for every term.

- [Finnish Bambu users on TechBBS, page 203](https://bbs.io-tech.fi/threads/3d-tulostaminen.361/page-203):
  filamentti, filamenttiprofiili, rulla/kela, kalibrointi, suutin and English
  setting names occur naturally together. Users distinguish flushing waste
  from useful printed structures, although they sometimes call a prime tower
  a purge tower. Preserve that technical distinction in the UI.
- [TechBBS, page 45](https://bbs.io-tech.fi/threads/3d-tulostaminen.361/page-45):
  brim/brimmi and tukirakenne are established hobbyist vocabulary.
- [TechBBS, page 182](https://bbs.io-tech.fi/threads/3d-tulostaminen.361/page-182):
  pressure advance, sauma, ylipursotus, suutin and peti appear in calibration
  discussion. Keep pressure advance recognizable; prefer tulostusalusta to
  colloquial peti in general UI.
- [Finnish library's printing instructions](https://vanamo.finna.fi/themes/custom/files/ohjeet/3D-tulostimen_kayttoohje.pdf):
  tukirakenne and puutyyppinen tukirakenne are accessible Finnish terms.
- [Finnish Bambu plate listing](https://www.clasohlson.com/fi/Bambu-Cool-Plate-SuperT-Pro-Tulostusalusta/p/10-2-227):
  tulostusalusta is used alongside the unchanged Bambu product name.
- [PrusaSlicer Finnish catalog](https://github.com/prusa3d/PrusaSlicer/blob/master/resources/localization/fi/PrusaSlicer_fi.po):
  useful corroboration for kerroskorkeus, silitys and desktop UI conventions.
  Its tulostuslanka/reunus choices are not automatically adopted here.

Swedish examples below are from Bambu Studio's current catalog, not newly
invented Swedish translations. A dash means consult the full entry's context.

## Glossary

| English | Finnish | Swedish reference | Decision / context |
|---|---|---|---|
| build plate | tulostuslevy | — | Removable physical sheet; preserve commercial plate names. |
| Engineering Plate | tekninen tulostuslevy | Engineering Plate | Generic selector label is localized; preset identifiers may retain Bambu's product naming. |
| Smooth PEI Plate | sileä PEI-levy | slät PEI-platta | Natural surface description used in the selector and temperature settings. |
| Textured PEI Plate | kuvioitu PEI-levy | texturerad PEI-platta | `Kuvioitu` is clearer in Finnish UI than the direct loan `teksturoitu`. |
| High Temp Plate | korkean lämpötilan levy | högtemperatursplatta | Legacy plate label paired with Smooth PEI Plate. |
| print bed / bed | tulostusalusta | — | Heated/supporting bed; colloquial peti is avoided in labels. |
| plate | levy | — | Virtual project plate; tulostuslevy where physical. |
| layer height | kerroskorkeus | Lager höjd | Not layer thickness variation unless the source says so. |
| first layer | ensimmäinen kerros | — | Also use in compounds: ensimmäisen kerroksen. |
| top/bottom layers | ylä-/alakerrokset | — | Yläpinta/alapinta for surfaces. |
| variable layer height | muuttuva kerroskorkeus | — | Feature name; layers may have different heights. |
| wall / perimeter | seinämä | — | Printed shell path, not a building wall. |
| wall loops | seinämien määrä | Antal väggar | Count of wall paths, not repetitions of a command. |
| outer / inner wall | ulko-/sisäseinämä | — | Keep the two distinct. |
| infill | täyttö | — | Generic internal structure. |
| conformal infill | muotoa seuraava täyttö | — | Editorial term for the current implementation: follows each layer's outline and may radiate from a center; does not imply nonplanar printing. |
| layer stagger | kerrosten limitys | — | Offset/connect neighboring infill paths; not a change in layer height. |
| forward / reverse layers | myötä-/vastakerrokset | — | Consecutive conformal-infill layers with the original/reversed zigzag connection direction. |
| periodic modifier | kerroksittain toistuva muokkausalue | — | Apply/skip the geometric modifier on a repeating layer cycle. Short labels use toistuva muokkausalue. |
| filament matching | filamenttien vastaavuudet / vastaavuushaku | — | Assign model colors to matching project filaments; distinguish nozzle/AMS mapping = kohdistus. |
| mixing kit | värisekoitussarja | — | Set of physical filaments, e.g. CMYW; preserve the CMYW identifier. |
| sparse infill | harva täyttö | Sparsam ifyllnad | Distinguish from solid fill. |
| solid infill | umpinainen täyttö | — | Fully filled region. |
| gyroid | gyroidi | — | Infill pattern name; editorial Finnish form. |
| support | tuki / tukirakenne | Support | Technical structure; customer support = asiakastuki. |
| support interface | tuen kontaktikerros | Support kontaktyta | Dense interface against the model, not an API. |
| overhang | ylitys | — | Unsupported projecting geometry; use explanation in tooltips. |
| bridge | silta | Bridge/bro | Extrusion spanning supported endpoints. |
| brim | brim | Brim | Established loanword; inflect brimmin, brimmiä. |
| skirt | skirt | — | Separate priming outline; inflect skirtin. |
| raft | raft | Raft | Sacrificial foundation; inflect raftin. |
| nozzle | suutin | Nozzel | Swedish spelling is not authoritative. |
| hotend | hotend | — | Whole heated assembly, not just the nozzle. |
| extruder | ekstruuderi | — | Feed mechanism/assembly; inspect dual-tool context. |
| extrusion | pursotus | — | Material deposited through the nozzle. |
| extrusion width / line width | pursotusleveys / viivan leveys | Extruderings Bredd | Preserve distinction where both labels exist. |
| flow | virtaus | — | Material flow; do not confuse rate and multiplier. |
| flow rate | virtausnopeus | — | Check calibration context: a flow-ratio test adjusts a multiplier. |
| volumetric flow | tilavuusvirta | — | Physical throughput, usually mm³/s. |
| flow ratio | virtauskerroin | Flödesförhållande | Dimensionless extrusion multiplier. |
| pressure advance | pressure advance | Pressure advance | Recognizable firmware term; explain as paineen ennakointi where useful. |
| flow dynamics | virtausdynamiikka | — | Bambu calibration family; related to pressure advance. |
| retraction | takaisinveto | Reduktion | Swedish is misleading here: filament is pulled back. |
| ramming | ramming-pursotus | — | Editorial technical loanword for the filament-unloading extrusion sequence; no researched Finnish consensus established. |
| purge / flush | huuhtelu / huuhtele | — | Expel old material; amount = huuhtelumäärä. |
| wipe | pyyhintä / pyyhi | — | Physical nozzle wiping, distinct from flushing. |
| prime tower | pohjustustorni | Prime torn | Stabilizes extrusion; does not imply all purge happens here. |
| filament | filamentti | Filament | Established Bambu-community usage; not generic textile lanka. |
| spool | kela | — | Filament spool; rulla acceptable in explanatory prose only. |
| AMS | AMS | — | Product name; AMS:n, AMS:ään. |
| slicing | viipalointi | — | Converting geometry into printable toolpaths. |
| slice | viipaloi | Bered | Action; a geometric slice may be poikkileikkaus. |
| sliced file | viipaloitu tiedosto | — | Not a physically cut file. |
| print profile | tulostusprofiili | — | Shared MakerWorld profile. |
| process preset | prosessiesiasetus | — | Local slicing settings; keep distinct from shared profile. |
| filament profile / preset | filamenttiprofiili / filamenttiesiasetus | — | Match profile vs preset distinction in source. |
| printer profile / preset | tulostinprofiili / tulostinesiasetus | — | Same distinction. |
| calibration | kalibrointi | — | Verb kalibroi. |
| bed adhesion | tartunta alustaan | — | Not adhesive material itself. |
| ironing | silitys | Strykning | Smoothing printed top surfaces. |
| seam | sauma | Söm | Layer path start/end seam. |
| scarf seam | viistosauma | — | Editorial name for the tapered seam transition; distinct from ordinary seam placement. |
| interlocking | lomitus | — | Interleaving adjacent material regions to form a mechanical connection. |
| cooling | jäähdytys | — | Distinguish fan types. |
| chamber | tulostuskammio | — | Kammio acceptable when already clear. |
| bed temperature | alustan lämpötila | — | Heated bed. |
| nozzle temperature | suuttimen lämpötila | — | Preserve temperature values and units. |
| modifier | muokkausalue | — | Geometry affecting settings locally; inspect non-geometric uses. |
| object | objekti | — | Model tree item; printed physical part may be kappale. |
| part | osa | — | Component within an object. |
| instance | instanssi | — | Linked model occurrence; application instance = ohjelman esiintymä. |
| arrange | järjestä | — | Arrange objects on plates. |
| cut | leikkaa | Beskär | Cutting plane tool or clipboard action, context determines noun. |
| split | jaa | Dela | Jaa objekteiksi / jaa osiksi. |
| merge | yhdistä | Sammanfoga | Distinguish assemble = kokoa. |
| clone | kloonaa | Klona | Duplicate operation. |
| prepare | valmistelu | — | Main tab; verb valmistele. |
| preview | esikatselu | — | Main tab. |
| device | laite | — | Main tab. |
| fuzzy skin | karhennettu pinta | — | Deliberately textured printed surface. |
| timelapse | ajastettu kuvaus | — | Printing video assembled from interval images. |
| brim ears | brim-korvakkeet | — | Local circular adhesion tabs. |

## Review policy

Every translation batch carries English, Swedish (when present), source
references/context and neighboring messages. A Swedish mismatch is a review
candidate, never an automatic instruction to change meaning. In particular,
do not copy Swedish `Reduktion` for retraction. Keep reviewed entries intact
on regeneration. Structural and glossary checks cannot establish semantic
equivalence; contextual review and Windows visual acceptance remain separate.

## Bambu Studio 2.9.2

| English | Finnish | Swedish | Notes |
|---|---|---|---|
| Support ring | tukirengas | stödring | Ring around the object that can support tree branches and carry filament-change wipes. |
| Hotend rack | kuumapääteline | Context varies | Use PrintTool-teline where the source names the branded PrintTool rack. |
| Single-/multi-diameter mode | yhden/usean suutinkoon tila | Context varies | Use suuttimen halkaisija when a field refers to the numerical diameter. |
| Auto-refill group | automaattinen täydennysryhmä | Context varies | An ordered group of spools used to continue a print after a spool runs out. |
| Filament Track Switch | Filament Track Switch | Check by surface | Preserve the feature name and inflect it as needed in Finnish. |
