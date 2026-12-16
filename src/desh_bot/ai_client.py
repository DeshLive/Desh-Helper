import asyncio

import aiohttp


class AIServiceError(Exception):
    """Raised when the configured AI provider cannot return a usable answer."""


async def get_ai_reply(
    session: aiohttp.ClientSession,
    *,
    api_key: str,
    api_url: str,
    model: str,
    messages: list[dict[str, str]],
) -> str:
    if not api_key:
        raise AIServiceError("AI_API_KEY is not configured")

    try:
        async with session.post(
            api_url,
            headers={"Authorization": f"Bearer {api_key}"},
            json={"model": model, "messages": messages},
        ) as response:
            if response.status >= 400:
                raise AIServiceError(
                    f"AI provider returned HTTP {response.status}"
                )
            data = await response.json()
    except (aiohttp.ClientError, asyncio.TimeoutError) as error:
        raise AIServiceError("AI provider request failed") from error

    try:
        reply = data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as error:
        raise AIServiceError("AI provider returned an invalid response") from error

    if not isinstance(reply, str) or not reply.strip():
        raise AIServiceError("AI provider returned an empty response")
    return reply.strip()
