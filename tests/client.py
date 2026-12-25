"""What a client sends: the address, the token, the API version and a field cleared with null."""

import asyncio
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

from sphericon import connect
from sphericon.generated.models.api_version import ApiVersion
from sphericon.generated.models.update_contact_input import UpdateContactInput


async def called(*args: str, **kwargs: str) -> str:
    async with connect(*args, **kwargs) as client:
        # The adapter puts the address into a request as it makes the HTTP one.
        information = client.me.to_get_request_information()
        request = await client.request_adapter.convert_to_native_async(information)
        return str(request.url)


async def clear_first_name() -> list[str | None]:
    sent: list[str | None] = []

    class Api(BaseHTTPRequestHandler):
        def do_PATCH(self) -> None:
            body = self.rfile.read(int(self.headers["Content-Length"])).decode()
            sent.extend([self.path, self.headers["Authorization"], self.headers["Sphericon-Version"], body])
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", "2")
            self.end_headers()
            self.wfile.write(b"{}")

    server = HTTPServer(("localhost", 0), Api)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    change = UpdateContactInput()
    change.first_name = None
    async with connect("token", api_url=f"http://localhost:{server.server_port}/api") as client:
        await client.contacts.by_contact_id("101").patch(change)
    server.shutdown()
    return sent


def expect(got: object, want: object) -> None:
    if got != want:
        raise SystemExit(f"got {got!r}, want {want!r}")


async def main() -> None:
    expect(await called("token"), "https://api.sphericon.app/me")
    expect(await called("token", api_url="https://crm.example.com/api/"), "https://crm.example.com/api/me")

    path, authorization, version, body = await clear_first_name()
    expect(path, "/api/contacts/101")
    expect(authorization, "Bearer token")
    expect(version, list(ApiVersion)[-1].value)
    expect(body.replace(" ", "") if body else body, '{"firstName":null}')


asyncio.run(main())
