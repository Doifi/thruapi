<img src="assets/thruapi-mark.png" alt="ThruAPI logo" width="72">

# ThruAPI

**Use DeepSeek, GLM, Kimi, Qwen, and MiniMax through one OpenAI-compatible API.** The same endpoint also offers GPT, Claude, and Gemini. ThruAPI is hosted and bills model usage as you go.

[Website](https://thruapi.com/) · [Model pricing](https://thruapi.com/pricing) · [Create an account](https://thruapi.com/register) · [API tokens](https://thruapi.com/console/token)

## Why use ThruAPI

- **Chinese model families in one catalog.** Pick a model for coding, chat, or structured extraction and change the model ID in the request.
- **One endpoint for existing clients.** Use `https://thruapi.com/v1` as the base URL in an OpenAI-compatible client that accepts a custom endpoint.
- **Compare real usage on a small task.** Run the same prompt with the same model on each provider, then compare response time, token usage, and the actual charge shown in each account.

## Get started

1. [Create an account](https://thruapi.com/register) and generate a key in [API tokens](https://thruapi.com/console/token).
2. [Choose a model and check its rate](https://thruapi.com/pricing). Use a key with access to that model and sufficient balance for paid calls.
3. Set `THRUAPI_API_KEY` in the shell where you will run the example.

For Bash or Git Bash, read the key from a hidden prompt.

```bash
read -rsp 'ThruAPI API key: ' THRUAPI_API_KEY
export THRUAPI_API_KEY
printf '\n'
```

For PowerShell 7, use a masked prompt.

```powershell
$env:THRUAPI_API_KEY = Read-Host 'ThruAPI API key' -MaskInput
```

### Make one request with curl

Run this example in Bash, zsh, or Git Bash.

```bash
curl --fail-with-body https://thruapi.com/v1/chat/completions \
  -H "Authorization: Bearer $THRUAPI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"model":"deepseek-v4.1-flash","messages":[{"role":"user","content":"Explain a Go context timeout in one sentence."}]}'
```

### Run the Python example

The [Python starter](examples/chat.py) uses the standard library and prints the answer plus any token usage reported by the API. Run it with Python 3.9 or later.

```text
python examples/chat.py --model glm-5.3 "Explain a Go context timeout in one sentence."
```

### List the models visible to your key

```bash
curl --fail-with-body https://thruapi.com/v1/models \
  -H "Authorization: Bearer $THRUAPI_API_KEY"
```

## Representative model IDs

| Family | Model ID |
| --- | --- |
| DeepSeek | `deepseek-v4.1-flash` |
| Z.ai GLM | `glm-5.3` |
| Moonshot Kimi | `kimi-k3.1-pro` |
| Qwen | `qwen3.8-27b` |
| MiniMax | `MiniMax-M3.1-Flash` |
| OpenAI GPT | `gpt-5.6-sol` |
| Anthropic Claude | `claude-sonnet-5-5` |
| Google Gemini | `gemini-4-neon` |

Use the exact ID from the catalog. The available routes, rates, and parameters vary by model and account. Check the listed input, output, and cache rates before comparing providers. [Current catalog and pricing](https://thruapi.com/pricing)

## Connect your tools

### OpenCode V2

Save the [example configuration](examples/opencode-v2.json) as `opencode.json` in a new project, or merge its `providers.thruapi` entry into your project configuration. Start OpenCode with `THRUAPI_API_KEY` set and select `thruapi/deepseek-v4.1-flash` or `thruapi/glm-5.3` in `/models`. [OpenCode provider documentation](https://opencode.ai/docs/providers/)

### Open WebUI

In the admin connection settings, add an OpenAI-compatible connection. Set the URL to `https://thruapi.com/v1`, use Bearer authentication with your ThruAPI key, and select Chat Completions if an API type selector is present. Verify the connection, save it, and select a model in a new chat. [Open WebUI connection documentation](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-openai-compatible/)

## Troubleshooting

| What you see | What to check |
| --- | --- |
| `401 Unauthorized` | The request includes a valid ThruAPI key as a Bearer token. |
| A model is missing | The model ID matches the catalog and is visible to your key. |
| Custom base URL returns `404` | Use `https://thruapi.com/v1` as the SDK base URL and `https://thruapi.com/v1/chat/completions` for the raw HTTP request. |

For integration questions or feedback, include your client name, model ID, and HTTP status. [Email ThruAPI](mailto:younglindsay552@gmail.com) · [ThruAPI quickstart](https://thruapi.com/news/focus/217)
