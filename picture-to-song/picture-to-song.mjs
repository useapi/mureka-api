#!/usr/bin/env node
// Turn a picture into two songs that fit it, with the Mureka API by useapi.net.
// Docs: https://useapi.net/docs/api-mureka-v1/post-mureka-music-create
//
// Usage: node ./picture-to-song.mjs <API_TOKEN> <PICTURE> [PROMPT] [ACCOUNT]
//
// Uploads the jpg, png or webp (POST /files with use=soundtrack), asks for the songs (POST /music/create),
// polls the job (GET /jobs/{jobid}) and downloads both songs into output/.
// PROMPT says what music you want, such as "calm piano for a winter morning". Left out, Mureka decides from the picture.
// ACCOUNT is your Mureka account id or its email. Needed only with more than one account.
//
// One request uses 60 Gold for two songs, on every model, and needs a paid Mureka plan.
// Anyone who has the link of an uploaded picture can open it, so don't use a private one.

import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { extname, join } from 'node:path'

const API = 'https://api.useapi.net/v1/mureka'
const POLL_SECONDS = 10
const MIME = { '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp' }

const [token, picture, prompt, accountArg] = process.argv.slice(2)
if (!token || !picture) {
  console.error('Usage: node ./picture-to-song.mjs <API_TOKEN> <PICTURE> [PROMPT] [ACCOUNT]')
  process.exit(1)
}
const sleep = s => new Promise(r => setTimeout(r, s * 1000))

// Any answer that is not 2xx stops the script with the API's own text.
const api = async (method, path, { json, file, type } = {}) => {
  const res = await fetch(`${API}${path}`, {
    method,
    headers: { Authorization: `Bearer ${token}`, ...(json || file ? { 'Content-Type': type ?? 'application/json' } : {}) },
    body: json ? JSON.stringify(json) : file,
  })
  const body = await res.json().catch(() => ({}))
  if (!res.ok) throw new Error(`${method} ${path.split('?')[0]}: ${res.status} ${body.error ?? JSON.stringify(body)}`)
  return body
}

const pickAccount = async () => {
  const accounts = Object.values(await api('GET', '/accounts'))
  const found = accountArg
    ? accounts.find(a => a.account === accountArg || a.email === accountArg)
    : accounts.length === 1 ? accounts[0] : undefined
  if (!found) throw new Error(`Name one of your Mureka accounts: ${accounts.map(a => a.account).join(', ')}`)
  return found.account
}

const main = async () => {
  const type = MIME[extname(picture).toLowerCase()]
  if (!type) throw new Error(`${picture}: use a jpg, png or webp picture`)
  const file = await readFile(picture)
  const account = await pickAccount()

  const { id } = await api('POST', `/files?${new URLSearchParams({ account, use: 'soundtrack' })}`, { file, type })
  console.log(`Uploaded ${picture}: ${id}`)

  // The songs use Gold, so this call is sent once and never repeated.
  const { jobid } = await api('POST', '/music/create', { json: { account, soundtrack_id: id, ...(prompt ? { prompt } : {}), async: true } })
  console.log(`Job ${jobid}, a song takes 30 to 90 seconds`)

  let job
  do {
    await sleep(POLL_SECONDS)
    job = await api('GET', `/jobs/${encodeURIComponent(jobid)}`)
  } while (job.status === 'created')
  if (job.status === 'failed') throw new Error(`The job failed: ${job.error}`)

  await mkdir('output', { recursive: true })
  for (const [n, song] of job.response.songs.entries()) {
    const name = join('output', `${song.title.replace(/[\\/:*?"<>|]/g, '_')}-${n + 1}${extname(new URL(song.mp3_url).pathname) || '.mp3'}`)
    const res = await fetch(song.mp3_url)
    if (!res.ok) throw new Error(`download: ${res.status}`)
    await writeFile(name, Buffer.from(await res.arrayBuffer()))
    console.log(`${song.title}, ${Math.round(song.duration_milliseconds / 1000)} s, ${song.description}: ${name}`)
  }
}

main().catch(e => { console.error(e.message); process.exit(1) })
