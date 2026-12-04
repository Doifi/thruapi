"""Make one Chat Completions request to ThruAPI."""

import argparse
import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prompt", help="Prompt to send to the model")
    parser.add_argument("--model", default="deepseek-v4.1-flash", help="ThruAPI model ID")
    args = parser.parse_args()

    api_key = os.environ.get("THRUAPI_API_KEY", "").strip()
    if not api_key:
        parser.error("Set the THRUAPI_API_KEY environment variable.")

    payload = {
        "model": args.model,
        "messages": [{"role": "user", "content": args.prompt}],
    }
    request = Request(
        "https://thruapi.com/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urlopen(request, timeout=60) as response:
            result = json.load(response)
    except HTTPError as error:
        parser.exit(1, f"ThruAPI returned HTTP {error.code}. Check the key, model access, and balance.\n")
    except (URLError, TimeoutError):
        parser.exit(1, "Could not reach ThruAPI within the request timeout.\n")
    except (UnicodeError, json.JSONDecodeError):
        parser.exit(1, "ThruAPI returned invalid JSON.\n")

    try:
        content = result["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError):
        parser.exit(1, "ThruAPI returned no completion choices.\n")
    if not isinstance(content, str) or not content.strip():
        parser.exit(1, "ThruAPI returned no text for this prompt.\n")

    print(content)
    if isinstance(result.get("usage"), dict):
        print(f"Token usage: {json.dumps(result['usage'])}", file=sys.stderr)


if __name__ == "__main__":
    main()
