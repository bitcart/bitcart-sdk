from decimal import Decimal, InvalidOperation
from typing import Any, NoReturn

from ..types import AmountType
from .btc import BTC


def _tri_amount(amount: AmountType) -> Decimal:
    if isinstance(amount, bool) or not isinstance(amount, (int, str, Decimal)):
        raise ValueError("Expected an exact TRI amount (integer, string or Decimal)")
    try:
        value = Decimal(amount)
    except InvalidOperation as exc:
        raise ValueError("Invalid TRI amount") from exc
    if not value.is_finite() or not 0 <= value <= 2_222_222:
        raise ValueError("TRI amount outside native money range")
    # Inspect decimal digits instead of rounding (or constructing huge powers).
    _, digits, exponent = value.as_tuple()
    if isinstance(exponent, int) and exponent < -6 and any(digits[max(0, len(digits) + exponent + 6) :]):
        raise ValueError("TRI supports at most six decimal places")
    return value


class TRI(BTC):
    """Receive-only client for a compatible Cryptographic Triangles Bitcart daemon."""

    coin_name = "TRI"
    friendly_name = "Cryptographic Triangles"
    RPC_URL = "http://localhost:5012"

    @property
    async def spec(self) -> dict:
        spec = await self.server.spec
        capabilities = spec.get("capabilities", {})
        if not isinstance(capabilities, dict):
            capabilities = {}
        return {**spec, "capabilities": {**capabilities, "lightning": False, "receive_only": True}}

    async def add_request(self, amount: AmountType | None = None, description: str = "", expire: int | float = 15) -> dict:
        if amount is not None:
            amount = _tri_amount(amount)
        return await super().add_request(amount, description, expire)

    async def _convert_amounts(self, data: dict) -> dict:
        if data[self.amount_field].lower() != "unknown":
            data[self.amount_field] = _tri_amount(data[self.amount_field])
        return data

    async def pay_to(self, *args: Any, **kwargs: Any) -> NoReturn:
        raise NotImplementedError("TRI supports receiving only")

    async def pay_to_many(self, *args: Any, **kwargs: Any) -> NoReturn:
        raise NotImplementedError("TRI supports receiving only")
