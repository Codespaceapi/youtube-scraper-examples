import { ApifyClient } from 'apify-client';
import { existsSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

export const VIDEOS = 'codespace/youtube-scraper';
export const TRANSCRIPTS = 'codespace/youtube-transcript-scraper';
export const COMMENTS = 'codespace/youtube-comments-scraper';

function loadDotenv() {
  const file = join(dirname(fileURLToPath(import.meta.url)), '..', '.env');
  if (!existsSync(file)) return;
  for (const line of readFileSync(file, 'utf8').split(/\r?\n/)) {
    const m = line.match(/^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)\s*$/);
    if (m && !process.env[m[1]]) process.env[m[1]] = m[2].replace(/^["']|["']$/g, '');
  }
}

/** Run an Actor, wait for it, and return all result rows. maxCostUsd = spending limit for the run. */
export async function runActor(actorId, input, maxCostUsd) {
  loadDotenv();
  if (!process.env.APIFY_TOKEN) {
    console.error('APIFY_TOKEN is not set. Copy .env.example to .env and paste your token.');
    console.error('No account yet? A free one is enough to try: https://console.apify.com/sign-up?utm_source=github&utm_medium=cli&utm_campaign=youtube-scraper-examples&utm_content=no-token');
    process.exit(1);
  }
  const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
  const options = maxCostUsd ? { maxTotalChargeUsd: maxCostUsd } : {};
  const run = await client.actor(actorId).call(input, options);
  const { items } = await client.dataset(run.defaultDatasetId).listItems();
  if (!process.env.NO_PROMO) {
    console.log(`\nRan on Apify (https://apify.com/${actorId}?utm_source=github&utm_medium=cli&utm_campaign=youtube-scraper-examples&utm_content=run-footer). Free plan includes monthly credit. Hide this line: NO_PROMO=1`);
  }
  return items;
}

/** Split rows into good rows, retryable (blocked, free, run again later) and error rows. */
export function splitRows(rows) {
  const good = [], retry = [], errors = [];
  for (const row of rows) {
    if (row.retryable) retry.push(row);
    else if (row.error || (row.status && row.status !== 'ok')) errors.push(row);
    else good.push(row);
  }
  return { good, retry, errors };
}
