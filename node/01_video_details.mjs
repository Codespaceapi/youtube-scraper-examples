// Details of one or more videos.   node node/01_video_details.mjs https://youtu.be/aircAruvnKk
import { VIDEOS, runActor, splitRows } from './common.mjs';

const links = process.argv.slice(2);
if (!links.length) links.push('https://www.youtube.com/watch?v=aircAruvnKk');

const rows = await runActor(
  VIDEOS,
  { startUrls: links.map((url) => ({ url })), maxResults: links.length },
  1,
);
const { good, retry, errors } = splitRows(rows);
console.log(`${good.length} ok, ${retry.length} blocked (free), ${errors.length} with an error note`);
for (const v of good) {
  console.log(`${v.title}\n  views=${v.viewCount} likes=${v.likes} comments=${v.commentsCount} channel=${v.channelName}`);
}
