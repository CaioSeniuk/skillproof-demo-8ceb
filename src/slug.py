"""Etapa 2: slug."""


def slugify(text: str, separator: str) -> str:
    """Devolve `text` em minúsculas, sem espaços nas pontas e com cada sequência de espaços
    trocada por `separator`."""
    texto = text.lower().strip()
    return re.sub(r" +", lambda _: separator, texto)