## 3.0.1

* údaj, zda jsou všechny osoby v domácnosti zranitelné v rámci DSSP, vrací API jako `true`/`false` místo `1.0`/`0.0`

## 3.0.0

* **nekompatibilní změna:** místo údaje, zda má osoba průkaz ZTP/P, se nově zadává druh průkazu osoby se zdravotním postižením (bez průkazu, TP, ZTP nebo ZTP/P)
* mateřská se započítává do příjmu zohledňovaného pro pracovní bonus DSSP (§ 40 odst. 2 písm. c) zákona č. 151/2025 Sb.)
* určení, zda za osobu platí zdravotní pojištění stát, rozlišuje zaměstnané a nezaměstnané (§ 7 zákona č. 48/1997 Sb.) a nově zahrnuje uchazeče o zaměstnání, příjemce příspěvku na péči ve stupni II až IV, pečovatele, osoby s invaliditou 3. stupně, rodiče pečující o dítě do 7 let a osoby s dítětem v pěstounské péči nebo svěřenectví do 2 let, u nezaměstnaných i příjemce nemocenské, osoby v důchodovém věku a prezenční doktorandy
* doplatek do minimálního zdravotního pojištění neplatí ani držitelé průkazu ZTP a osoby v důchodovém věku (§ 3 odst. 8 zákona č. 592/1992 Sb.)
* model nově určuje, zda osoba dosáhla důchodového věku, zjednodušeně od 65 let, údaj jde zadat i ručně

## 2.2.0

* zaměstnanci se starobním důchodem mají slevu 6,5 % na sociálním pojištění (§ 7d a § 7e zákona č. 589/1992 Sb.), model předpokládá, že ji využívají všichni

## 2.1.0

Opravy DSSP:

* částka za tuhá paliva je 1,4násobná, pokud jsou všichni členové domácnosti zranitelní
* domácnost bez zranitelné a pracovně aktivní osoby má nulové náklady na bydlení, a tedy i nulovou dávku
* složka na živobytí nemůže být záporná a snižovat ostatní složky dávky
* nezaopatřeným dětem se do rozhodného příjmu nezapočítává jen pracovní příjem, ostatní příjmy (např. sirotčí důchod nebo výživné) se započítávají

## 2.0.1

* Příklady v README pro leden 2027

## 2.0.0

* Update openfisca-core na verzi 46
* Podpora Pythonu 3.14 a 3.15
* Podpora numpy 2.5 a novějších
* Konec podpory Pythonu 3.9 a 3.10, nejnižší podporovaná verze je 3.11

## 1.1.0

Legislativa pro rok 2027:

* minimální mzda 24 900 Kč
* průměrná hrubá mzda 51 663 Kč
* pojistné samoplátce zdravotního pojištění 3 362 Kč
* hranice pro odvody 12 500 Kč u DPP a 5 000 Kč u DPČ
* příjmy z dohod pod hranicí se daní zálohou místo srážky (zákon č. 360/2025 Sb.)
* sleva na studenta 335 Kč měsíčně (zákon č. 180/2026 Sb.)
* normativní nájemné DSSP podle okresů pro rok 2027 (sdělení č. 284/2026 Sb.)
* změna výpočtu základní nezabavitelné částky, nově 14 778 Kč, a hranice pro srážky bez omezení, nově 32 840 Kč (nařízení vlády č. 297/2026 Sb.)

Opravy:

* existenční minimum 3 130 Kč od 1. 10. 2026
* slevy na dani a daňový bonus se počítají jen u zaměstnavatele s podepsaným prohlášením
* daňové zvýhodnění na dítě jen do dovršení 26 let
* pečující rodič je zranitelný jen do dovršení 4, resp. 15 let dítěte (do září 2026 7 let)

## 1.0.1

* Změna development status z Alpha na Production/Stable

## 1.0.0

* DSSP dle legislativy k 1.10.2026 (normativy dle okresů, vyšší životní minima)
* daň z příjmu a odvody na sociální a zdravotní pojištění z až 3 zaměstnání
* exekuční a insolvenční srážky

## 0.1.2

* Updatované description v pyproject.toml

## 0.1.1

* Updatované README.md

## 0.1.0

První verze modelu obsahující:
* celý výpočet DSSP podle aktuálně platné legislativy (červenec 2026)
* daň z přijmu fyzických osob
