"""
Script om te checken of mijn development omgeving klaar is om mee te werken.

        Stap 1: Haal alle Python paketten op en check de versie nummers
        Stap 2: Haal de vereisten op en maak er een dict van
        Stap 3: Controleer de pakketten en de vereisten

Auteur & Datawetenschapper: Mattias Felix Moens
Laatste update: 29 september 2026
"""

# Importeer standaard Python bibliotheken
import platform
import sys
from importlib.metadata import PackageNotFoundError, import_module, version as get_version
from os.path import dirname, exists, join, realpath
from packaging.version import parse as version_parse
from packaging.requirements import Requirement
from packaging.specifiers import SpecifierSet

# Check welke versie van Python draait
if version_parse(platform.python_version()) < version_parse("3.9"):
    print("[FAIL] Voor dit project is Python versie 3.9 of nieuwer nodig. Nu draait versie %s" % sys.version)
else:
    print("[OK] Je Python versie is %s" % platform.python_version())


# Stap 1: Haal alle Python paketten op en check de versie nummers
def haal_python_pakketten_op(pakket):
    """
        Deze functie haalt een Python dictionary op met daarin een mapping
        van de pakketnaam (in kleine letters) en de versie die is geïnstalleerd.
    """
    OVERSCHRIJF_PAKKETTEN_MODULES = {
        "tensorflow-cpu": ["tensorflow", "tensorflow_cpu"],
    }
    resultaat = {}
    for p in pakket:
        naam_modules = OVERSCHRIJF_PAKKETTEN_MODULES.get(p.lower(), [p])
        gevonden_versie = None
        for naam_module in naam_modules:
            try:
                geimporteerd = import_module(naam_module)
                gevonden_versie = getattr(geimporteerd, "__version__", None)
                if gevonden_versie is None:
                    try:
                        gevonden_versie = get_version(naam_module)
                    except PackageNotFoundError:
                        gevonden_versie = None
                if gevonden_versie is not None:
                    break  # Stop als er een versie is
            except ImportError:
                # Verander hyphens met onderliggend streepje.
                alternatieve_module = naam_module.replace("-", "_")
                if alternatieve_module != naam_module:
                    try:
                        geimporteerd = import_module(alternatieve_module)
                        gevonden_versie = getattr(geimporteerd, "__version__", None)
                        if gevonden_versie is None:
                            try:
                                gevonden_versie = get_version(alternatieve_module)
                            except PackageNotFoundError:
                                gevonden_versie = None
                        if gevonden_versie is not None:
                            break
                    except ImportError:
                        continue
                continue
        if gevonden_versie is None:
            gevonden_versie = "0.0"
        resultaat[p.lower()] = gevonden_versie
    return resultaat


# Stap 2: Haal de vereisten op en maak er een dict van
def haal_vereisten_op_en_maak_een_dict():
    """
        Deze functie maakt van het bestandje requirements.txt een Python dictionary en mapt pakket namen (kleine letters)
        met een specifieke string (e.g. ">=2.18.0,<3.0"). Het gebruikt de Requirement class van
        packaging.requirements.
    """

    # Maak de paden aan
    PROJECT_PAD = dirname(realpath(__file__))
    PROJECT_PAD_TWEE_NAAR_BOVEN = dirname(dirname(PROJECT_PAD))
    VEREISTEN_BESTAND = join(PROJECT_PAD_TWEE_NAAR_BOVEN, "vereisten.txt")
    if not exists(VEREISTEN_BESTAND):
        VEREISTEN_BESTAND = join(PROJECT_PAD, "vereisten.txt")

    vereisten = {}
    with open(VEREISTEN_BESTAND) as f:
        for lijn in f:
            # Verwijder commentaar en witruimtes
            # Dit splits bij de eerste '#' en neemt het deel ervoor.
            lijn = lijn.split("#", 1)[0].strip()
            if not lijn:
                continue
            try:
                vereiste = Requirement(lijn)
            except Exception as e:
                print(f"Sla over vanwege error: {lijn} ({e})")
                continue
            # Controleer of de maker er is
            if vereiste.marker is not None and not vereiste.marker.evaluate():
                continue
            # Sla pakket op met de bijbehorende versie
            spec = str(vereiste.specifier) if vereiste.specifier else ">=0"
            vereisten[vereiste.name.lower()] = spec
    return vereisten


# Stap 3: Controleer de pakketten en de vereisten
def controleer_pakketten(vereisten):
    """
        Deze functie controleert of de geïnstalleerde versies van
        de pakketten kloppen met de vereisten.
    """
    geinstalleerd = haal_python_pakketten_op(vereisten.keys())
    for pakket_naam, specificatie in vereisten.items():
        specificaties = SpecifierSet(specificatie)
        daadwerkelijke_versie = geinstalleerd.get(pakket_naam, "0.0")
        if daadwerkelijke_versie == "N/A":
            continue
        daadwerkelijke_versie_aangepast = version_parse(daadwerkelijke_versie)

        # Als de geïnstalleerde versie een pre-release is, moet dit goedgekeurd worden in de specificaties.
        if daadwerkelijke_versie_aangepast.is_prerelease:
            specificaties.prereleases = True
        if daadwerkelijke_versie_aangepast not in specificaties:
            print(f"[FAIL] {pakket_naam} {daadwerkelijke_versie_aangepast}, installeer de juiste versie {specificaties}")
        else:
            print(f"[OK] {pakket_naam} {daadwerkelijke_versie_aangepast}")


def main():
    vereisten = haal_vereisten_op_en_maak_een_dict()
    controleer_pakketten(vereisten)


if __name__ == "__main__":
    main()