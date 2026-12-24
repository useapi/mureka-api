#!/usr/bin/env python3
"""Turn a picture into two songs that fit it, with the Mureka API by useapi.net.
Docs: https://useapi.net/docs/api-mureka-v1/post-mureka-music-create

Usage: python3 ./picture-to-song.py <API_TOKEN> <PICTURE> [PROMPT] [ACCOUNT]

Uploads the jpg, png or webp (POST /files with use=soundtrack), asks for the songs (POST /music/create),
polls the job (GET /jobs/{jobid}) and downloads both songs into output/. Standard library only.
PROMPT says what music you want, such as "calm piano for a winter morning". Left out, Mureka decides from the picture.
ACCOUNT is your Mureka account id or its email. Needed only with more than one account.

One request uses 60 Gold for two songs, on every model, and needs a paid Mureka plan.
Anyone who has the link of an uploaded picture can open it, so don't use a private one.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = 'https://api.useapi.net/v1/mureka'
POLL_SECONDS = 10
# Some servers refuse Python's default User-Agent.
AGENT = {'User-Agent': 'picture-to-song.py'}
MIME = {'.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp'}

if len(sys.argv) < 3:
    sys.exit('Usage: python3 ./picture-to-song.py <API_TOKEN> <PICTURE> [PROMPT] [ACCOUNT]')
TOKEN, PICTURE = sys.argv[1:3]
PROMPT = sys.argv[3] if len(sys.argv) > 3 else ''
ACCOUNT_ARG = sys.argv[4] if len(sys.argv) > 4 else ''


def api(method, path, body=None, content_type='application/json'):
    """Any answer that is not 2xx stops the script with the API's own text."""
    headers = {**AGENT, 'Authorization': f'Bearer {TOKEN}'}
    if body is not None:
        headers['Content-Type'] = content_type
    req = urllib.request.Request(f'{API}{path}', data=body, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req) as res:
            return json.loads(res.read() or b'{}')
    except urllib.error.HTTPError as e:
        text = e.read().decode('utf-8', 'replace')
        try:
            text = json.loads(text).get('error') or text
        except ValueError:
            pass
        sys.exit(f'{method} {path.split("?")[0]}: {e.code} {text}')


def download(url, file):
    with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT)) as res, open(file, 'wb') as f:
        f.write(res.read())


def pick_account():
    accounts = list(api('GET', '/accounts').values())
    if ACCOUNT_ARG:
        found = [a for a in accounts if ACCOUNT_ARG in (a['account'], a.get('email'))]
    else:
        found = accounts if len(accounts) == 1 else []
    if not found:
        sys.exit(f'Name one of your Mureka accounts: {", ".join(a["account"] for a in accounts)}')
    return found[0]['account']


def main():
    mime = MIME.get(os.path.splitext(PICTURE)[1].lower())
    if not mime:
        sys.exit(f'{PICTURE}: use a jpg, png or webp picture')
    with open(PICTURE, 'rb') as f:
        data = f.read()
    account = pick_account()

    query = urllib.parse.urlencode({'account': account, 'use': 'soundtrack'})
    picture_id = api('POST', f'/files?{query}', data, mime)['id']
    print(f'Uploaded {PICTURE}: {picture_id}')

    # The songs use Gold, so this call is sent once and never repeated.
    body = {'account': account, 'soundtrack_id': picture_id, 'async': True}
    if PROMPT:
        body['prompt'] = PROMPT
    jobid = api('POST', '/music/create', json.dumps(body).encode())['jobid']
    print(f'Job {jobid}, a song takes 30 to 90 seconds')

    while True:
        time.sleep(POLL_SECONDS)
        job = api('GET', f'/jobs/{urllib.parse.quote(jobid, safe="")}')
        if job['status'] != 'created':
            break
    if job['status'] == 'failed':
        sys.exit(f'The job failed: {job.get("error")}')

    os.makedirs('output', exist_ok=True)
    for n, song in enumerate(job['response']['songs'], 1):
        title = re.sub(r'[\\/:*?"<>|]', '_', song['title'])
        ext = os.path.splitext(urllib.parse.urlparse(song['mp3_url']).path)[1] or '.mp3'
        name = os.path.join('output', f'{title}-{n}{ext}')
        download(song['mp3_url'], name)
        print(f'{song["title"]}, {round(song["duration_milliseconds"] / 1000)} s, {song["description"]}: {name}')


if __name__ == '__main__':
    main()
