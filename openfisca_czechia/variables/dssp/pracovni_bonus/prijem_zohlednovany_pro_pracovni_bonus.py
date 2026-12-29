from openfisca_core.model_api import where
from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Domacnost


class dssp_prijem_zohlednovany_pro_pracovni_bonus(Variable):
    value_type = float
    entity = Domacnost
    definition_period = MONTH
    label = "Příjem zohledňovaný pro pracovní bonus DSSP"

    def formula(domacnost, period, parameters):
        nezaopat_deti_v_domacnosti = domacnost.members("je_nezaopatrene_dite", period)

        # Příjmy ze závislé a samostatné výdělečné činnosti se nezaopatřeným dětem
        # nezapočítávají, jejich ostatní příjmy ano (§ 4 odst. 1 zákona 151/2025 Sb.)
        pracovni_prijmy_bez_nezaopat_deti = where(
            nezaopat_deti_v_domacnosti,
            0,
            domacnost.members("dssp_zapocitatelny_pracovni_prijem_osoby", period),
        )

        def suma_pro_domacnost(nazev_prijmove_promenne):
            return domacnost.sum(domacnost.members(nazev_prijmove_promenne, period))

        rodicovske_prispevky_osob = domacnost.members("rodicovsky_prispevek", period)
        osoby_s_navazujici_rodicovskou_na_materskou = domacnost.members(
            "navazuje_rodicovsky_prispevek_na_materskou", period
        )

        rodicovske_prispevky_jen_navazujici_na_materskou = where(
            osoby_s_navazujici_rodicovskou_na_materskou,
            rodicovske_prispevky_osob,
            0,
        )

        return (
            # Zohledňovaný příjem je částí rozhodného příjmu (§ 40 odst. 2 zákona
            # 151/2025 Sb.), takže pracovní příjem vstupuje do součtu stejně
            # omezený zdola na nule jako v rozhodném příjmu
            domacnost.sum(pracovni_prijmy_bez_nezaopat_deti)
            + suma_pro_domacnost("nemocenska")
            + suma_pro_domacnost("odmena_pestouna")
            + domacnost.sum(rodicovske_prispevky_jen_navazujici_na_materskou)
        )
