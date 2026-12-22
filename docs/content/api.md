# API Reference

## Implemented coins

### BTC

BTC class supports lightning out of the box.
For lightning methods to work, it must be enabled from the daemon
(enabled by default and edited by `BTC_LIGHTNING` environment variable).
If lightning is disabled, `LightningDisabledError` is raised when
calling lightning methods.

::: bitcart.coins.btc.BTC

### BCH

BCH supports Schnorr signatures, they are enabled out of the box

::: bitcart.coins.bch.BCH

### XMR

XMR support is based on our custom daemon implementation which tries to follow electrum APIs as closely as possible

::: bitcart.coins.xmr.XMR

### ETH

ETH support is based on our custom daemon implementation which tries to follow electrum APIs as closely as possible

::: bitcart.coins.eth.ETH

### BNB

BNB support is based on our custom daemon implementation which tries to follow electrum APIs as closely as possible

::: bitcart.coins.bnb.BNB

### Polygon (MATIC)

Polygon (MATIC) support is based on our custom daemon implementation which tries to follow electrum APIs as closely as possible

::: bitcart.coins.matic.MATIC

### TRON (TRX)

TRON (TRX) support is based on our custom daemon implementation which tries to follow electrum APIs as closely as possible

::: bitcart.coins.trx.TRX

### XRG

XRG supports Schnorr signatures, they are enabled out of the box

::: bitcart.coins.xrg.XRG

### LTC

LTC class supports lightning out of the box.
For lightning methods to work, it must be enabled from the daemon
(enabled by default and edited by `LTC_LIGHTNING` environment variable).
If lightning is disabled, `LightningDisabledError` is raised when
calling lightning methods.

::: bitcart.coins.ltc.LTC

### GRS

GRS class supports lightning out of the box.
For lightning methods to work, it must be enabled from the daemon
(enabled by default and edited by `GRS_LIGHTNING` environment variable).
If lightning is disabled, `LightningDisabledError` is raised when
calling lightning methods.

::: bitcart.coins.grs.GRS

### TRI

TRI is a receive-only client for a compatible Bitcart-protocol service (default port 5012),
not a client for the raw Classic node RPC. Invoice amounts are denominated in TRI
with six decimal places (one atomic unit is 0.000001 TRI). Use strings, integers or
`Decimal`; Bitcoin's satoshi converters do not apply. `amount_TRI` is converted
without rounding. Lightning and high-level payouts are not supported; the generic
`server` RPC proxy is not an authorization boundary. A compatible daemon must
independently reject unsupported spending methods. Production daemon availability
and deployment are separate from installing the SDK.

::: bitcart.coins.tri.TRI

## Utilities

::: bitcart.utils
