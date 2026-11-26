const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync(require.resolve('../../shell/plugins/bar/Bar.qml'), 'utf8');
let refreshes = 0;
const context = vm.createContext({
  requestedTransparent: false, transparent: false,
  foregroundAnimationEnabled: true, foregroundRequestTransparent: true,
  themeForeground: '#ffffff', shell: null,
  restoreForegroundAnimation() {},
  scheduleTransparentForegroundRefresh() { refreshes++; },
  console
});
context.root = context;
for (const name of ['setRequestedTransparency', 'toggleTransparency']) {
  const match = source.match(new RegExp('  function ' + name + '\\([^]*?\\n  \\}'));
  assert.ok(match, name);
  vm.runInContext(match[0], context);
}
const reader = source.match(/      onRead: function\(line\) \{([\s\S]*?)\n      \}/);
assert.ok(reader, 'contrast sample reader');
vm.runInContext('function receiveSample(line) {' + reader[1] + '\n}', context);

// No sampler response: slow, missing or failed helpers must not block toggles.
context.toggleTransparency();
assert.equal(context.transparent, true, 'show transparency before any samples arrive');
context.toggleTransparency();
assert.equal(context.transparent, false, 'a second toggle responds while sampling is pending');
context.receiveSample('{"samples":{"eDP-1":["#000000"]}}');
assert.equal(context.transparent, false, 'late samples cannot undo an opaque toggle');
context.toggleTransparency();
assert.equal(context.transparent, true);
context.receiveSample('invalid output');
assert.equal(context.transparent, true, 'bad sampler output cannot block transparency');
context.receiveSample('{"samples":{"eDP-1":["#ffffff"]}}');
assert.equal(context.localForegroundSamples['eDP-1'][0], '#ffffff', 'contrast still refreshes');
assert.equal(refreshes, 3);
console.log('PASS: immediate bar transparency, repeated toggles, delayed contrast and invalid sampler output');

// Repeated layout/style notifications must not keep launching samplers after
// the same inputs have already produced colors. Genuine input changes still
// queue one latest request while a process is in flight.
let starts = 0;
let running = false;
context.transparentForegroundProc = {command: []};
Object.defineProperty(context.transparentForegroundProc, 'running', {
  get() { return running; }, set(value) { running = value; if (value) starts++; }
});
Object.assign(context, {foregroundRequestKey:'',foregroundWallpaperRevision:0,
  useTransparentForeground:true,barSize:28,position:'top',themeContrastForeground:'#111111',
  Quickshell:{screens:[{name:'HDMI-A-1',width:2048,height:1152,x:0,y:0,devicePixelRatio:1.25}]},
  colorHex(color) { return color; }, opaqueBarSample() { return '#222222'; }});
for (const name of ['foregroundSampleKey','invalidateForegroundSamples','refreshTransparentForeground','refreshOpaqueForeground']) {
  const match=source.match(new RegExp('  function '+name+'\\([^]*?\\n  \\}'));
  assert.ok(match,name);vm.runInContext(match[0],context);
}
context.refreshTransparentForeground();assert.equal(starts,1);
running=false;
for(let i=0;i<100;i++)context.refreshTransparentForeground();
assert.equal(starts,1,'unchanged notifications must not start new helper processes');
context.barSize=32;context.refreshTransparentForeground();assert.equal(starts,2);
context.themeForeground='#eeeeee';context.refreshTransparentForeground();
assert.equal(starts,2,'no concurrent sampler');assert.equal(context.foregroundRefreshPending,true);
running=false;context.refreshTransparentForeground();assert.equal(starts,3,'latest pending inputs run once');
running=false;context.Quickshell.screens[0].devicePixelRatio=1.6;
context.refreshTransparentForeground();assert.equal(starts,4,'scale changes invalidate sampling');
running=false;context.invalidateForegroundSamples();context.refreshTransparentForeground();
assert.equal(starts,5,'wallpaper notifications invalidate sampling');
running=false;context.requestedTransparent=false;context.refreshOpaqueForeground();
assert.equal(starts,6);assert.ok(context.transparentForegroundProc.command.includes('--opaque'));
running=false;context.refreshOpaqueForeground();assert.equal(starts,6);
console.log('PASS: sampler deduplication, pending changes, wallpaper/geometry invalidation and opaque transition');
