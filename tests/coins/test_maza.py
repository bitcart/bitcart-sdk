from decimal import Decimal
from urllib.parse import urlparse

import pytest

import bitcart
from bitcart import BTC, COINS, MAZA, APIManager
from bitcart.errors import LightningDisabledError


async def test_maza_registration():
    assert COINS["MAZA"] is MAZA
    assert COINS["BTC"] is BTC
    assert "MAZA" in bitcart.__all__
    assert type(APIManager({"MAZA": ["wallet"]}).wallets["MAZA"]["wallet"]) is MAZA
    assert type(APIManager().load_wallet("maza", "wallet")) is MAZA
    assert MAZA().amount_field == "amount_MAZA"
    assert MAZA().symbol == "MAZA"
    ports = [urlparse(coin.RPC_URL).port for coin in COINS.values()]
    assert len(ports) == len(set(ports))
    assert MAZA(rpc_url="http://localhost:19343").rpc_url == "http://localhost:19343"


@pytest.mark.parametrize("amount", ["0.00000001", Decimal("1.23456789"), "1.000000000", 2, "2400000000"])
async def test_maza_receive_exact_amount(mocker, amount):
    coin = MAZA(xpub="native:fixture")
    payload = {"request_id": "fixture", "amount_MAZA": str(amount), "sent_amount": "0.00000001"}
    add = mocker.patch.object(coin.server, "add_request", new=mocker.AsyncMock(return_value=payload.copy()))
    get = mocker.patch.object(coin.server, "get_request", new=mocker.AsyncMock(return_value=payload.copy()))
    assert (await coin.add_request(amount, "invoice", 2))["amount_MAZA"] == Decimal(amount)
    add.assert_awaited_once_with(amount=Decimal(amount), memo="invoice", expiry=120, force=True)
    result = await coin.get_request("fixture")
    assert result["amount_MAZA"] == Decimal(amount)
    assert result["sent_amount"] == "0.00000001"
    get.assert_awaited_once_with("fixture")


@pytest.mark.parametrize(
    "amount",
    [
        "0.000000001",
        "1E-100000000",
        "NaN",
        "-1",
        "not-a-number",
        "2400000000.00000001",
        True,
        0.1,
    ],
)
async def test_maza_rejects_inexact_or_invalid_amount(mocker, amount):
    coin = MAZA()
    add = mocker.patch.object(coin.server, "add_request", new=mocker.AsyncMock())
    with pytest.raises(ValueError):
        await coin.add_request(amount)
    add.assert_not_awaited()


async def test_maza_response_validation(mocker):
    coin = MAZA()
    get = mocker.patch.object(coin.server, "get_request", new=mocker.AsyncMock(return_value={"amount_MAZA": "0.000000001"}))
    with pytest.raises(ValueError):
        await coin.get_request("fixture")
    get.return_value = {"amount_MAZA": "unknown"}
    assert (await coin.get_request("fixture"))["amount_MAZA"] == "unknown"
    mocker.patch.object(coin.server, "getbalance", new=mocker.AsyncMock(return_value={"confirmed": "1.23456789"}))
    assert (await coin.balance())["confirmed"] == Decimal("1.23456789")


@pytest.mark.parametrize("capabilities", [None, {}, {"lightning": True}, "malformed"])
async def test_maza_receive_only_capabilities(mocker, capabilities):
    coin = MAZA()
    spec = {"version": "fixture", "exceptions": {}}
    if capabilities is not None:
        spec["capabilities"] = capabilities
    mocker.patch.object(coin.server, "fetch_spec", new=mocker.AsyncMock(return_value=spec))
    assert (await coin.spec)["capabilities"] == {"lightning": False, "receive_only": True}
    assert spec.get("capabilities") == capabilities
    for method, args in [(coin.pay_to, ("fixture", 1)), (coin.pay_to_many, ([("fixture", 1)],))]:
        for broadcast in (True, False):
            with pytest.raises(NotImplementedError, match="receiving only"):
                await method(*args, broadcast=broadcast)
    with pytest.raises(LightningDisabledError):
        await coin.add_invoice(1)
    with pytest.raises(LightningDisabledError):
        await coin.lnpay("fixture")


async def test_maza_rpc_wire():
    from aiohttp import web
    from aiohttp.test_utils import TestServer

    requests = []

    async def rpc(request):
        body = await request.json()
        requests.append(body)
        return web.json_response({"jsonrpc": "2.0", "id": body["id"], "result": {"amount_MAZA": "0.00000001"}})

    app = web.Application()
    app.router.add_post("/", rpc)
    async with TestServer(app) as server:
        coin = MAZA(rpc_url=str(server.make_url("/")), xpub="native:fixture")
        try:
            assert (await coin.add_request(Decimal("0.00000001")))["amount_MAZA"] == Decimal("0.00000001")
            assert (await coin.get_request("fixture"))["amount_MAZA"] == Decimal("0.00000001")
        finally:
            await coin.server.close()
    assert requests[0]["method"] == "add_request"
    assert requests[0]["params"] == {
        "xpub": "native:fixture",
        "amount": "1E-8",
        "memo": "",
        "expiry": 900,
        "force": True,
    }
    assert requests[1]["method"] == "get_request"
    assert requests[1]["params"] == ["fixture", {"xpub": "native:fixture"}]


def test_maza_sync_payout_refused():
    with pytest.raises(NotImplementedError, match="receiving only"):
        MAZA().pay_to("fixture", 1)
