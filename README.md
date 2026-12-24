# Mureka API examples: V9.5 songs, your own voice, stems and sheet music (useapi.net)

Node.js and Python examples for the [Mureka API](https://useapi.net/docs/api-mureka-v1?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) by [useapi.net](https://useapi.net/?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api), a Suno and Udio alternative. Make full songs from your lyrics or a description with Mureka V9.5, sing them in your own voice, remix your own recordings, and get stems, sheet music and speech. It runs on your [Mureka subscription](https://www.mureka.ai/subscribe): Free, Pro $10 or Premier $30 a month (as of December 2026). You need no Mureka developer account and no prepaid balance. useapi.net is a third-party service, not affiliated with Mureka or Kunlun Tech.

<a href="https://useapi.net/docs/articles/mureka-sheet-music?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api"><img src="https://media.useapi.net/articles/2026-10-18-mureka-sheet-music/mureka-score-coffee-makes-my-day-staff-page1.png" alt="Sheet music made with the Mureka API: page 1 of the song Coffee Makes My Day, with the vocal melody, the lyrics and the chords" width="420"></a>

*A song made with the Mureka API and its sheet music from one more call. [Hear the song and see the request](https://useapi.net/docs/articles/mureka-sheet-music?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api).*

## New in December 2026

- **December 23:** clone a speaking voice from an mp3 and use it right away in the form on the [speech page](https://useapi.net/docs/api-mureka-v1/post-mureka-speech?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api).
- **December 21:** [music for a picture](https://useapi.net/docs/api-mureka-v1/post-mureka-music-create?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api). Upload a jpg, png or webp and get two songs that fit it.
- **December 21:** [remix your own recording](https://useapi.net/docs/api-mureka-v1/post-mureka-music-remix?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api), or only a part of it. Files you uploaded on mureka.ai work too.
- **December 20:** set the [length of a song](https://useapi.net/docs/api-mureka-v1/post-mureka-music-create-advanced?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) (`duration`) and how freely Mureka plays with your style (`wildness`) on V9.5.

## Models and features

| Model or feature | What it does | Docs |
|---|---|---|
| **Mureka V9.5** | The default model: two songs per request, up to 5 minutes long. The only model that takes `duration` and `wildness` | [POST /music/create-advanced](https://useapi.net/docs/api-mureka-v1/post-mureka-music-create-advanced?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| **Mureka V9, V8, O2, V7.6, V7.5-all** | The other song models. V7.5-all is the one for a free Mureka account | [All models](https://useapi.net/docs/api-mureka-v1?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api#models) |
| **Song from a prompt** | Mureka writes the lyrics and sings them | [POST /music/create](https://useapi.net/docs/api-mureka-v1/post-mureka-music-create?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| **Song from your lyrics** | Your words, with a style, a reference track, a melody or a voice of your choice | [POST /music/create-advanced](https://useapi.net/docs/api-mureka-v1/post-mureka-music-create-advanced?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| **Song length and wildness** | `duration` from 120 to 300 seconds (the song can come out longer or shorter), `wildness` from 0 to 100 | [POST /music/create-advanced](https://useapi.net/docs/api-mureka-v1/post-mureka-music-create-advanced?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| **Music for a picture** | Two songs that fit your jpg, png or webp, for 60 Gold on a paid Mureka plan | [POST /files](https://useapi.net/docs/api-mureka-v1/post-mureka-files?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api), [POST /music/create](https://useapi.net/docs/api-mureka-v1/post-mureka-music-create?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| **Instrumental music** | Two tracks without vocals from a description or a reference track | [POST /music/create-instrumental](https://useapi.net/docs/api-mureka-v1/post-mureka-music-create-instrumental?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| **Your own voice as the singer** | Upload a clip and use it once, or make a reusable character. Mureka Premier | [POST /files/vocal](https://useapi.net/docs/api-mureka-v1/post-mureka-files-vocal?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api), [POST /music/characters](https://useapi.net/docs/api-mureka-v1/post-mureka-music-characters?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| **Remix a song or your own recording** | A new style, or new lyrics, for a Mureka song or your mp3, wav, m4a or mp4. A part of a recording can be 10 seconds to 8 minutes long | [POST /music/remix](https://useapi.net/docs/api-mureka-v1/post-mureka-music-remix?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| **Extend a song, edit a section** | Continue a song with new lyrics, or sing one part again | [POST /music/extend](https://useapi.net/docs/api-mureka-v1/post-mureka-music-extend?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api), [POST /music/edit](https://useapi.net/docs/api-mureka-v1/post-mureka-music-edit?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| **WAV download** | The full song as one WAV file, for no Gold on Mureka Premier | [POST /music/download](https://useapi.net/docs/api-mureka-v1/post-mureka-music-download?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| **Stems with MIDI** | Up to 12 instrument and vocal tracks, or vocals and instrumental, also as a session for Ableton Live, Logic Pro, Pro Tools or Cubase. Mureka Premier | [POST /music/stems](https://useapi.net/docs/api-mureka-v1/post-mureka-music-stems?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| **Sheet music** | MusicXML and PDF from a song, a YouTube link or an uploaded file | [POST /music/score](https://useapi.net/docs/api-mureka-v1/post-mureka-music-score?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| **Text to speech with your cloned voice** | Speech in one of Mureka's voices or your own, also a conversation between several speakers. Cloning needs Mureka Premier | [POST /speech](https://useapi.net/docs/api-mureka-v1/post-mureka-speech?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api), [POST /speech/voice](https://useapi.net/docs/api-mureka-v1/post-mureka-speech-voice?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| **Lyrics video** | An mp4 with the lyrics, for songs on every model but V9.5 | [POST /music/video-generate](https://useapi.net/docs/api-mureka-v1/post-mureka-music-video-generate?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| **Lyrics** | Written from an idea, free | [POST /music/lyrics-generate](https://useapi.net/docs/api-mureka-v1/post-mureka-music-lyrics-generate?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |

## Examples

Every example has a Node.js and a Python script (`.mjs` and `.py`) with no dependencies. The three song examples read `prompts.json`, wait for each job and download every song.

| Example | What it does | Docs |
|---|---|---|
| [`music/`](./music) | Batch-generate **songs** from text prompts — AI-written lyrics, style, and mood, with **Mureka** model selection | [POST /music/create](https://useapi.net/docs/api-mureka-v1/post-mureka-music-create?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| [`lyrics-song/`](./lyrics-song) | Turn **your own lyrics** into songs, steered by genres, moods and vocal gender | [POST /music/create-advanced](https://useapi.net/docs/api-mureka-v1/post-mureka-music-create-advanced?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| [`instrumental/`](./instrumental) | Batch-generate **instrumental** tracks (no vocals) from a description | [POST /music/create-instrumental](https://useapi.net/docs/api-mureka-v1/post-mureka-music-create-instrumental?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| [`sheet-music/`](./sheet-music) | Turn a Mureka song, a **YouTube link** or a local **MP3** into **sheet music**: MusicXML, staff PDF and numbered-notation PDF (October 18, 2026) | [POST /music/score](https://useapi.net/docs/api-mureka-v1/post-mureka-music-score?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) · [tutorial](https://useapi.net/docs/articles/mureka-sheet-music?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| [`own-voice/`](./own-voice) | Sing **your own lyrics in your own voice**: upload a voice clip, use it once or make a reusable **character** (free), then list, publish and delete characters (October 18, 2026) | [POST /music/characters](https://useapi.net/docs/api-mureka-v1/post-mureka-music-characters?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) · [example post](https://useapi.net/blog/261016?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |
| [`picture-to-song/`](./picture-to-song) | Turn a **picture** into two songs that fit it: upload a jpg, png or webp and say what music you want (December 23, 2026) | [POST /music/create](https://useapi.net/docs/api-mureka-v1/post-mureka-music-create?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) |

Walkthrough of the three song examples with `curl`: [How to Generate AI Music with the Mureka API](https://useapi.net/docs/articles/mureka-bash?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api).

## Quick start

You need [Node.js](https://nodejs.org) v21 or newer **or** [Python](https://www.python.org) 3.x (neither has any dependencies to install), a useapi.net [API token](https://useapi.net/docs/start-here/setup-useapi?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api), and a connected [Mureka account](https://useapi.net/docs/start-here/setup-mureka?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) (one [$15/month subscription](https://useapi.net/docs/subscription?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) covers every useapi.net API):

```bash
git clone https://github.com/useapi/mureka-api.git
cd mureka-api/music
node ./mureka.mjs <API_TOKEN>
# or, equivalently, with Python:
python3 ./mureka.py <API_TOKEN>
```

`API_TOKEN` is your useapi.net token. The optional second argument is your Mureka account id (or its email) — only needed when you have more than one account configured; with a single account it is auto-selected. Edit `prompts.json` in each folder to queue your own prompts. Every supported parameter is documented on the [POST /music/create](https://useapi.net/docs/api-mureka-v1/post-mureka-music-create?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) endpoint page.

## MCP server

[![Mureka MCP connector](https://glama.ai/mcp/connectors/net.useapi/mureka/badges/score.svg)](https://glama.ai/mcp/connectors/net.useapi/mureka)

useapi.net also runs a hosted [Model Context Protocol](https://modelcontextprotocol.io) server for Mureka, so an AI assistant such as Claude Code, Cursor or VS Code Copilot can use it with your Mureka subscription. It has 40 tools: songs from a prompt or your lyrics (style, length, voice, character, reference track or melody), music for a picture, instrumentals and lyrics, extend, section edits, remixes of a song or your own recording, WAV downloads, stems with MIDI and DAW sessions, sheet music (MusicXML and PDF), characters that make your own voice a reusable singer, uploads, YouTube import, and speech with voice cloning. Nothing to install or run locally.

- Endpoint: `https://api.useapi.net/v1/mureka/mcp`
- Transport: Streamable HTTP
- Authorization: your useapi.net API token in the `Authorization: Bearer …` header, and an account connected with the [Mureka setup](https://useapi.net/docs/start-here/setup-mureka?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api)
- Listed in the official MCP Registry as `net.useapi/mureka`

Claude Code:

```bash
claude mcp add --transport http useapi-mureka https://api.useapi.net/v1/mureka/mcp --header "Authorization: Bearer YOUR_API_TOKEN"
```

Cursor, VS Code, Windsurf and the full tool list: [Mureka MCP server docs](https://useapi.net/docs/api-mureka-v1/mcp?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api). useapi.net is a third-party API, not affiliated with Mureka or Kunlun Tech.

## Use with Claude Code

This repo is also a Claude Code plugin marketplace. The plugin adds the hosted Mureka MCP server, and reads your token from the `USEAPI_TOKEN` environment variable, so set it before you start Claude Code:

```bash
export USEAPI_TOKEN=user:12345-...      # your useapi.net API token
```

Then, inside Claude Code:

```
/plugin marketplace add useapi/mureka-api
/plugin install mureka@useapi-mureka
```

On Claude Code 2.1.275 or later, `/plugin install mureka --marketplace useapi/mureka-api` does both in one step. Run `/mcp` to check that `useapi-mureka` is connected.

## Use with Gemini CLI

This repo is also a Gemini CLI extension with the same MCP server:

```bash
gemini extensions install https://github.com/useapi/mureka-api
```

The install asks for your useapi.net API token and keeps it in the system keychain. Change it later with `gemini extensions config useapi-mureka`, and check the connection with `gemini mcp list`.

## Common questions

<!-- Figures from useapi.net/docs/api-mureka-v1 (December 2026): Pro $10/month, Premier $30/month, a V9.5 or V9 song is 15 Gold = 3 cents on Pro and 2.25 on Premier, a V8 song 12 Gold = 2.4 and 1.8, O2 20 Gold = 4 and 3 cents, 10 generations (20 songs) at once per Pro or Premier account and 2 generations on a free one, own voice as the singer Premier only, sheet music 10 Gold = 2 and 1.5 cents. Read again 2026-12-23, with $3.50 for each voice (normally $5) and $0.20 for a score on the official API. Official, per that page (verified live 2026-12-18): https://platform.mureka.ai/pricing (lyrics-to-song V9.5 $0.15, prompt-to-song V9.5 $0.50, V9 / V8 / O2 $0.045, prepaid top-up from $1,000 with 5 requests at once, $5 per voice). -->

### Is there a Mureka API?

Yes, through useapi.net: it runs on your Mureka website subscription, the free plan included, while Mureka's [official API](https://platform.mureka.ai/pricing) sells prepaid balances from $1,000 (as of December 2026). You get songs on V9.5, V9, V8, O2, V7.6 and V7.5-all, your own voice as the singer on Mureka Premier, remixes, stems, sheet music and speech.

### Is there a Mureka API key?

Through useapi.net you need no Mureka platform key. You call the API with a useapi.net [API token](https://useapi.net/docs/start-here/setup-useapi?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) and connect your Mureka account once with [Setup Mureka](https://useapi.net/docs/start-here/setup-mureka?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api). Connected with its email and password, the account signs in again by itself when Mureka ends the session.

### How much does the Mureka API cost?

Through useapi.net, a V9.5 song costs about 2.3 cents on Mureka Premier ($30 a month) or 3 cents on Pro ($10 a month), when you use the whole month's Gold. The official Mureka API charges 15 cents for a V9.5 song from your lyrics and 50 cents for one from a prompt (as of December 2026). A V8 song costs 1.8 cents on Premier and 2.4 on Pro, against 4.5 cents from lyrics. Lyrics are free. See the [price table](https://useapi.net/docs/api-mureka-v1?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api#pricing). The [price calculator](https://useapi.net/prices?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api#calculator) works out the cost of your own request.

### Can the Mureka API sing in my own voice?

Through useapi.net, yes, and your voice costs nothing extra on Mureka Premier. The official Mureka API charges $3.50 for each voice (as of December 2026). Upload a clip with [POST /files/vocal](https://useapi.net/docs/api-mureka-v1/post-mureka-files-vocal?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api), or make a reusable character, then send it with your lyrics. The [`own-voice/`](./own-voice) example does all of it.

### Can the Mureka API turn a song into sheet music?

Through useapi.net, yes, for about 1.5 cents a song on Mureka Premier or 2 cents on Pro, against 20 cents on the official Mureka API (as of December 2026). It takes a Mureka song, a YouTube link or an uploaded file, and you get MusicXML and PDFs. The [`sheet-music/`](./sheet-music) example does it with one command.

### Is Mureka a Suno API alternative?

Yes, and through useapi.net you can call it today: like Suno and Udio, Mureka writes and sings a full song from one text prompt. It also takes your own lyrics, sings in your own voice on Mureka Premier, splits stems and writes sheet music. See the [Suno API alternative](https://useapi.net/docs/articles/suno-api-alternative?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) comparison.

### How many songs can I make at once?

Through useapi.net, one Mureka Pro or Premier account runs up to 10 generations at once, which is 20 songs. A free account runs 2 generations. The official API's $1,000 balance runs 5 requests at once (as of December 2026). Each useapi.net subscription covers 3 Mureka accounts, and each extra $10 a month adds 3 more.

More answers: [Mureka API questions](https://useapi.net/docs/api-mureka-v1?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api#questions).

## Tutorials and videos

- [How to Turn a Song or YouTube Link into Sheet Music with the Mureka API](https://useapi.net/docs/articles/mureka-sheet-music?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api)
- [How to Generate AI Music with the Mureka API](https://useapi.net/docs/articles/mureka-bash?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api)
- [Mureka API Music Samples](https://useapi.net/docs/articles/mureka-music-samples?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api)
- [Suno API Alternative: ACE Music, Mureka, Lyria 3.5, TemPolor and MiniMax](https://useapi.net/docs/articles/suno-api-alternative?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api). Also in [中文](https://useapi.net/docs/articles/suno-api-alternative-zh?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) · [日本語](https://useapi.net/docs/articles/suno-api-alternative-ja?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) · [Español](https://useapi.net/docs/articles/suno-api-alternative-es?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) · [Português](https://useapi.net/docs/articles/suno-api-alternative-pt?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) · [Tiếng Việt](https://useapi.net/docs/articles/suno-api-alternative-vi?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) · [Bahasa Indonesia](https://useapi.net/docs/articles/suno-api-alternative-id?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) · [ไทย](https://useapi.net/docs/articles/suno-api-alternative-th?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api)
- [Five AI Music APIs on the Same Six Briefs: ACE Music v1, TemPolor v4.8, MiniMax Music-3.0, Lyria 3.5 and Mureka V9.5](https://useapi.net/docs/articles/ai-music-flagships-compared?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api), with the [video](https://www.youtube.com/watch?v=MSUGckk4JqU). Also in [中文](https://useapi.net/docs/articles/ai-music-flagships-compared-zh?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) · [日本語](https://useapi.net/docs/articles/ai-music-flagships-compared-ja?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) · [Español](https://useapi.net/docs/articles/ai-music-flagships-compared-es?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) · [Português](https://useapi.net/docs/articles/ai-music-flagships-compared-pt?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) · [Tiếng Việt](https://useapi.net/docs/articles/ai-music-flagships-compared-vi?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) · [Bahasa Indonesia](https://useapi.net/docs/articles/ai-music-flagships-compared-id?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) · [ไทย](https://useapi.net/docs/articles/ai-music-flagships-compared-th?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api)
- [AI Music APIs Compared: Mureka vs MiniMax vs ElevenLabs vs Lyria 3 Pro](https://useapi.net/docs/articles/ai-music-api-comparison?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api)
- [How to Create AI Music Videos via API (Music, Video and Lip-Sync)](https://useapi.net/docs/articles/create-music-videos-via-api?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api)
- Songs to hear: [own voice, remix and sheet music](https://useapi.net/blog/261016?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api), [Mureka V9.5](https://useapi.net/blog/260814?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api), [speech](https://useapi.net/blog/250818?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api)
- Videos: [Music and voice cloning with Mureka](https://www.youtube.com/shorts/mZDCfVmyEoc)

More music APIs with examples: [flowmusic-api](https://github.com/useapi/flowmusic-api) (Google's Lyria 4), [acemusic-api](https://github.com/useapi/acemusic-api), [tempolor-api](https://github.com/useapi/tempolor-api) and [ai-music-comparison](https://github.com/useapi/ai-music-comparison).

## About useapi.net

[useapi.net](https://useapi.net/?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) is a third-party REST API for AI websites. The Mureka API runs on your [Mureka subscription](https://www.mureka.ai/subscribe), so you spend its Gold at website-plan rates instead of prepaid developer-API pricing. See the [model matrix](https://useapi.net/model-matrix?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) and pricing on the [API overview](https://useapi.net/docs/api-mureka-v1?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api).

Is Mureka working right now? See the [status page](https://useapi.net/status?api=mureka&utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api).

Visit our [Discord Server](https://discord.gg/w28uK3cnmF) or [Telegram Channel](https://t.me/use_api) for any support questions and concerns.

We regularly post guides and tutorials on the [YouTube Channel](https://www.youtube.com/@useapi-net).

## License

The example code in this repository is released under the [MIT License](./LICENSE). It covers the example scripts only, not the useapi.net service or API.
