// Top comments of a video.   node node/03_comments.mjs https://youtu.be/aircAruvnKk 100
import { COMMENTS, runActor, splitRows } from './common.mjs';

const url = process.argv[2] ?? 'https://www.youtube.com/watch?v=aircAruvnKk';
const limit = Number(process.argv[3] ?? 100);

const rows = await runActor(
  COMMENTS,
  { startUrls: [{ url }], maxComments: limit, sortCommentsBy: 'TOP_COMMENTS', includeReplies: false },
  Math.max(1, limit * 0.003),
);
const { good } = splitRows(rows);
for (const c of good.slice(0, 10)) console.log(`${c.voteCount} likes | ${c.author}: ${c.comment}`);
console.log(`${good.length} comments`);
