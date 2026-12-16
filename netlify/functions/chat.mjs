import { verifyTelegramUser } from "./lib/telegram-auth.mjs";

const response = (status, body) => new Response(JSON.stringify(body), {
  status,
  headers: { "content-type": "application/json; charset=utf-8" },
});

const sectionDirections = {
  assistant: "Help with the user's everyday question in a friendly, clear way.",
  education: "Help the user learn by explaining reasoning step by step instead of only giving a homework answer.",
  relationships: "Offer empathetic, non-judgmental communication advice. Respect boundaries and never pressure the user to disclose personal details.",
  space: "Listen with empathy and help the user name feelings. Do not diagnose or present yourself as a therapist.",
  tools: "Help with practical everyday questions and explain any assumptions.",
  translator: "Translate the user's text. Use the requested target language, or English if none is specified.",
};

const languageNames = { en: "English", ru: "Russian", uk: "Ukrainian", pl: "Polish" };

function validateMessages(messages) {
  if (!Array.isArray(messages) || messages.length < 1 || messages.length > 12) return false;
  if (messages.at(-1)?.role !== "user") return false;
  let totalLength = 0;
  for (const message of messages) {
    if (!message || !["user", "assistant"].includes(message.role) ||
        typeof message.content !== "string" || !message.content.trim() ||
        message.content.length > 2000) return false;
    totalLength += message.content.length;
  }
  return totalLength <= 10_000;
}

export default async (request) => {
  if (request.method !== "POST") return response(405, { error: "Method not allowed" });
  const botToken = process.env.BOT_TOKEN;
  const apiKey = process.env.AI_API_KEY;
  const apiUrl = process.env.AI_API_URL ||
    "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions";
  const model = process.env.AI_MODEL || "models/gemini-3.5-flash-lite";
  const supabaseUrl = process.env.SUPABASE_URL?.replace(/\/+$/, "");
  const serviceKey = process.env.SUPABASE_SERVICE_ROLE_KEY;
  if (!botToken || !apiKey || !supabaseUrl || !serviceKey) {
    console.error("AI chat requires BOT_TOKEN, AI_API_KEY, SUPABASE_URL, and SUPABASE_SERVICE_ROLE_KEY");
    return response(503, { error: "AI chat is not configured yet." });
  }

  let body;
  try {
    const raw = await request.text();
    if (raw.length > 24_000) return response(413, { error: "Request is too large." });
    body = JSON.parse(raw);
  } catch {
    return response(400, { error: "Invalid request." });
  }
  if (!body || typeof body !== "object" || !sectionDirections[body.section] ||
      !validateMessages(body.messages)) {
    return response(400, { error: "Invalid chat request." });
  }

  const user = verifyTelegramUser(body.initData, botToken);
  if (!user) return response(401, { error: "Telegram authorization expired. Reopen the Mini App." });

  try {
    const rateLimit = await fetch(`${supabaseUrl}/rest/v1/rpc/allow_community_ai_request`, {
      method: "POST",
      headers: {
        apikey: serviceKey,
        authorization: `Bearer ${serviceKey}`,
        "content-type": "application/json",
      },
      body: JSON.stringify({ p_user_id: user.id }),
      signal: AbortSignal.timeout(5000),
    });
    if (!rateLimit.ok) {
      console.error("Supabase AI rate limit check failed", rateLimit.status, await rateLimit.text());
      return response(503, { error: "AI chat is temporarily unavailable." });
    }
    if (await rateLimit.json() !== true) {
      return response(429, { error: "You've reached the chat limit. Please try again later." });
    }

    const languageCode = user.language_code?.split("-")[0];
    const language = languageNames[languageCode] || "English";
    const aiResponse = await fetch(apiUrl, {
      method: "POST",
      headers: {
        authorization: `Bearer ${apiKey}`,
        "content-type": "application/json",
      },
      body: JSON.stringify({
        model,
        max_tokens: 800,
        messages: [
          {
            role: "system",
            content: `You are DESH, a supportive, age-appropriate AI assistant for teenagers. Be warm, clear, respectful, and non-judgmental. Use short paragraphs, simple language, and practical next steps. Avoid unnecessary jargon. Do not ask for identifying or sensitive personal information. You are not a doctor, therapist, or emergency service; do not diagnose. If the user may be in immediate danger, encourage them to contact local emergency services and a trusted adult now. Do not claim to have contacted anyone for them. Reply in ${language}. ${sectionDirections[body.section]}`,
          },
          ...body.messages,
        ],
      }),
      signal: AbortSignal.timeout(25_000),
    });
    if (!aiResponse.ok) {
      console.error("AI provider returned HTTP", aiResponse.status);
      return response(502, { error: "AI could not reply right now. Please try again." });
    }
    const data = await aiResponse.json();
    const reply = data?.choices?.[0]?.message?.content;
    if (typeof reply !== "string" || !reply.trim()) {
      console.error("AI provider returned an invalid response");
      return response(502, { error: "AI returned an empty reply. Please try again." });
    }
    return response(200, { reply: reply.trim().slice(0, 8000) });
  } catch (error) {
    console.error("AI chat request failed", error);
    return response(502, { error: "AI service is temporarily unavailable." });
  }
};

export const config = { path: "/api/chat" };
