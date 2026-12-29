import numpy as np

from openfisca_core.model_api import where
from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba


class odvod_socialniho_pojisteni_zamestnance_ze_zamestnani_1(Variable):
    value_type = float
    entity = Osoba
    definition_period = MONTH
    label = "Výše odvodu sociálního pojištění zaměstnance z prvního zaměstnání"

    def formula(osoba, period, parameters):
        povinnost_odvodu = osoba(
            "povinnost_odvodu_socialniho_pojisteni_ze_zamestnani_1", period
        )
        hruby_prijem = osoba("hruby_prijem_ze_zamestnani_1", period)
        pobira_starobni_duchod = osoba("starobni_duchod", period) > 0

        sazby = parameters(period).socialni_pojisteni.sazby

        # Pojistné i sleva se zaokrouhlují na koruny nahoru, každé zvlášť (§ 7 odst. 3
        # a § 7e odst. 1 zákona č. 589/1992 Sb.). Nejdřív děláme round na 2 desetinná
        # místa, aby se odstranily artefakty po násobení Python float čísel
        pojistne = np.ceil(np.round(hruby_prijem * sazby.sazba_zamestnance, decimals=2))
        sleva = np.ceil(
            np.round(hruby_prijem * sazby.sleva_pro_starobni_duchodce, decimals=2)
        )

        # Zjednodušení modelu: slevu dostává každý zaměstnanec, který pobírá starobní
        # důchod. Podle § 7d odst. 1 zákona č. 589/1992 Sb. musí navíc dosáhnout
        # důchodového věku a mít nárok na výplatu důchodu v plné výši po celý měsíc
        # a podle § 7e odst. 2 a 3 musí o slevu požádat zaměstnavatele a splnění
        # podmínek mu prokázat. Tyto skutečnosti model nezná.
        pojistne_po_sleve = where(pobira_starobni_duchod, pojistne - sleva, pojistne)

        return where(povinnost_odvodu, pojistne_po_sleve, 0.0)
