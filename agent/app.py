import sqlite3
from contextlib import closing


def fazer_login(usuario: str, senha: str) -> str:
    """Valida credenciais usando parâmetros SQL, não interpolação de strings."""
    query = "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1"

    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        resultado = conexao.execute(query, (usuario, senha)).fetchone()

    if resultado is not None:
        return "Acesso permitido!"
    return "Acesso negado."
