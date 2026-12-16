import { verifyTelegramUser } from "./lib/telegram-auth.mjs";

const response = (status, body) => new Response(JSON.stringify(body), {
  status,
  headers: { "content-type": "application/json; charset=utf-8" },
});

export default async (request) => {
  if (request.method !== "POST") return response(405, { error: "Method not allowed" });

  const botToken = process.env.BOT_TOKEN;
  const supabaseUrl = process.env.SUPABASE_URL?.replace(/\/+$/, "");
  const serviceKey = process.env.SUPABASE_SERVICE_ROLE_KEY;
  if (!botToken || !supabaseUrl || !serviceKey) {
    console.error("Community API requires BOT_TOKEN, SUPABASE_URL, and SUPABASE_SERVICE_ROLE_KEY");
    return response(503, { error: "Community features are not configured yet." });
  }

  let body;
  try {
    const raw = await request.text();
    if (raw.length > 12_000) return response(413, { error: "Request is too large." });
    body = JSON.parse(raw);
  } catch {
    return response(400, { error: "Invalid request." });
  }

  if (!body || typeof body !== "object" || typeof body.action !== "string") {
    return response(400, { error: "Invalid request." });
  }
  const user = verifyTelegramUser(body.initData, botToken);
  if (!user) return response(401, { error: "Telegram authorization expired. Reopen the Mini App." });

  try {
    const result = await fetch(`${supabaseUrl}/rest/v1/rpc/community_action`, {
      method: "POST",
      headers: {
        apikey: serviceKey,
        authorization: `Bearer ${serviceKey}`,
        "content-type": "application/json",
      },
      body: JSON.stringify({
        p_actor: user.id,
        p_action: body.action,
        p_payload: body.payload ?? {},
      }),
    });
    if (!result.ok) {
      console.error("Supabase community_action failed", result.status, await result.text());
      return response(400, { error: "That action could not be completed." });
    }
    return response(200, await result.json());
  } catch (error) {
    console.error("Community API request failed", error);
    return response(502, { error: "Community service is temporarily unavailable." });
  }
};

export const config = { path: "/api/community" };
