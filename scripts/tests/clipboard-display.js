#!/usr/bin/env node
const assert = require('node:assert/strict');
const history = require('../../shell/plugins/clipboard/ClipboardHistory.js');

// Mirror the ListModel API and retain row identities to catch model resets.
const items = [];
let writes = 0;
const model = {
  get count() { return items.length; },
  get: i => items[i],
  append(row) { items.push({...row}); writes++; },
  set(i, row) { Object.assign(items[i], row); writes++; },
  remove(i, count) { items.splice(i, count); writes++; }
};
const rows = Array.from({length: 50}, (_, i) => ({historyIndex: i, fullText: `Item ${i}`, pinned: false}));
history.updateDisplayModel(model, rows);
const first = items[0];
writes = 0;
history.updateDisplayModel(model, rows);
assert.equal(writes, 0, 'unchanged history must not invalidate delegates');
history.updateDisplayModel(model, [{...rows[3], pinned: true}, rows[7]]);
assert.equal(items[0], first, 'filtering must retain an existing row delegate');
assert.deepEqual(items, [{...rows[3], pinned: true}, rows[7]]);
history.updateDisplayModel(model, rows);
assert.equal(items.length, 50);
assert.equal(items[0], first);
history.updateDisplayModel(model, []);
assert.equal(items.length, 0);

const full = 'x'.repeat(2000) + ' searchable-tail';
const entries = [{type: 'text', text: full, pinned: true}];
const results = history.displayRows(entries, 'searchable-tail');
assert.equal(results.length, 1, 'search must include text beyond the card preview');
assert.equal(history.cardText(results[0].fullText).length, 513);
assert.equal(entries[results[0].index].text, full, 'pasting must retain the complete payload');
assert.equal(results[0].pinned, true);
assert.equal(history.cardText('short'), 'short');
console.log('Clipboard incremental updates, search, preview bounds, and full payload preservation passed.');
