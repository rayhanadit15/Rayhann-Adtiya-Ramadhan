"""Calculation helpers for the savings target app."""

from dataclasses import dataclass


@dataclass(frozen=True)
class SavingsPlan:
    remaining: int
    daily: int
    monthly: int
    months: int
    days: int


def parse_amount(value: str) -> int:
    """Parse a whole-rupiah amount, allowing Indonesian thousands separators."""
    normalized = value.strip().lower().replace("rp", "").replace(" ", "")
    if not normalized or normalized.startswith("-"):
        raise ValueError("Masukkan jumlah rupiah yang valid.")

    digits = normalized.replace(".", "")
    if not digits.isdigit():
        raise ValueError("Jumlah hanya boleh berisi angka dan titik pemisah ribuan.")
    return int(digits)


def calculate_savings(target: int, current: int, months: int) -> SavingsPlan:
    """Calculate minimum whole-rupiah deposits for a 30-day month estimate."""
    if target <= 0:
        raise ValueError("Target tabungan harus lebih dari Rp0.")
    if current < 0:
        raise ValueError("Tabungan saat ini tidak boleh kurang dari Rp0.")
    if current > target:
        raise ValueError("Tabungan saat ini tidak boleh melebihi target.")
    if months <= 0:
        raise ValueError("Jangka waktu harus minimal 1 bulan.")

    remaining = target - current
    days = months * 30
    daily = (remaining + days - 1) // days
    monthly = (remaining + months - 1) // months
    return SavingsPlan(
        remaining=remaining,
        daily=daily,
        monthly=monthly,
        months=months,
        days=days,
    )


def format_rupiah(amount: int) -> str:
    """Format an integer amount using Indonesian thousands separators."""
    return f"Rp{amount:,}".replace(",", ".")
