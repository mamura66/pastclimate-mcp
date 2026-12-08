# PastClimate MCP server

Historical weather and climate for your AI assistant: what the weather was, what a place is normally like, and which places and months suit a plan.

**Endpoint:** `https://mcp.pastclimate.com/mcp` (Streamable HTTP, nothing to install)

[![Official MCP registry](https://img.shields.io/badge/MCP%20registry-com.pastclimate%2Fhistorical--weather-blue)](https://registry.modelcontextprotocol.io/v0/servers?search=com.pastclimate)
[![Glama](https://img.shields.io/badge/Glama-listing-blue)](https://glama.ai/mcp/connectors/com.pastclimate/historical-weather)

I am the maintainer of PastClimate, and this repository is mine. It holds documentation, examples and the registry manifest only. The service itself is hosted and is not open source (see [NOTICE](NOTICE.md)). It covers about 97,000 places in 34 countries, with the figures ready-made, so an assistant has nothing to compute.

![A PastClimate city page for London](docs/london-climate-page.png)

## Try it in 30 seconds, no account

12 of the 19 tools need no account. Add the endpoint to your client (see [Connect](#connect)) and ask:

- "When does the sun set in London on 21 December 2026?"
- "Which places called Bundaberg does PastClimate cover?"

Or call it straight from a terminal:

```bash
curl -s -X POST https://mcp.pastclimate.com/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_sun_moon","arguments":{"place":"London","date":"2026-12-21"}}}'
```

The reply is a short event stream with the sunrise, sunset, day length and moon details as JSON. Runnable versions are in [`examples/`](examples/): [Python](examples/python_example.py) and [Node](examples/node_example.mjs). Both need no account.

## Connect

**Claude** (claude.ai and the desktop app): open Customize, then Connectors, choose Add, then Add custom connector. Enter `https://mcp.pastclimate.com/mcp`, continue, and add it. Sign in with OAuth when Claude asks, to use the credit tools.

**Claude Code:**

```bash
claude mcp add --transport http pastclimate https://mcp.pastclimate.com/mcp
```

Then run `/mcp` inside Claude Code and choose the server to sign in with OAuth. To use an API key instead, add `--header "Authorization: Bearer <your-key>"` to the command. If you set that header, Claude Code does not fall back to OAuth.

**VS Code:**

```bash
code --add-mcp '{"name":"pastclimate","type":"http","url":"https://mcp.pastclimate.com/mcp"}'
```

**ChatGPT:** open chatgpt.com/plugins, choose the plus button, then Add custom MCP server. Enter the name PastClimate and the server URL above, set authentication to OAuth, and create it. Install it before using it in a chat.

Any other client that accepts a remote Streamable HTTP server by URL can use the same endpoint.

## What you can ask

Each question below has a matching page on the website, for the same data:

- "What is London's climate like?" Page: [London](https://www.pastclimate.com/gb/london/)
- "When is the best time to visit Lisbon?" Page: [Best time to visit](https://www.pastclimate.com/best-time-to-visit/) and the [Lisbon guide](https://www.pastclimate.com/guides/blog/lisbon-portugal/)
- "Compare the climate of two cities." Page: [Compare](https://www.pastclimate.com/compare/)
- "Where should I move for a climate like Lisbon's?" Page: [Relocate](https://www.pastclimate.com/relocate/)
- "When does the sun set in London in December?" Page: [Sun in London](https://www.pastclimate.com/sun/london/)
- "What are the public holidays in Japan in 2027?" Page: [Holidays in Japan, 2027](https://www.pastclimate.com/holidays/jp/2027/)
- "Which festivals happen this spring?" Page: [Festivals](https://www.pastclimate.com/festivals/)
- "What is the time difference between London and Tokyo?" Page: [London and Tokyo](https://www.pastclimate.com/time-difference/london/tokyo/)

![The time difference page for London and Tokyo](docs/time-difference-london-tokyo.png)

## Sign-in

- 12 of the 19 tools need no account.
- 7 tools (the weather and climate lookups listed below) use credits from a PastClimate account. Sign in with OAuth when the client asks, or send an API key as `Authorization: Bearer <key>`. Keys are created in your PastClimate account.
- Every tool is read only. None of them changes anything.

## Tools

Lookups that use credits:

| Tool | What it does |
|---|---|
| `get_daily_weather` | Observed daily weather for a place on one date or a range of up to 92 days, with a summary |
| `get_climate_profile` | Monthly normals for a place, with the record hottest, coldest and wettest days if you ask |
| `get_climate_history` | How a place's weather changed over the years (yearly or monthly rows) |
| `plan_weather_for_date` | The usual weather for a planned date or window, from every year on record |
| `compare_places` | Two or three places side by side, for the year or one month |
| `find_best_time_to_visit` | Ranks the 12 months for a place and names the best three |
| `find_destinations` | Places with the right weather for a month, or with a climate like a given city |

Tools that need no account:

| Tool | What it does |
|---|---|
| `search_places` | Find a place by name or coordinates |
| `get_sun_moon` | Sunrise, sunset, day length, moon phase and moonrise and moonset for a place and date |
| `get_account_status` | Whether you are signed in and what you have used today |
| `get_world_time` | The time in a city, differences between cities, time conversion |
| `find_meeting_times` | Overlapping working hours across time zones |
| `get_public_holidays` | Public holidays by country and year |
| `find_festivals` | Festivals and big seasonal events by month or country |
| `get_sky_events` | Moon phases, eclipses, solstices, equinoxes and meteor showers |
| `get_outdoor_activity_outlook` | The best hours for a walk, run, ride or photos in the coming days |
| `search_travel_guides` | Travel guides and trip ideas |
| `find_site_tool` | Points to the right PastClimate calculator, planner or chart |
| `find_education_lessons` | Points to classroom lessons and worksheets about climate and weather |

The tool list and descriptions come from the server itself: connect a client and list the tools to see the current ones.

## FAQ

**Is it free?** The 12 no-account tools need no sign-in, within a limit per visitor. The 7 weather and climate lookups use credits. A PastClimate account has a limited free allowance, and more use needs paid credits. Details are in your account.

**Does it change anything?** No. Every tool is read only.

**What is the data?** Values for a grid cell about 25 km across around the place, from a global weather reanalysis. They are not weather-station readings, so a thermometer in your garden will read differently.

**Is anything stored about me?** See the privacy page: <https://www.pastclimate.com/privacy/#mcp>.

**Where do I get help?** Write to hello@pastclimate.com.

## Related

- Weather API (daily, hourly, monthly, yearly, normals, records, locations, coverage): <https://developer.pastclimate.com/api/>
- OpenAPI description: <https://developer.pastclimate.com/api/openapi.json>. [`openapi.json`](openapi.json) in this repository is a copy of that live file, kept for tools that cannot fetch it directly; the live file is the one to trust.
- Privacy: <https://www.pastclimate.com/privacy/#mcp>
- Site: <https://www.pastclimate.com>
- Listed on Glama: <https://glama.ai/mcp/connectors/com.pastclimate/historical-weather>
- Registry listing: `com.pastclimate/historical-weather` in the [official MCP registry](https://registry.modelcontextprotocol.io/v0/servers?search=com.pastclimate)
- Changes: [CHANGELOG](CHANGELOG.md). Security contact: [SECURITY](SECURITY.md)

Questions: hello@pastclimate.com
