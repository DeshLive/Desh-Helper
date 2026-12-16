import logging

import aiohttp


async def record_quiz_score(
    session: aiohttp.ClientSession,
    supabase_url: str,
    service_role_key: str,
    user_id: int,
    quiz_id: str,
    points: int,
    max_points: int,
) -> None:
    async with session.post(
        f"{supabase_url}/rest/v1/rpc/record_community_quiz_score",
        headers={
            "apikey": service_role_key,
            "Authorization": f"Bearer {service_role_key}",
            "Content-Type": "application/json",
        },
        json={
            "p_user_id": user_id,
            "p_quiz_id": quiz_id,
            "p_points": points,
            "p_max_points": max_points,
        },
    ) as response:
        if response.status >= 400:
            logging.error(
                "Could not save quiz score to Supabase (HTTP %s)",
                response.status,
            )
