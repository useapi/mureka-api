# Turn a picture into a song with the Mureka API (Node.js and Python)

Give Mureka a photo or a drawing and get two songs that fit it, through the [Mureka API](https://useapi.net/docs/api-mureka-v1?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) by [useapi.net](https://useapi.net/?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api). You can add a line that says what music you want, or leave it to Mureka.

`picture-to-song.mjs` (Node.js) and `picture-to-song.py` (Python) do the same thing. Each uploads the picture with [POST /files](https://useapi.net/docs/api-mureka-v1/post-mureka-files?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api), asks for the songs with [POST /music/create](https://useapi.net/docs/api-mureka-v1/post-mureka-music-create?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api), polls [GET /jobs/`jobid`](https://useapi.net/docs/api-mureka-v1/get-mureka-jobs-jobid?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) until they are ready, and saves both in `output/`.

<img src="https://media.useapi.net/blog/2026-12-19-261219/fox-sunrise-kling-image-4.0-8k-reduced.jpg" alt="The picture sent to Mureka: a red fox in the snow at sunrise" width="480">

With the prompt "calm winter morning", Mureka made two versions of an instrumental it named "Pale Sunrise" from this picture:

- [Pale Sunrise, version 1](https://media.useapi.net/mureka/2026-12-23-picture-to-song-example/mureka-picture-song-pale-sunrise-1.m4a) (M4A, 2:47)
- [Pale Sunrise, version 2](https://media.useapi.net/mureka/2026-12-23-picture-to-song-example/mureka-picture-song-pale-sunrise-2.m4a) (M4A, 3:11)

## Prerequisites

- [Node.js](https://nodejs.org) v21 or newer or [Python](https://www.python.org) 3.x (neither has any dependencies to install)
- A useapi.net [API token](https://useapi.net/docs/start-here/setup-useapi?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api)
- A connected [Mureka account](https://useapi.net/docs/start-here/setup-mureka?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api) with a paid plan

## Usage

```bash
node ./picture-to-song.mjs <API_TOKEN> <PICTURE> [PROMPT] [ACCOUNT]
# or, equivalently, with Python:
python3 ./picture-to-song.py <API_TOKEN> <PICTURE> [PROMPT] [ACCOUNT]
```

For example:

```bash
node ./picture-to-song.mjs <API_TOKEN> ./fox.jpg "calm winter morning"
```

- `PICTURE`: a jpg, png or webp file of up to 100 MB. None is included in this repo.
- `PROMPT`: the music you want for the picture. Pass `""` to skip it and still name an account.
- `ACCOUNT`: your Mureka account id or its email. You need it only with more than one account.

## Good to know

- One request costs 60 Gold for two songs, on every Mureka model.
- Anyone who has the link of an uploaded picture can open it, so don't use a private one.
- The songs run on the account that holds the picture.
- API access is a flat [useapi.net subscription](https://useapi.net/docs/subscription?utm_source=github.com&utm_medium=referral&utm_campaign=mureka-api), with no charge for each call from us.

---

Support: [Discord](https://discord.gg/w28uK3cnmF) · [Telegram](https://t.me/use_api) · [YouTube](https://www.youtube.com/@useapi-net)
