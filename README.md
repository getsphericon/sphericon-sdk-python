# Sphericon Python SDK

An asynchronous Python client of Sphericon's external API (`/api`), generated from its OpenAPI
document with Kiota. It needs Python 3.10 or later.

Generated from Sphericon v0.20.2.

## Install

The package is not on PyPI yet; install it from GitHub:

```sh
pip install "sphericon @ git+https://github.com/getsphericon/sphericon-sdk-python.git"
```

Add `@` and a [release](https://github.com/getsphericon/sphericon-sdk-python/releases)'s tag after
`.git` to pin it.

## Connect

Create an API token in the workspace's **Settings → Developers** and keep it on the server. The
asynchronous context manager closes the HTTP client when the block ends:

```python
import asyncio
import os

from sphericon import connect

async def main():
    async with connect(os.environ["SPHERICON_API_TOKEN"]) as client:
        token = await client.me.get()
        print(token.name)

asyncio.run(main())
```

The client calls `https://api.sphericon.app`. **If you host Sphericon yourself, give it your
instance's HTTPS API URL**: `/api` on the app's address, or the root of the API's own host if it has
one. Without it your requests, with the data in them, go to `api.sphericon.app`:

```python
async with connect(token, api_url="https://crm.example.com/api") as client:
```

Every request carries `Sphericon-Version`, the API version the client was generated against, so an
instance that upgrades does not change what your server is answered.

## Develop

`mise install` brings the tools, `mise run test` runs the checks and `mise run generate` writes
`sphericon/generated/` again. An operation or a type that is wrong is reported to
[Sphericon](https://github.com/getsphericon/sphericon/issues), whose contract the client is
generated from.