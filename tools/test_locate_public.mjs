import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { locate, matchWords, position } from './gas-locate.mjs'

const read = name => JSON.parse(readFileSync(new URL(name, import.meta.url), 'utf8'))
const shots = read('../episodes/ep001-fx6-s0.1/timeline/beats.json')
const { durationMs, chapters } = read('../editorial/physical-chemistry/videos/pcx-001.json')
const sections = chapters.map(c => c.startMs / 1000)
const playback = [{ number: '001', start: 0, end: durationMs / 1000, sections, shots }]
const rows = shots.flatMap((s, j) => s.cues.map(([start, , text], k) => ({
  i: 0, j, k, text, title: '', time: s.start + start
})))
for (const row of rows) {
  const { j, k, time } = row
  assert.deepEqual(locate(playback, '001/' + (j+1) + '/' + (k+1), rows), [row])
  const msec = Math.round(time * 1000)
  const stamp = Math.floor(msec / 60000) + ':' + (msec % 60000 / 1000).toFixed(3).padStart(6, '0')
  assert.deepEqual(locate(playback, '第1集 ' + stamp, rows), [row])
}
sections.forEach((t, i) => assert.equal(position(playback, t).part, i))
assert.deepEqual(locate(playback, '07:45.600', rows), [])
assert.deepEqual(locate(playback, '2/1/1', rows), [])
assert.deepEqual(locate(playback, '00:60', rows), [])
const sample = ['三十', '五千帕', '一百三十五千帕', '负三十五千帕'].map((text, k) => ({ i: 0, j: 0, k, text, title: '' }))
assert.deepEqual(matchWords('35 kPa', sample), [sample[0]])
assert.deepEqual(matchWords('−35 kPa', sample), [sample[3]])
assert.deepEqual(matchWords('35 Pa', sample), [])
sample[0].i = 1
assert.deepEqual(matchWords('35 kPa', sample), [])
console.log(rows.length + ' 条字幕与章节时码、数值、跨句和跨集边界检查通过')
