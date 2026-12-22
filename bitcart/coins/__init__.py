from .bch import BCH
from .bnb import BNB
from .btc import BTC
from .eth import ETH
from .grs import GRS
from .ltc import LTC
from .matic import MATIC
from .maza import MAZA
from .trx import TRX
from .xmr import XMR
from .xrg import XRG

COINS = {
    "BTC": BTC,
    "BCH": BCH,
    "XMR": XMR,
    "ETH": ETH,
    "BNB": BNB,
    "LTC": LTC,
    "MATIC": MATIC,
    "TRX": TRX,
    "XRG": XRG,
    "GRS": GRS,
    "MAZA": MAZA,
}

__all__ = list(COINS.keys()) + ["COINS"]
