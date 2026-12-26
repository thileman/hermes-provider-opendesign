# OpenDesign Cloud model provider for Hermes

## Install

```sh
hermes plugins install thileman/hermes-provider-opendesign --enable
```

Start a new Hermes session after installation.

## Configure

Select **OpenDesign** in `hermes model` and use a workspace key from [OpenDesign Cloud → API keys](https://open-design.ai/cloud/dashboard). Alternatively configure `OPENDESIGN_API_KEY` in your Hermes profile environment. No custom endpoint, desktop app, or MCP server is required.

Uses the [subscription Cloud API](https://open-design.ai/help/cloud-api/) via [Chat Completions](https://router.open-design.ai/docs/text-models/). Hermes requests `/v1/models` with your key; fallback IDs are examples, not a guarantee of access. Model eligibility, reasoning levels, limits and charges depend on your workspace. Usage shares plan credits with OpenDesign.
