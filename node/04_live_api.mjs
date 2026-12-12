// Live HTTP APIs (Node 18+, no extra packages).   node node/04_live_api.mjs
import { existsSync, readFileSync } from 'node:fs';

if (existsSync('.env')) {
  for (const line of readFileSync('.env', 'utf8').split(/\r?\n/)) {
    const m = line.match(/^\s*APIFY_TOKEN\s*=\s*(.*)\s*$/);
    if (m && !process.env.APIFY_TOKEN) process.env.APIFY_TOKEN = m[1];
  }
}
const headers = { Authorization: `Bearer ${process.env.APIFY_TOKEN}` };

const transcript = await fetch(
  'https://codespace--youtube-transcript-scraper.apify.actor/?url=https://youtu.be/8jPQjjsBbIc&languages=en',
  { headers },
);
console.log('transcript:', transcript.status, (await transcript.text()).slice(0, 200));

const search = await fetch(
  'https://codespace--youtube-scraper.apify.actor/search?q=espresso+tutorial&maxResults=5&dateFilter=week',
  { headers },
);
console.log('search:', search.status, (await search.text()).slice(0, 200));
