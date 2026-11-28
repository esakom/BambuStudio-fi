# Suomenkielisen käyttöliittymän tarkistus

Tavoitteena on saada suomi viralliseen Bambu Studioon:
https://github.com/bambulab/BambuStudio/pull/12256

Tarkista 2.9.2-koontiversiossa erityisesti eri suutinkokojen asetukset,
tulostusjono, kuumapääteline, AMS:n automaattinen täydennys ja tukirengas.
Jos sopivaa tulostinta ei ole käytettävissä, kirjaa, mitkä näkymät jäivät tarkistamatta.

Version 2.9.2 kaikille 6 516 aktiiviselle gettext-tekstille on suomennos.
Mukana ovat myös käyttöönoton ja laitteen paikallisten verkkonäkymien
käännökset. Windows 11 -virtuaalikoneessa on tarkistettu aiempi versio.
Tämän version käyttöliittymä ja uusi laitesanasto odottavat silmämääräistä tarkistusta.

## Käynnistys

Pura koko testipaketti ja käynnistä `install-dir/bambu-studio.exe`. Valitse
asetuksista kieleksi **Suomi**, käynnistä ohjelma uudelleen ja varmista, että
kielivalinta säilyy. Windowsin kehitystyökaluja ei tarvita.

QEMU/QXL-virtuaalikoneessa käytä `-vm-opengl`-pakettia ja käynnistä komennolla
`install-dir/bambu-studio.exe --sw-renderer`. Tämä käyttää ohjelmistopohjaista
grafiikkaa. Grafiikan hitaus tai häiriöt arvioidaan erikseen käännöksestä.
`BUILD_PROVENANCE.txt` kertoo paketin lähdekoodiversion ja koontiajon.

## Kohdennettu tarkistus, noin 20–30 minuuttia

Kirjaa ohjelmaversio, lähdekoodiversio sekä Windowsin näytön skaalaus.
Tarkista alla olevat kohdat normaalilla ja suurennetulla tekstillä, jos mahdollista.
Tulostusta, kalibrointia tai filamentin syöttöä ei tarvitse käynnistää.

| Näkymä tai toiminto | Tarkistettava asia |
|---|---|
| Kielivalinta | Suomi näkyy valikossa, uudelleenkäynnistys ja vaihto englantiin toimivat, ä/ö näkyvät oikein. |
| Tekstuurin tai värillisen mallin tuonti | Värien yksinkertaistaminen, filamenttien vastaavuushaku, edellinen vaihe, puuttuvat värivastaavuudet, CMYKW-ohje ja filamenttirajan ylitys. |
| Lujuusasetukset | Muotoa seuraava täyttö, kerrosten limitys, myötä-/vastakerrokset, säteittäinen keskipiste ja keskialueen säde; nimet ja työkaluvihjeet mahtuvat. |
| Muokkausalueen Muut-asetukset | Kerroksittain toistuvan muokkausalueen käyttö-/ohitusjakso ja täytön ohittaminen ovat ymmärrettäviä. |
| Valmistelu ja esikatselu | Verrataan eri suutinkokojen ja yhden suutinkoon tiloja, suuttimen valintaa, tukirenkaan asetuksia ja objektikohtaista väritystä. |
| Tulostusjono | Tarkista jonoon lisääminen, tilasuodatin ja poistovahvistus. Pysähdy ennen työn lähettämistä. |
| Kuumapääteline | Tarkista kuumapäiden tiedot, paikkojen nimet ja latausohjeet, jos tulostin tukee niitä. |
| Laitteen AMS-näkymä | AMS-asetukset, automaattinen täydennys, kosteus sekä filamentin lataus-/poistotekstit. |
| Käytössä olevan filamentin poistaminen | Mallin nimi ja korvaavaa filamenttia koskeva ohje näkyvät oikein. |
| G-kooditiedoston lähettäminen | Filamentin riittävyys ja virheen lisätiedot; nimet, luvut ja paikkamerkit näkyvät oikein. |

Jos laitetta tai sopivaa mallia ei ole saatavilla, merkitse kohta testaamatta.
Pilvi-, tili- ja MakerWorld-sisältö voi jäädä englanniksi palvelun kielituen
vuoksi. Tuotenimet ja järjestelmän esiasetusten tunnisteet säilyvät ennallaan.

## Riippumaton kieliarvio

Suomea käyttävän 3D-tulostajan arvio on tervetullut. Vertaa epäselvissä kohdissa
englanninkieliseen käyttöliittymään. Arvioi erityisesti tekninen merkitys,
luontevuus ja termien johdonmukaisuus. Käytämme esimerkiksi termejä
**tulostuslevy** (build plate), **tulostusalusta** (bed), **filamentti**,
**seinämä**, **täyttö**, **takaisinveto**, **virtauskerroin** ja
**pohjustustorni**. Brim, skirt, raft ja pressure advance ovat tarkoituksellisia
lainatermejä; ehdota muutosta, jos käytännön käyttökokemus tukee sitä.

Tarkista myös tekstien leikkautuminen, liian kapeat painikkeet, rivittyminen
ja odottamaton englanti. Koko käyttöliittymää ei tarvitse kääntää uudelleen.

## Palautteen malli

Palautteen voi lisätä yllä olevaan PR:ään tai välittää projektin ylläpitäjälle.
Poista kuvista tilitiedot, sarjanumerot ja muut yksityiset tiedot.

```text
Ohjelmaversio / lähdekoodiversio:
Windows ja näytön skaalaus:
Näkymä ja toiminnon vaiheet:
Nykyinen suomenkielinen teksti:
Englanninkielinen teksti (jos tarpeen):
Ehdotettu teksti tai ongelman kuvaus:
Kuvakaappaus (vapaaehtoinen):
Tarkistetut kohdat / testaamatta jääneet kohdat:
```

Linuxin käyttöliittymän manuaalista testausta ei tarvita.
