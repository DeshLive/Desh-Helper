import { createHmac, timingSafeEqual } from "node:crypto";

const response = (status, body) => new Response(JSON.stringify(body), {
  status,
  headers: { "content-type": "application/json; charset=utf-8" },
});

function telegramUser(initData, botToken) {
  const params = new URLSearchParams(initData);
  const receivedHash = params.get("hash");
  if (!receivedHash || !/^[a-f0-9]{64}$/i.test(receivedHash)) return null;

  const entries = [...params.entries()].filter(([key]) => key !== "hash");
  if (new Set(entries.map(([key]) => key)).size !== entries.length) return null;
  const checkString = entries
    .sort(([left], [right]) => left.localeCompare(right))
    .map(([key, value]) => `${key}=${value}`)
    .join("\n");
  const secret = createHmac("sha256", "WebAppData").update(botToken).digest();
  const expectedHash = createHmac("sha256", secret).update(checkString).digest();
  const actualHash = Buffer.from(receivedHash, "hex");
  if (actualHash.length !== expectedHash.length || !timingSafeEqual(actualHash, expectedHash)) {
    return null;
  }

  const authDate = Number(params.get("auth_date"));
  const now = Math.floor(Date.now() / 1000);
  if (!Number.isInteger(authDate) || authDate > now + 30 || now - authDate > 86400) {
    return null;
  }

  try {
    const user = JSON.parse(params.get("user") ?? "");
    if (!Number.isSafeInteger(user.id) || user.id <= 0) return null;
    return user;
  } catch {
    return null;
  }
}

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
  const user = telegramUser(body.initData, botToken);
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
