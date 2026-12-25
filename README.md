# Schoorsteen 'de Spiritus' (Nedalco), Bergen op Zoom – FreeCAD-model

<a href="https://nelleke-3d-modelleke.github.io/nedalco-schoorsteen/"><img src="https://raw.githubusercontent.com/nelleke-3d-modelleke/.github/main/profile/beeld/logo.png" align="right" width="130" alt="Nelleke 3D Modelleke"></a>

**[Vlieg rond dit model in je browser](https://nelleke-3d-modelleke.github.io/nedalco-schoorsteen/)**

![nedalco-schoorsteen](renders/geheel.png)


Fabrieksschoorsteen uit 1938 (Canoy-Herfkens, Venlo) van de Zuid-Nederlandsche Spiritusfabriek, later Nedalco. Staalkroon met blauwe verlichting uit 2011. Spirituslaan.

**Let op:** gevraagd was de schoorsteen van de oude gasfabriek. Die fabriek (1858, achter Zuidzijde Haven 29-35, aan de Van Konijnenburgweg) is in 1975 gesloopt ([bestemmingsplan Bergs Licht](https://ruimtelijkeplannen.nl/documents/NL.IMRO.0748.BP0220-0301/t_NL.IMRO.0748.BP0220-0301.pdf)); van een schoorsteen daarvan is geen foto of maat gevonden. Dit is de fabrieksschoorsteen die er nog staat.

- `model/Nedalco_Schoorsteen.FCStd` – mm, x = oost, y = noord, z = 0 = maaiveld (NAP + 4,75 m), oorsprong = hart schoorsteen.
- `scripts/`: `bouw.sh`, `inkleuren.py`, `renders.sh`, `controle_hoogte.py`.

## Bronnen
- [BOEi: project](https://www.boei.nl/projecten/nedalco/) en [artikel](https://www.boei.nl/mensen-vertellen/schoorsteen-wordt-landmark-in-nieuwe-woonwijk/) (voet 5,62 m buitenwerks, 2,60 m binnenwerks)
- [Bijlage cultuurhistorie](https://www.ruimtelijkeplannen.nl/documents/NL.IMRO.0748.UP189L-0301/b_NL.IMRO.0748.UP189L-0301_bijlage8.pdf), [Full AVL: verlichting](https://www.fullavl.nl/showcases/nedalco-schoorsteen-bergen-op-zoom/)
- Foto's in `referentie/`: Commons/RCE (CC BY-SA 4.0), BOEi en Open Monumentendag (auteursrecht bij de makers, alleen voor eigen gebruik). PDOK: laser en luchtfoto.

## Maten
- Top 70,7 m boven het huidige maaiveld (laser). De bronnen noemen 75 m; het verschil is niet verklaard, het terrein is wel opgehoogd.
- Metselwerk tot 55,7 m + 15 m staal; straal voet 2,81 m, schachttop 1,65 m (foto, klopt met de laser).

## Aangenomen
- Hoogte van de voetplint (3,0 m), bandafstand (1,35 m), plaats van de deur, precieze schoren in de kroon, ladder (alleen onderste 15 m), antennes (teruggerekend uit de luchtfoto).

## Licentie
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): vrij te gebruiken en aan te passen met naamsvermelding (*nelleke-3d-modelleke*), niet commercieel. Gemaakt met hulp van Claude.

Uitgezonderd zijn gegevens van anderen, die hun eigen voorwaarden houden: hoogtekaart AHN en BAG (open data), luchtfoto's van Beeldmateriaal.nl via PDOK (CC BY 4.0, uitsnede) en buurpanden 3DBAG (CC BY 4.0, 3D geoinformation / 3DGI).

De foto's in `referentie/` zijn niet opgenomen, omdat de rechten bij de makers liggen.

## Bijwerken
Het FreeCAD-bestand in `model/` is de bron. Na een push leest GitHub het opnieuw in en werkt het de [pagina op de site](https://nelleke-3d-modelleke.github.io/nedalco-schoorsteen/) bij, met de 3D-weergave. De beelden in `renders/` maak je zelf opnieuw met de [tooling](https://github.com/nelleke-3d-modelleke/tooling) (`scene`, daarna `render` of `renders`); FreeCAD en Blender zitten daarin. Let op: `bouw` maakt het model opnieuw uit de scripts en overschrijft wijzigingen die met de hand in FreeCAD zijn gedaan.
