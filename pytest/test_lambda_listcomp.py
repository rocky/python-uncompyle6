from io import StringIO
from pathlib import Path

from uncompyle6.main import decompile_file


def test_lambda_listcomp():
    fixture = (
        Path(__file__).resolve().parents[1]
        / "test"
        / "bytecode_3.8_run"
        / "00_lambda_listcomp.pyc"
    )
    with StringIO() as out:
        decompile_file(str(fixture), out)
        source = out.getvalue()

    exec(compile(source, str(fixture), "exec"), {})
