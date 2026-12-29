from openfisca_core.model_api import where
from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Domacnost


class dssp_rozhodny_prijem(Variable):
    value_type = float
    entity = Domacnost
    definition_period = MONTH
    label = "Rozhodný příjem pro DSSP"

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

        return (
            # Pracovní příjem vstupuje do součtu omezený zdola na nule, protože
            # podle § 4 odst. 3 zákona 151/2025 Sb. nelze žádný z příjmů snížit
            # o ztrátu z jiného druhu příjmů
            domacnost.sum(pracovni_prijmy_bez_nezaopat_deti)
            + suma_pro_domacnost("starobni_duchod")
            + suma_pro_domacnost("invalidni_vdovecky_sirotci_duchody")
            + suma_pro_domacnost("materska")
            + suma_pro_domacnost("nemocenska")
            + suma_pro_domacnost("odmena_pestouna")
            + suma_pro_domacnost("podpora_v_nezamestnanosti")
            + suma_pro_domacnost("rodicovsky_prispevek")
            + suma_pro_domacnost("vyzivne_na_deti")
            + suma_pro_domacnost("jine_prijmy")
        )
