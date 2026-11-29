#!/usr/bin/env python3
"""Run the real launcher with mock greeter programs; never touches greetd/PAM."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest

SOURCE = Path(__file__).resolve().parents[2] / 'bin/strata-greeter-session'
LIMIT = 1048576

class Logging(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='strata-greeter-logging-')
        self.root = Path(self.temp.name)
        self.home = self.root/'home'; self.home.mkdir()
        tools = self.root/'strata/bin';tools.mkdir(parents=True)
        (self.root/'runtime').mkdir()
        self.log = self.home/'strata-greeter.log'
        self.trace = self.root/'trace'
        self.env = dict(os.environ,HOME=str(self.home),TEST_TRACE=str(self.trace),AQ_DRM_DEVICES='fixture')
        stub = f'#!{sys.executable}\n'+r'''
import os,sys
from pathlib import Path
with open(os.environ['TEST_TRACE'],'a') as f:f.write(Path(sys.argv[0]).name+'\n')
if Path(sys.argv[0]).name=='Hyprland':
 remaining=int(os.environ.get('TEST_LOG_SIZE','4096'))
 while remaining:
  block=b'x'*min(65536,remaining);os.write(1,block);remaining-=len(block)
 if os.environ.get('TEST_CRASH')=='1':sys.exit(1)
 Path(os.environ['STRATA_GREETER_STARTED_FILE']).write_text('started\n')
else:print('TEXT_LOGIN')
'''
        for name in ['Hyprland','agreety']:
            file=tools/name;file.write_text(stub);file.chmod(0o755)
        (tools/'mktemp').write_text('''#!/usr/bin/env bash
if [[ ${TEST_MKTEMP_FAIL:-0} == 1 ]]; then echo 'No space left on device' >&2; exit 1; fi
exec /usr/bin/mktemp "$@"
''');(tools/'mktemp').chmod(0o755)
        text=SOURCE.read_text().replace('/usr/share/strata',str(self.root/'strata'))
        text=text.replace('/usr/bin/Hyprland',str(tools/'Hyprland')).replace('/usr/bin/agreety',str(tools/'agreety'))
        text=text.replace('/etc/strata',str(self.root/'etc')).replace('/var/lib/greetd',str(self.root/'greetd'))
        text=text.replace('/tmp/strata-greeter-started.XXXXXX',str(self.root/'runtime/started.XXXXXX'))
        self.script=self.root/'launcher';self.script.write_text(text)
    def tearDown(self):self.temp.cleanup()
    def run_launcher(self,**env):
        r=subprocess.run(['bash',str(self.script)],env={**self.env,**env},capture_output=True,timeout=8)
        self.assertEqual(r.returncode,0,r.stderr.decode(errors='replace'))
        return r
    def calls(self):return self.trace.read_text().splitlines()
    def wait_size(self,size):
        deadline=time.monotonic()+2
        while self.log.stat().st_size!=size and time.monotonic()<deadline:time.sleep(.01)
        self.assertEqual(self.log.stat().st_size,size)
    def test_normal_session_has_private_log(self):
        self.run_launcher();self.assertEqual(self.calls(),['Hyprland']);self.wait_size(4096)
        self.assertEqual(self.log.stat().st_mode&0o777,0o600)
    def test_log_open_failure_does_not_block_graphical_login(self):
        self.log.mkdir();self.run_launcher();self.assertEqual(self.calls(),['Hyprland'])
    def test_log_open_failure_preserves_text_fallback(self):
        self.log.mkdir();r=self.run_launcher(TEST_CRASH='1')
        self.assertEqual(self.calls(),['Hyprland','agreety']);self.assertIn(b'TEXT_LOGIN',r.stdout)
    def test_enospc_after_open_does_not_break_graphical_login(self):
        self.log.symlink_to('/dev/full');self.run_launcher(TEST_LOG_SIZE=str(3*LIMIT))
        self.assertEqual(self.calls(),['Hyprland'])
    def test_enospc_after_open_preserves_text_fallback(self):
        self.log.symlink_to('/dev/full');r=self.run_launcher(TEST_LOG_SIZE=str(3*LIMIT),TEST_CRASH='1')
        self.assertEqual(self.calls(),['Hyprland','agreety']);self.assertIn(b'TEXT_LOGIN',r.stdout)
    def test_missing_temporary_space_still_starts_text_login(self):
        r=self.run_launcher(TEST_MKTEMP_FAIL='1')
        self.assertEqual(self.calls(),['agreety']);self.assertIn(b'TEXT_LOGIN',r.stdout)
    def test_log_flood_is_capped_without_sigpipe_or_terminal_spam(self):
        r=self.run_launcher(TEST_LOG_SIZE=str(3*LIMIT))
        self.assertEqual(self.calls(),['Hyprland']);self.wait_size(LIMIT)
        self.assertLess(len(r.stdout)+len(r.stderr),512)
    def test_new_session_replaces_previous_log(self):
        self.run_launcher(TEST_LOG_SIZE=str(2*LIMIT));self.wait_size(LIMIT)
        self.run_launcher();self.wait_size(4096)

if __name__=='__main__':unittest.main()
