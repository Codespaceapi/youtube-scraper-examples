// Transcript of one video.   node node/02_transcript.mjs https://youtu.be/8jPQjjsBbIc en
import { TRANSCRIPTS, runActor } from './common.mjs';

const url = process.argv[2] ?? 'https://www.youtube.com/watch?v=8jPQjjsBbIc';
const language = process.argv[3] ?? 'en';

const [row] = await runActor(TRANSCRIPTS, { urls: [url], languages: [language] }, 0.5);
console.log('status:', row.status);
if (row.status === 'ok') {
  console.log(`${row.title} (${row.wordCount} words)`);
  for (const seg of row.segments.slice(0, 5)) console.log(`  [${seg.start.toFixed(2)}s] ${seg.text}`);
} else {
  console.log('No transcript. See docs/errors-and-edge-cases.md for what each status means.');
}
