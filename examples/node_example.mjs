// Call the PastClimate MCP server from Node 18 or later with no account.
// See https://developer.pastclimate.com/api/ and the README.

const URL = "https://mcp.pastclimate.com/mcp";
const HEADERS = {
  "Content-Type": "application/json",
  Accept: "application/json, text/event-stream",
};

async function call(method, params, id = 1) {
  const body = { jsonrpc: "2.0", id, method };
  if (params) body.params = params;
  const res = await fetch(URL, { method: "POST", headers: HEADERS, body: JSON.stringify(body) });
  const text = await res.text();
  // The server answers as a short event stream: take the "data:" line.
  const line = text.split("\n").find((l) => l.startsWith("data:"));
  return JSON.parse(line ? line.slice(5) : text);
}

async function tool(name, args) {
  const reply = await call("tools/call", { name, arguments: args });
  return JSON.parse(reply.result.content[0].text);
}

const places = await tool("search_places", { query: "Bundaberg" });
const first = places.places[0];
console.log(first.name, first.country, "population", first.population);

const sun = await tool("get_sun_moon", { place: "London", date: "2026-12-21" });
const day = sun.days[0];
console.log("London 2026-12-21: sunrise", day.sunrise, "sunset", day.sunset);
