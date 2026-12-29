import numpy as np

from openfisca_core.model_api import where
from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba
from openfisca_czechia.variables.nepracovni_prijmy_osob.stupen_zavislosti_prispevku_na_peci import (
    StupenZavislostiPrispevkuNaPeci,
)
from openfisca_czechia.variables.pracovni_prijmy_osob.zamestnani_sdilena_logika.indexy_zamestnani import (
    INDEXY_ZAMESTNANI,
)
from openfisca_czechia.variables.stupen_invalidity import StupenInvalidity


class plati_stat_zdravotni_pojisteni(Variable):
    value_type = bool
    entity = Osoba
    label = "Zda stát platí za osobu zdravotní pojištění"
    definition_period = MONTH
    default_value = False
    documentation = """
    Osoby, za které platí pojistné stát, vyjmenovává § 7 odst. 1 zákona č. 48/1997 Sb.
    Jen některé z těchto důvodů platí podle odst. 2 i pro zaměstnance, vzorec má proto
    dvě větve. Zaměstnancem je ten, komu aspoň z jednoho zaměstnání vzniká povinnost
    odvodu zdravotního pojištění, ne tedy člověk jen s dohodou pod hranicí příjmu.

    Model předpokládá, že:

    1. důvod trvá po celý kalendářní měsíc,
    2. rodič péči o malé dítě oznámil zdravotní pojišťovně (písm. k)),
    3. doktorand studuje poprvé a ve standardní době studia (písm. r)),
    4. osoba v důchodovém věku nepobírá důchod z ciziny vyšší než minimální mzda
       (písm. j)).

    Nepokrývá:

    1. člena domácnosti, která pobírá složku na živobytí DSSP (písm. f)). Složka závisí
       na čistém pracovním příjmu a ten přes doplatek do minimálního pojistného zpátky
       na této proměnné, takže by vznikla cyklická závislost,
    2. vzácnější důvody, pro které model nemá vstupy, např. vazbu nebo výkon trestu
       (písm. h)), předdůchod (písm. q)) nebo pěstouny s nárokem na odměnu pěstouna
       k 31. 12. 2021 (písm. s)).
    """

    def formula(osoba, period, parameters):
        je_zamestnancem = False
        for index in INDEXY_ZAMESTNANI:
            je_zamestnancem = je_zamestnancem | osoba(
                f"povinnost_odvodu_zdravotniho_pojisteni_ze_zamestnani_{index}", period
            )

        #
        # Větev 1: důvody, které podle § 7 odst. 2 platí i pro zaměstnance
        #

        # Písm. a)
        je_nezaopatrene_dite = osoba("je_nezaopatrene_dite", period)

        # Písm. b)
        ma_duchod = (osoba("starobni_duchod", period) > 0) | (
            osoba("invalidni_vdovecky_sirotci_duchody", period) > 0
        )

        # Písm. c) a d)
        ma_rodicovsky_prispevek = osoba("rodicovsky_prispevek", period) > 0
        ma_materskou = osoba("materska", period) > 0

        # Písm. e)
        je_uchazec_o_zamestnani = osoba("je_registrovana_na_uradu_prace", period)

        # Písm. g)
        ma_prispevek_na_peci_ve_stupni_2_az_4 = (
            osoba("prispevek_na_peci", period) > 0
        ) & (
            osoba("stupen_zavislosti_prispevku_na_peci", period)
            != StupenZavislostiPrispevkuNaPeci.stupen_1
        )
        je_pecovatel = osoba("pecovatel_uvedeny_v_prispevku_na_peci", period)

        # Písm. j), část o invaliditě
        je_invalidni_ve_3_stupni = (
            osoba("stupen_invalidity", period) == StupenInvalidity.stupen_3
        )

        # Písm. k)
        vek_nejmladsiho_ditete_v_domacnosti = osoba.domacnost.min(
            where(
                osoba.domacnost.members("je_nezaopatrene_dite", period),
                osoba.domacnost.members("vek", period),
                np.iinfo(np.int32).max,
            )
        )
        vekova_hranice_ditete = parameters(
            period
        ).zdravotni_pojisteni.vekova_hranice_ditete_pro_pojistne_hrazene_statem
        pecuje_o_male_dite = osoba("je_rodic_pecujici_o_dite", period) & (
            vek_nejmladsiho_ditete_v_domacnosti < vekova_hranice_ditete
        )

        # Písm. t)
        ma_dite_v_pestounske_peci_nebo_sverenectvi = (
            osoba("prispevek_na_uhradu_potreb_na_dite", period) > 0
        ) & osoba("ma_sverene_dite_do_pece_max_2_roky", period)

        plati_stat_za_zamestnance = (
            je_nezaopatrene_dite
            | ma_duchod
            | ma_rodicovsky_prispevek
            | ma_materskou
            | je_uchazec_o_zamestnani
            | ma_prispevek_na_peci_ve_stupni_2_az_4
            | je_pecovatel
            | je_invalidni_ve_3_stupni
            | pecuje_o_male_dite
            | ma_dite_v_pestounske_peci_nebo_sverenectvi
        )

        #
        # Větev 2: nezaměstnaní, u kterých se k důvodům z větve 1 přidávají další
        #

        # Písm. i)
        ma_nemocenskou = osoba("nemocenska", period) > 0

        # Písm. j), část o důchodovém věku
        ma_duchodovy_vek = osoba("ma_dle_veku_narok_na_starobni_duchod", period)

        # Písm. r)
        je_doktorand = osoba("studuje_prezencni_doktorsky_program", period)

        plati_stat_za_nezamestnaneho = (
            plati_stat_za_zamestnance | ma_nemocenskou | ma_duchodovy_vek | je_doktorand
        )

        return where(
            je_zamestnancem, plati_stat_za_zamestnance, plati_stat_za_nezamestnaneho
        )
