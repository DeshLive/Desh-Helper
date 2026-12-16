# DESH

DESH is a multilingual Telegram assistant for teenagers. This first increment
provides a working bot foundation: English, Russian, Ukrainian, and Polish
menus; a cyberpunk-inspired chat interface; AI chat with section-specific
guidance; short-lived conversation context; chat clearing; and direct links to
the DESH website and creator. A responsive Telegram Mini App is available in `webapp/`;
deploy it as a static Netlify site and set its HTTPS URL as `WEBAPP_URL` to
show the Mini App launch button in Telegram.

The quiz arcade includes short math, geography, English, and DESH-interest
challenges with answer explanations and scores. The public DESH quiz is limited
to the creator's general interests (business, programming, motorcycles, and
favorite games); it deliberately excludes birthdays and names of friends or family.
The anonymous feedback form sends text to the configured creator ID without
including the sender's name or username. Telegram ID is processed in memory for
delivery and a per-process rate limit; feedback text is not stored by the bot.

## Requirements

- Python 3.11+
- A Telegram bot token from [@BotFather](https://t.me/BotFather)
- A Google AI Studio API key (or another OpenAI-compatible chat completions provider)

## Run locally

1. Create and activate a virtual environment.
2. Install the project: `python -m pip install -e .`.
3. Copy `.env.example` to `.env` and set `BOT_TOKEN` and `AI_API_KEY`.
4. The example environment file is preset for Google AI Studio and the DESH
   website/contact. Set `AI_API_URL`, `AI_MODEL`, `HUMAN_CONTACT_URL`, or
   `WEBSITE_URL` only if you want to override those defaults.
5. To receive anonymous feedback, message the bot privately with `/myid`, start
   the bot from your creator account, and set `CREATOR_TELEGRAM_ID` to that
   numeric ID in the environment. Leave it empty to disable feedback delivery.
6. In Bash, load the variables and run the bot:

   ```sh
   set -a
   . ./.env
   set +a
   desh-bot
   ```

The bot does not load `.env` automatically. Keep real credentials out of GitHub.

Run the tests with `python -m unittest discover -s tests -v`.

Open the quiz arcade from the main menu or use `/quiz`.
Use `/myid` in a private chat to see your Telegram ID and `/cancel` to stop
writing anonymous feedback.

## Telegram Mini App

The cyberpunk interface is in `webapp/`; Netlify publishes this folder and
serves the community endpoint from `netlify/functions/`. Set the deployed HTTPS
URL as `WEBAPP_URL` in the bot's environment and restart the bot.

### Community features setup

Profiles, avatar presets, friends, clans, and the leaderboard use Supabase.
Create a Supabase project, run `supabase/community.sql` in its SQL editor, then
set these environment variables:

- In Netlify, set `BOT_TOKEN`, `SUPABASE_URL`, and
  `SUPABASE_SERVICE_ROLE_KEY` for the Functions runtime. To use the in-app AI
  chat, also set `AI_API_KEY`; optionally copy `AI_API_URL` and `AI_MODEL` from
  `.env.example`. The service-role key and AI key must remain server-side and
  must never be added to the `webapp/` files. Then redeploy.
- In the bot host, set `SUPABASE_URL` and `SUPABASE_SERVICE_ROLE_KEY` to save
  completed quiz scores. The bot can continue running without these optional
  values, but leaderboard scores will not be recorded.

Telegram Mini App `initData` is verified by Netlify Functions before community
or AI operations. The in-app AI chat sends up to six recent messages to the
configured AI provider and keeps its conversation only in browser memory. A
Supabase per-user limit caps chat at 8 requests per minute and 100 per day.
Run the updated `supabase/community.sql` to add its rate-limit function.
Profiles use a chosen nickname and preset avatar; public leaderboard visibility
is off by default. Friends can be blocked and reported. The Mini App does not
upload profile photos or expose Telegram names/usernames to other players. If
Telegram requests domain configuration, follow the prompt in @BotFather for the
deployed domain.

## Current scope and privacy

- The selected language and chat context are kept in process memory only. They
  are cleared when the bot restarts; `/clear` clears the current chat context.
- No names, phone numbers, addresses, or message history are written to a
  database. Telegram necessarily provides the bot with a Telegram user ID.
- Messages are sent to the AI provider configured by the operator. Users are
  reminded not to share sensitive details.
- The bot is not a medical, mental-health, or emergency service. When immediate
  danger is mentioned, its instructions encourage contacting local emergency
  services and a trusted adult.
- The menu links to `@desh_contact` and `https://desh-website.netlify.app` by
  default. Configure a different destination with `HUMAN_CONTACT_URL` or
  `WEBSITE_URL`.

This is an early MVP foundation, not a substitute for a safeguarding review
before inviting minors to use the bot.
