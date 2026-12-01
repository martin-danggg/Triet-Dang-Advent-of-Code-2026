"""Hàm dùng chung cho các ngày."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_input(day: int, example: bool = False) -> str:
    """Đọc inputs/dayXX.txt (hoặc dayXX_ex.txt nếu example=True)."""
    name = f"day{day:02d}{'_ex' if example else ''}.txt"
    path = ROOT / "inputs" / name
    if not path.exists() or not path.read_text(encoding="utf-8").strip():
        raise SystemExit(f"Thiếu hoặc rỗng: {path} - hãy dán input vào file này.")
    return path.read_text(encoding="utf-8").rstrip("\n")


def lines(s: str) -> list[str]:
    return s.splitlines()


def ints(s: str) -> list[int]:
    """Lấy mọi số nguyên (kể cả số âm) trong chuỗi."""
    return [int(x) for x in re.findall(r"-?\d+", s)]
