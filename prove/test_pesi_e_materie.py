"""Pesi dei voti, materia delle verifiche di chi fa anche educazione civica e ore settimanali per le assenze."""

import unittest
from datetime import date, timedelta

import orario
import parser as estrai
import stats


def _voto(valore, peso=1, materia="Telecomunicazioni", giorno=date(2026, 10, 1)):
    return {"datGiorno": giorno.isoformat(), "desMateria": materia, "valore": valore, "numMedia": peso}


class PesiTest(unittest.TestCase):
    def test_la_media_segue_i_pesi_del_registro(self):
        voti = estrai.voti({"voti": [_voto(6), _voto(6.5), _voto(7.5, peso=0.3)]})
        materia = stats.per_materia(voti)[0]
        self.assertEqual([v.peso for v in voti], [1, 1, 0.3])
        self.assertAlmostEqual(materia.media, 14.75 / 2.3)  # 6,41 come sul registro, non 6,67
        self.assertEqual((materia.numero, materia.peso), (3, 2.3))

    def test_un_sei_pieno_resta_sufficiente(self):
        voti = estrai.voti({"voti": [_voto(6, peso=0.3), _voto(6, peso=0.3), _voto(6, peso=0.5)]})
        materia = stats.per_materia(voti)[0]
        self.assertEqual(materia.media, 6.0)
        self.assertFalse(materia.insufficiente)

    def test_voto_necessario_con_i_pesi(self):
        # (5 × 0,5 + x) / 1,5 = 6 → x = 6,5
        self.assertEqual(stats.voto_necessario([5], pesi=[0.5]), 6.5)

    def test_peso_mancante_o_strano_vale_uno(self):
        voti = estrai.voti({"voti": [_voto(7, peso=None), _voto(7, peso="boh"), _voto(7, peso=True)]})
        self.assertEqual([v.peso for v in voti], [1, 1, 1])
        self.assertEqual(estrai.voti({"voti": [_voto(7, peso=0)]}), [])


def _dashboard(materie_docente, testo, registro=()):
    return {
        "listaMaterie": [
            {"materia": m, "abbreviazione": s}
            for s, m in (("TEL", "TELECOMUNICAZIONI"), ("ITA", "ITALIANO"), ("STO", "STORIA"), ("CIV", "EDUCAZIONE CIVICA"))
        ],
        "listaDocentiClasse": [{"pk": "d", "materie": list(materie_docente)}],
        "promemoria": [{"datGiorno": "2026-12-17", "desAnnotazioni": testo, "pkDocente": "d"}],
        "registro": [{"datGiorno": "2026-12-17", "materia": m, "pkDocente": "d"} for m in registro],
    }


class MateriaDeiPromemoriaTest(unittest.TestCase):
    def _materia(self, *argomenti, **opzioni):
        return estrai.promemoria(_dashboard(*argomenti, **opzioni))[0].materia

    def test_educazione_civica_non_si_aggiunge_alla_materia(self):
        self.assertEqual(self._materia(["TEL", "CIV"], "Verifica"), "Telecomunicazioni")

    def test_educazione_civica_se_il_testo_la_nomina(self):
        for testo in ("Verifica di educazione civica", "Interrogazione di ed. civica"):
            self.assertEqual(self._materia(["TEL", "CIV"], testo), "Educazione civica")

    def test_due_materie_vere_decide_la_lezione_di_quel_giorno(self):
        self.assertEqual(self._materia(["ITA", "STO", "CIV"], "Verifica", registro=["ITALIANO"]), "Italiano")
        self.assertEqual(self._materia(["ITA", "STO", "CIV"], "Verifica", registro=["ITALIANO", "STORIA"]), "Italiano / Storia")


def _settimane(*ore):
    """Lezioni del registro: una settimana per ogni numero, con quante ore."""
    lunedi = date(2026, 9, 14)
    return [
        estrai.Lezione(lunedi + timedelta(days=7 * s + i // 8), i % 8 + 1, "X", "")
        for s, quante in enumerate(ore)
        for i in range(quante)
    ]


class OreFirmateTest(unittest.TestCase):
    def test_vale_la_settimana_piena_non_quella_di_vacanza(self):
        self.assertEqual(orario.ore_firmate(_settimane(31, 32, 32, 14)), 32)

    def test_una_settimana_con_ore_in_piu_non_conta(self):
        self.assertEqual(orario.ore_firmate(_settimane(32, 32, 38)), 32)

    def test_troppo_poco_per_saperlo(self):
        self.assertIsNone(orario.ore_firmate(_settimane(4, 6)))
        self.assertIsNone(orario.ore_firmate([]))


if __name__ == "__main__":
    unittest.main()
