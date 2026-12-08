# gerowallet-nexus-python-client

A typed Python client for the [GeroWallet Nexus](https://nexus.gerowallet.io) native API, generated with [openapi-python-client](https://github.com/openapi-generators/openapi-python-client). It covers every route Nexus publishes, including Cardano, Bitcoin, Solana, EVM and Midnight.

Nexus serves Cardano **mainnet**, **preprod** and **preview** from one host, picked with the `network` query parameter. Each key serves one chain and network.

## Install

```bash
pip install gerowallet-nexus-python-client
```

## Use

```python
from gerowallet_nexus_client import AuthenticatedClient
from gerowallet_nexus_client.api.cardano_epochs import get_latest_epoch
from gerowallet_nexus_client.models.get_latest_epoch_network import GetLatestEpochNetwork

client = AuthenticatedClient(
    base_url="https://nexus.gerowallet.io",
    token="nxs_...",
    auth_header_name="X-Api-Key",
    prefix="",
)
epoch = get_latest_epoch.sync(client=client, network=GetLatestEpochNetwork.CARDANO_MAINNET)
```

Submit a transaction as raw CBOR with `File(payload=io.BytesIO(cbor))`, or as a hex string.

Routes with a typed response have `sync`, `sync_detailed`, `asyncio` and `asyncio_detailed` calls; the few without one have only the `_detailed` calls. A documented error comes back as an `ErrorResponse`. The client runs on [httpx2](https://github.com/pydantic/httpx2).

For a ready-made PyCardano chain context, use `NexusChainContext` from [pccontext](https://github.com/KINGH242/pccontext).

## The spec

`openapi.json` is built from Nexus's published document (`scripts/upstream-openapi.json`) by `scripts/fix-openapi.py`. It is the same document [swift-nexus-api](https://github.com/Kingpin-Apps/swift-nexus-api) uses. `just regenerate` passes it through `scripts/python-spec.py` first. That script makes every optional property nullable, because Nexus answers `null` for many optional fields the document declares non-nullable, and it declares the CBOR submit body as binary.

```bash
curl -sS -o scripts/upstream-openapi.json https://nexus.gerowallet.io/v3/api-docs
just fix-spec
just regenerate
just check
```

Review the diff after regenerating: newer generators can rename fields.

## Live tests

```bash
just live-test
```

`op run` gets `NEXUS_API_KEY`, `NEXUS_API_KEY_PREPROD` and `NEXUS_API_KEY_PREVIEW` from 1Password for that command only. Each network runs only when its key is set. The live tests read the tip, a block, network info, era summaries, the latest epoch and its parameters, and a funded address's UTxOs. They also check that a key used with another network's `network` value gets a 400, and that a bad key gets a 401. They only read: they never submit a transaction. Without `NEXUS_LIVE_TESTS=1` they are skipped, so `just test` makes no network requests.

## Development

```bash
just sync     # install
just check    # lint, type-check, test
just bump     # version, changelog and tag; a pushed v* tag publishes to PyPI
```

## Licence

MIT
