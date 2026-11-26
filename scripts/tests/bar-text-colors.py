#!/usr/bin/env python3
"""Exercise the real sampler CLI with private files and fake image/IPC tools."""
import concurrent.futures
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest

HELPER = Path(__file__).resolve().parents[2] / 'bin/strata-bar-text-colors'

class Sampler(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='strata-bar-colors-')
        self.root = Path(self.temp.name)
        tools = self.root / 'tools'; tools.mkdir()
        self.image = self.root / 'wallpaper.jpg'; self.image.write_bytes(b'image-v1')
        current = self.root / '.local/state/strata/current'; current.mkdir(parents=True)
        (current / 'background').symlink_to(self.image)
        self.monitors = self.root / 'monitors.json'
        self.monitor = dict(name='HDMI-A-1',width=2560,height=1440,scale=1.25,transform=0,x=0,y=0)
        self.monitors.write_text(json.dumps([self.monitor]))
        self.calls = self.root / 'calls.jsonl'
        self.cache = self.root / 'cache/strata/bar-text-colors-v1.json'
        self.env = dict(os.environ, HOME=str(self.root), XDG_CACHE_HOME=str(self.root/'cache'),
                        PATH=str(tools)+':'+os.environ['PATH'], TEST_MONITORS=str(self.monitors), TEST_CALLS=str(self.calls))
        (tools/'hyprctl').write_text(f'#!{sys.executable}\nimport os\nprint(open(os.environ["TEST_MONITORS"]).read())\n')
        (tools/'magick').write_text(f'#!{sys.executable}\n'+r'''
import fcntl,json,os,sys,time
def record(stage):
 if os.environ.get('TEST_EVENTS'):
  with open(os.environ['TEST_EVENTS'],'a') as f:
   fcntl.flock(f,fcntl.LOCK_EX);f.write(json.dumps([stage,os.getpid()])+'\n');f.flush()
with open(os.environ['TEST_CALLS'],'a') as f:
 fcntl.flock(f,fcntl.LOCK_EX);f.write(json.dumps(sys.argv[1:])+'\n');f.flush()
record('start')
time.sleep(float(os.environ.get('TEST_DELAY','0')))
record('end')
if os.environ.get('TEST_FAIL')=='1':sys.exit(1)
sys.stdout.buffer.write(bytes([255,255,255])*256)
''')
        for tool in tools.iterdir(): tool.chmod(0o755)
    def tearDown(self): self.temp.cleanup()
    def run_helper(self,args=None,extra=None):
        r = subprocess.run([sys.executable,str(HELPER),*(args or ['top','28','#ffffff','#111111'])],
                           env={**self.env,**(extra or {})},capture_output=True,text=True,timeout=10)
        self.assertEqual(r.returncode,0,r.stderr)
        return json.loads(r.stdout)
    def count(self): return len(self.calls.read_text().splitlines()) if self.calls.exists() else 0
    def test_warm_cache_is_read_only_and_bounded_processing(self):
        first=self.run_helper();self.assertEqual(len(first['samples']['HDMI-A-1']),256)
        cache_time=self.cache.stat().st_mtime_ns
        for _ in range(5): self.assertEqual(self.run_helper(),first)
        self.assertEqual(self.count(),1)
        self.assertEqual(self.cache.stat().st_mtime_ns,cache_time,'cache hits must not rewrite files')
        args=json.loads(self.calls.read_text().splitlines()[0])
        for resource in ['thread','memory','map','disk']:
            i=args.index(resource); self.assertEqual(args[i-1],'-limit')
        self.assertEqual(args[args.index('thread')+1],'1')
        self.assertTrue(any(x.endswith('wallpaper.jpg[0]') for x in args))
    def test_invalidation_tracks_content_geometry_theme_and_edge(self):
        self.run_helper();self.image.write_bytes(b'new-image-content');self.run_helper()
        self.assertEqual(self.count(),2)
        self.monitor.update(scale=1.6,transform=1,x=-900)
        self.monitors.write_text(json.dumps([self.monitor]));self.run_helper()
        self.assertEqual(self.count(),3)
        self.run_helper(['left','32','#003344','#eeeeee']);self.assertEqual(self.count(),4)
        replacement=self.root/'another.jpg';replacement.write_bytes(b'image-v1')
        link=self.root/'.local/state/strata/current/background';link.unlink();link.symlink_to(replacement)
        self.run_helper();self.assertEqual(self.count(),5)
    def test_concurrent_cold_requests_share_one_job(self):
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
            results=list(pool.map(lambda _:self.run_helper(extra={'TEST_DELAY':'.15'}),range(6)))
        self.assertTrue(all(x==results[0] for x in results));self.assertEqual(self.count(),1)
    def test_disabled_outputs_and_new_monitors(self):
        self.monitors.write_text(json.dumps([self.monitor,dict(self.monitor,name='eDP-1',disabled=True)]))
        self.run_helper();self.assertEqual(self.count(),1)
        self.monitors.write_text(json.dumps([self.monitor,dict(self.monitor,name='eDP-1',width=1920)]))
        self.assertEqual(len(self.run_helper()['samples']),2);self.assertEqual(self.count(),2)
    def test_restart_cannot_overlap_an_orphaned_decoder(self):
        events=self.root/'events.jsonl'
        env={**self.env,'TEST_DELAY':'.5','TEST_EVENTS':str(events)}
        child=subprocess.Popen([sys.executable,str(HELPER),'top','28','#ffffff','#111111'],env=env,
                               stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        try:
            deadline=time.monotonic()+5
            while (not events.exists() or not events.read_text()) and time.monotonic()<deadline: time.sleep(.01)
            self.assertTrue(events.exists(),'first decoder did not start')
            child.terminate();child.wait(timeout=3)
            self.assertTrue(self.run_helper(extra=env)['samples'])
            stages=[json.loads(x)[0] for x in events.read_text().splitlines()]
            self.assertEqual(stages,['start','end','start','end'])
        finally:
            if child.poll() is None: child.kill();child.wait()
            child.stdout.close();child.stderr.close()
    def test_failures_are_throttled_and_changed_images_retry(self):
        self.assertEqual(self.run_helper(extra={'TEST_FAIL':'1'}),{'samples':{}})
        self.assertEqual(self.run_helper(extra={'TEST_FAIL':'1'}),{'samples':{}})
        self.assertEqual(self.count(),1)
        self.image.write_bytes(b'changed');self.assertTrue(self.run_helper()['samples']);self.assertEqual(self.count(),2)
    def test_corrupt_cache_recovers(self):
        self.run_helper();self.cache.write_text('{broken')
        self.assertTrue(self.run_helper()['samples']);self.assertEqual(self.count(),2)
        self.assertTrue(self.run_helper()['samples']);self.assertEqual(self.count(),2)
    def test_history_is_bounded(self):
        for x in range(34):
            self.monitor['x']=x;self.monitors.write_text(json.dumps([self.monitor]));self.run_helper()
        self.assertEqual(len(json.loads(self.cache.read_text())),32)

if __name__ == '__main__': unittest.main()
