# PastClimate MCP server

A hosted [Model Context Protocol](https://modelcontextprotocol.io/) server for historical weather and climate: what the weather was, what a place is normally like, and which places and months suit a plan. It covers tens of thousands of towns, with the figures ready-made, so an assistant has nothing to compute.

**Endpoint:** `https://mcp.pastclimate.com/mcp` (Streamable HTTP)

I am the maintainer of PastClimate, and this repository is mine. It holds documentation and the registry manifest only. The service itself is hosted and is not open source (see [NOTICE](NOTICE.md)).

## Connect

Add the URL as a remote MCP server in any client that supports Streamable HTTP, for example Claude (custom connector) or ChatGPT. There is nothing to install.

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

## Related

- Weather API (daily, hourly, monthly, yearly, normals, records, locations, coverage): <https://developer.pastclimate.com/api/>
- OpenAPI description: <https://developer.pastclimate.com/api/openapi.json>. [`openapi.json`](openapi.json) in this repository is a copy of that live file, kept for tools that cannot fetch it directly; the live file is the one to trust.
- Privacy: <https://www.pastclimate.com/privacy/#mcp>
- Site: <https://www.pastclimate.com>
- Listed on Glama: <https://glama.ai/mcp/connectors/com.pastclimate/historical-weather>
- Registry listing: `com.pastclimate/historical-weather` in the [official MCP registry](https://registry.modelcontextprotocol.io/v0/servers?search=com.pastclimate)

Questions: hello@pastclimate.com
