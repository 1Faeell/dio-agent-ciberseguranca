import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing
from pathlib import Path


DB_PATH = Path(__file__).with_name("banco_de_dados.db")
HASH_ALGORITHM = "pbkdf2_sha256"
PBKDF2_ITERATIONS = 600_000
MIN_ACCEPTED_ITERATIONS = 100_000
MAX_ACCEPTED_ITERATIONS = 2_000_000
SALT_BYTES = 16
HASH_BYTES = 32


def criar_hash_senha(senha: str) -> str:
    """Cria hash PBKDF2 com salt aleatório para gravar em usuarios.password."""
    if not isinstance(senha, str) or not senha:
        raise ValueError("A senha deve ser uma string não vazia.")

    salt = secrets.token_bytes(SALT_BYTES)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt,
        PBKDF2_ITERATIONS,
        dklen=HASH_BYTES,
    )
    return f"{HASH_ALGORITHM}${PBKDF2_ITERATIONS}${salt.hex()}${digest.hex()}"


def verificar_senha(senha: str, senha_armazenada: str) -> bool:
    """Verifica hashes PBKDF2 sem comparação vulnerável a timing."""
    if not isinstance(senha, str) or not isinstance(senha_armazenada, str):
        return False

    try:
        algoritmo, iteracoes_texto, salt_hex, digest_hex = senha_armazenada.split("$")
        iteracoes = int(iteracoes_texto)
        salt = bytes.fromhex(salt_hex)
        digest_armazenado = bytes.fromhex(digest_hex)
    except (ValueError, TypeError):
        return False

    if (
        algoritmo != HASH_ALGORITHM
        or not MIN_ACCEPTED_ITERATIONS <= iteracoes <= MAX_ACCEPTED_ITERATIONS
        or len(salt) != SALT_BYTES
        or len(digest_armazenado) != HASH_BYTES
    ):
        return False

    digest_calculado = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt,
        iteracoes,
        dklen=HASH_BYTES,
    )
    return hmac.compare_digest(digest_calculado, digest_armazenado)


def migrar_senhas_legadas() -> int:
    """Converte senhas em texto puro da tabela existente para hashes PBKDF2.

    Execute uma vez, em janela de manutenção, antes de ativar a autenticação
    por hash. A tabela usuarios deve ser uma tabela SQLite comum com a coluna
    password existente.
    """
    with closing(sqlite3.connect(DB_PATH)) as conexao:
        registros = conexao.execute(
            "SELECT rowid, password FROM usuarios"
        ).fetchall()

        atualizacoes = []
        for rowid, senha_antiga in registros:
            if not isinstance(senha_antiga, str) or senha_antiga.startswith(
                f"{HASH_ALGORITHM}$"
            ):
                continue
            atualizacoes.append(
                (criar_hash_senha(senha_antiga), rowid, senha_antiga)
            )

        migradas = 0
        with conexao:
            for hash_senha, rowid, senha_antiga in atualizacoes:
                cursor = conexao.execute(
                    "UPDATE usuarios SET password = ? WHERE rowid = ? AND password = ?",
                    (hash_senha, rowid, senha_antiga),
                )
                migradas += cursor.rowcount

    return migradas


def fazer_login(usuario: str, senha: str) -> str:
    """Valida credenciais usando consulta parametrizada e hash de senha."""
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    try:
        with closing(sqlite3.connect(DB_PATH)) as conexao:
            registro = conexao.execute(
                "SELECT password FROM usuarios WHERE username = ? LIMIT 1",
                (usuario,),
            ).fetchone()
    except sqlite3.Error:
        return "Acesso Negado."

    autenticado = registro is not None and verificar_senha(senha, registro[0])
    return "Acesso Permitido!" if autenticado else "Acesso Negado."
