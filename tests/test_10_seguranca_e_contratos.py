"""
Testes de segurança, higiene de código e contratos SQL do projeto LH Nautical.
"""

from __future__ import annotations

import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def test_questao3_uses_env_vars_without_hardcoded_password():
    src = (BASE_DIR / "questao3.py").read_text(encoding="utf-8")
    assert "os.getenv('DB_PASSWORD'" in src or 'os.getenv("DB_PASSWORD"' in src
    assert "sua_senha" not in src


def test_sql_identifier_guards_present_in_duckdb_scripts():
    for fname in ("02_tratamento_modelagem.py", "query_nautical.py"):
        src = (BASE_DIR / fname).read_text(encoding="utf-8")
        assert "re.fullmatch" in src or "re.match" in src, f"Falta validação de identificador SQL em {fname}"


def test_scratch_q4_avoids_slow_iterrows():
    src = (BASE_DIR / "scratch_q4.py").read_text(encoding="utf-8")
    assert ".iterrows()" not in src
    assert ".itertuples(" in src


def test_no_leaked_secrets_or_env_files():
    assert not (BASE_DIR / ".env").exists()
    secret_pat = re.compile(r"(AIza[0-9A-Za-z_-]{35}|gsk_[0-9A-Za-z]{20,})")
    for p in BASE_DIR.glob("*.py"):
        assert not secret_pat.search(p.read_text(encoding="utf-8", errors="ignore"))
