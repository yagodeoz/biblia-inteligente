"""
Mapas canónicos OSIS y nombres en español para la Biblia.
"""

# Orden canónico de los libros con códigos OSIS y nombres en español
OSIS_BOOKS = [
    # Antiguo Testamento - Pentateuco
    {"osis": "Gen", "es": "Génesis", "testament": "AT"},
    {"osis": "Exod", "es": "Éxodo", "testament": "AT"},
    {"osis": "Lev", "es": "Levítico", "testament": "AT"},
    {"osis": "Num", "es": "Números", "testament": "AT"},
    {"osis": "Deut", "es": "Deuteronomio", "testament": "AT"},
    # Históricos
    {"osis": "Josh", "es": "Josué", "testament": "AT"},
    {"osis": "Judg", "es": "Jueces", "testament": "AT"},
    {"osis": "Ruth", "es": "Rut", "testament": "AT"},
    {"osis": "1Sam", "es": "1 Samuel", "testament": "AT"},
    {"osis": "2Sam", "es": "2 Samuel", "testament": "AT"},
    {"osis": "1Kgs", "es": "1 Reyes", "testament": "AT"},
    {"osis": "2Kgs", "es": "2 Reyes", "testament": "AT"},
    {"osis": "1Chr", "es": "1 Crónicas", "testament": "AT"},
    {"osis": "2Chr", "es": "2 Crónicas", "testament": "AT"},
    {"osis": "Ezra", "es": "Esdras", "testament": "AT"},
    {"osis": "Neh", "es": "Nehemías", "testament": "AT"},
    {"osis": "Esth", "es": "Ester", "testament": "AT"},
    # Poéticos y Sapienciales
    {"osis": "Job", "es": "Job", "testament": "AT"},
    {"osis": "Ps", "es": "Salmos", "testament": "AT"},
    {"osis": "Prov", "es": "Proverbios", "testament": "AT"},
    {"osis": "Eccl", "es": "Eclesiastés", "testament": "AT"},
    {"osis": "Song", "es": "Cantares", "testament": "AT"},
    # Profetas Mayores
    {"osis": "Isa", "es": "Isaías", "testament": "AT"},
    {"osis": "Jer", "es": "Jeremías", "testament": "AT"},
    {"osis": "Lam", "es": "Lamentaciones", "testament": "AT"},
    {"osis": "Ezek", "es": "Ezequiel", "testament": "AT"},
    {"osis": "Dan", "es": "Daniel", "testament": "AT"},
    # Profetas Menores
    {"osis": "Hos", "es": "Oseas", "testament": "AT"},
    {"osis": "Joel", "es": "Joel", "testament": "AT"},
    {"osis": "Amos", "es": "Amós", "testament": "AT"},
    {"osis": "Obad", "es": "Abdías", "testament": "AT"},
    {"osis": "Jonah", "es": "Jonás", "testament": "AT"},
    {"osis": "Mic", "es": "Miqueas", "testament": "AT"},
    {"osis": "Nah", "es": "Nahúm", "testament": "AT"},
    {"osis": "Hab", "es": "Habacuc", "testament": "AT"},
    {"osis": "Zeph", "es": "Sofonías", "testament": "AT"},
    {"osis": "Hag", "es": "Hageo", "testament": "AT"},
    {"osis": "Zech", "es": "Zacarías", "testament": "AT"},
    {"osis": "Mal", "es": "Malaquías", "testament": "AT"},
    # Nuevo Testamento - Evangelios
    {"osis": "Matt", "es": "Mateo", "testament": "NT"},
    {"osis": "Mark", "es": "Marcos", "testament": "NT"},
    {"osis": "Luke", "es": "Lucas", "testament": "NT"},
    {"osis": "John", "es": "Juan", "testament": "NT"},
    {"osis": "Acts", "es": "Hechos", "testament": "NT"},
    # Epístolas Paulinas
    {"osis": "Rom", "es": "Romanos", "testament": "NT"},
    {"osis": "1Cor", "es": "1 Corintios", "testament": "NT"},
    {"osis": "2Cor", "es": "2 Corintios", "testament": "NT"},
    {"osis": "Gal", "es": "Gálatas", "testament": "NT"},
    {"osis": "Eph", "es": "Efesios", "testament": "NT"},
    {"osis": "Phil", "es": "Filipenses", "testament": "NT"},
    {"osis": "Col", "es": "Colosenses", "testament": "NT"},
    {"osis": "1Thess", "es": "1 Tesalonicenses", "testament": "NT"},
    {"osis": "2Thess", "es": "2 Tesalonicenses", "testament": "NT"},
    {"osis": "1Tim", "es": "1 Timoteo", "testament": "NT"},
    {"osis": "2Tim", "es": "2 Timoteo", "testament": "NT"},
    {"osis": "Titus", "es": "Tito", "testament": "NT"},
    {"osis": "Phlm", "es": "Filemón", "testament": "NT"},
    {"osis": "Heb", "es": "Hebreos", "testament": "NT"},
    # Epístolas Generales
    {"osis": "Jas", "es": "Santiago", "testament": "NT"},
    {"osis": "1Pet", "es": "1 Pedro", "testament": "NT"},
    {"osis": "2Pet", "es": "2 Pedro", "testament": "NT"},
    {"osis": "1John", "es": "1 Juan", "testament": "NT"},
    {"osis": "2John", "es": "2 Juan", "testament": "NT"},
    {"osis": "3John", "es": "3 Juan", "testament": "NT"},
    {"osis": "Jude", "es": "Judas", "testament": "NT"},
    {"osis": "Rev", "es": "Apocalipsis", "testament": "NT"},
]

# Mapa de nombres españoles a OSIS (incluye variantes comunes)
ES_TO_OSIS = {
    # Antiguo Testamento
    "génesis": "Gen", "genesis": "Gen", "gen": "Gen", "gn": "Gen",
    "éxodo": "Exod", "exodo": "Exod", "ex": "Exod", "exo": "Exod",
    "levítico": "Lev", "levitico": "Lev", "lev": "Lev", "lv": "Lev",
    "números": "Num", "numeros": "Num", "num": "Num", "nm": "Num",
    "deuteronomio": "Deut", "deut": "Deut", "dt": "Deut",
    "josué": "Josh", "josue": "Josh", "jos": "Josh",
    "jueces": "Judg", "jue": "Judg", "jc": "Judg",
    "rut": "Ruth", "rt": "Ruth",
    "1 samuel": "1Sam", "1samuel": "1Sam", "1sam": "1Sam", "1sm": "1Sam",
    "2 samuel": "2Sam", "2samuel": "2Sam", "2sam": "2Sam", "2sm": "2Sam",
    "1 reyes": "1Kgs", "1reyes": "1Kgs", "1kgs": "1Kgs", "1re": "1Kgs",
    "2 reyes": "2Kgs", "2reyes": "2Kgs", "2kgs": "2Kgs", "2re": "2Kgs",
    "1 crónicas": "1Chr", "1cronicas": "1Chr", "1chr": "1Chr", "1cr": "1Chr",
    "2 crónicas": "2Chr", "2cronicas": "2Chr", "2chr": "2Chr", "2cr": "2Chr",
    "esdras": "Ezra", "esd": "Ezra", "ezr": "Ezra",
    "nehemías": "Neh", "nehemias": "Neh", "neh": "Neh",
    "ester": "Esth", "est": "Esth",
    "job": "Job", "jb": "Job",
    "salmos": "Ps", "salmo": "Ps", "sal": "Ps", "ps": "Ps",
    "proverbios": "Prov", "prov": "Prov", "pr": "Prov",
    "eclesiastés": "Eccl", "eclesiastes": "Eccl", "eccl": "Eccl", "ec": "Eccl",
    "cantares": "Song", "cantar de los cantares": "Song", "cant": "Song", "cnt": "Song",
    "isaías": "Isa", "isaias": "Isa", "isa": "Isa", "is": "Isa",
    "jeremías": "Jer", "jeremias": "Jer", "jer": "Jer", "je": "Jer",
    "lamentaciones": "Lam", "lam": "Lam",
    "ezequiel": "Ezek", "eze": "Ezek", "ez": "Ezek",
    "daniel": "Dan", "dan": "Dan", "dn": "Dan",
    "oseas": "Hos", "os": "Hos",
    "joel": "Joel", "jl": "Joel",
    "amós": "Amos", "amos": "Amos", "am": "Amos",
    "abdías": "Obad", "abdias": "Obad", "abd": "Obad",
    "jonás": "Jonah", "jonas": "Jonah", "jon": "Jonah",
    "miqueas": "Mic", "miq": "Mic", "mi": "Mic",
    "nahúm": "Nah", "nahum": "Nah", "nah": "Nah",
    "habacuc": "Hab", "hab": "Hab",
    "sofonías": "Zeph", "sofonias": "Zeph", "sof": "Zeph",
    "hageo": "Hag", "hag": "Hag", "hg": "Hag",
    "zacarías": "Zech", "zacarias": "Zech", "zac": "Zech",
    "malaquías": "Mal", "malaquias": "Mal", "mal": "Mal",
    # Nuevo Testamento
    "mateo": "Matt", "mat": "Matt", "mt": "Matt",
    "marcos": "Mark", "mar": "Mark", "mc": "Mark", "mk": "Mark",
    "lucas": "Luke", "luc": "Luke", "lk": "Luke",
    "juan": "John", "jn": "John",
    "hechos": "Acts", "hch": "Acts", "act": "Acts",
    "romanos": "Rom", "rom": "Rom", "ro": "Rom",
    "1 corintios": "1Cor", "1corintios": "1Cor", "1cor": "1Cor", "1co": "1Cor",
    "2 corintios": "2Cor", "2corintios": "2Cor", "2cor": "2Cor", "2co": "2Cor",
    "gálatas": "Gal", "galatas": "Gal", "gal": "Gal", "ga": "Gal",
    "efesios": "Eph", "efe": "Eph", "ef": "Eph",
    "filipenses": "Phil", "fil": "Phil", "flp": "Phil",
    "colosenses": "Col", "col": "Col",
    "1 tesalonicenses": "1Thess", "1tesalonicenses": "1Thess", "1thess": "1Thess", "1ts": "1Thess",
    "2 tesalonicenses": "2Thess", "2tesalonicenses": "2Thess", "2thess": "2Thess", "2ts": "2Thess",
    "1 timoteo": "1Tim", "1timoteo": "1Tim", "1tim": "1Tim", "1ti": "1Tim",
    "2 timoteo": "2Tim", "2timoteo": "2Tim", "2tim": "2Tim", "2ti": "2Tim",
    "tito": "Titus", "tit": "Titus",
    "filemón": "Phlm", "filemon": "Phlm", "flm": "Phlm",
    "hebreos": "Heb", "heb": "Heb",
    "santiago": "Jas", "stg": "Jas", "sant": "Jas",
    "1 pedro": "1Pet", "1pedro": "1Pet", "1pet": "1Pet", "1pe": "1Pet",
    "2 pedro": "2Pet", "2pedro": "2Pet", "2pet": "2Pet", "2pe": "2Pet",
    "1 juan": "1John", "1juan": "1John", "1jn": "1John",
    "2 juan": "2John", "2juan": "2John", "2jn": "2John",
    "3 juan": "3John", "3juan": "3John", "3jn": "3John",
    "judas": "Jude", "jud": "Jude",
    "apocalipsis": "Rev", "apoc": "Rev", "ap": "Rev", "rev": "Rev",
}

# Mapa de testamentos
TESTAMENT_MAP = {book["osis"]: book["testament"] for book in OSIS_BOOKS}

# Mapa de OSIS a nombres españoles
OSIS_TO_ES = {book["osis"]: book["es"] for book in OSIS_BOOKS}


def normalize_book_name(name: str) -> str | None:
    """
    Normaliza un nombre de libro a su código OSIS.
    """
    normalized = name.lower().strip()
    return ES_TO_OSIS.get(normalized)


def get_book_testament(osis: str) -> str | None:
    """
    Retorna 'AT' o 'NT' para un código OSIS dado.
    """
    return TESTAMENT_MAP.get(osis)


def get_book_spanish_name(osis: str) -> str | None:
    """
    Retorna el nombre en español de un libro dado su código OSIS.
    """
    return OSIS_TO_ES.get(osis)


