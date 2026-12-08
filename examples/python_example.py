"""Call the PastClimate MCP server from Python with no account.

Uses only the standard library. Works for the tools that need no account:
see https://developer.pastclimate.com/api/ and the README.
"""
import json
import urllib.request

URL = "https://mcp.pastclimate.com/mcp"
HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
}


def call(method, params=None, id_=1):
    body = {"jsonrpc": "2.0", "id": id_, "method": method}
    if params is not None:
        body["params"] = params
    req = urllib.request.Request(URL, json.dumps(body).encode(), HEADERS)
    with urllib.request.urlopen(req, timeout=60) as resp:
        text = resp.read().decode()
    # The server answers as a short event stream: take the "data:" line.
    for line in text.splitlines():
        if line.startswith("data:"):
            return json.loads(line[5:])
    return json.loads(text)


def tool(name, arguments):
    reply = call("tools/call", {"name": name, "arguments": arguments})
    return json.loads(reply["result"]["content"][0]["text"])


if __name__ == "__main__":
    places = tool("search_places", {"query": "Bundaberg"})
    first = places["places"][0]
    print(first["name"], first["country"], "population", first["population"])

    sun = tool("get_sun_moon", {"place": "London", "date": "2026-12-21"})
    day = sun["days"][0]
    print("London 2026-12-21: sunrise", day["sunrise"], "sunset", day["sunset"])
