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

The static cyberpunk interface is in `webapp/`. Create a **new** Netlify site
from this GitHub repository; `netlify.toml` publishes only the `webapp/` folder.
This keeps the existing DESH website untouched. After deployment, set the new
site's HTTPS URL as `WEBAPP_URL` in the bot's environment and restart the bot.
The Mini App sends only a selected section or quiz action back to the bot; it
does not receive chat messages or Telegram credentials. If Telegram requests
domain configuration, follow the prompt in @BotFather for the deployed domain.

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
