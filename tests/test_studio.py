"""Run: python3 -m unittest discover tests   (needs Pillow, numpy and a browser)"""
import json,os,subprocess,sys,tempfile,unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
R=Path(__file__).resolve().parent.parent;S=R/'skills/packaging-studio/scripts'
def run(script,*a,cwd=None,env=None):
    r=subprocess.run([sys.executable,str(S/script),*map(str,a)],capture_output=True,text=True,encoding='utf-8',cwd=cwd,env={**os.environ,**(env or {})});return r.returncode,r.stdout+r.stderr
class Kit(unittest.TestCase):
    def setUp(s): s.t=tempfile.TemporaryDirectory();s.d=Path(s.t.name)/'my label';run('kit.py','init',s.d,'--demo','box');s.p=json.loads((s.d/'products.json').read_text())[0]
    def tearDown(s): s.t.cleanup()
    def product(s,**k): (s.d/'products.json').write_text(json.dumps([{**s.p,**k}]),encoding='utf-8')
    def layout(s,a,b): f=s.d/'label.html';t=f.read_text(encoding='utf-8');s.assertIn(a,t);f.write_text(t.replace(a,b),encoding='utf-8')
    def fails(s,word): c,o=run('kit.py','check',s.d);s.assertEqual(c,1,o);s.assertIn(word,o)
    def test_starter_passes_on_every_pack(s):
        def go(k): d=Path(s.t.name)/k;run('kit.py','init',d,'--demo',k);return k,run('kit.py','build',d)
        with ThreadPoolExecutor(2) as ex:
            for k,(c,o) in ex.map(go,('sachet','pouch','wrap','box','bottle','tube','jar')): s.assertEqual(c,0,f'{k}: {o}')
    def test_low_contrast(s): s.product(brandInk='#0c3f4a');s.fails('brand contrast')
    def test_missing_picture(s): s.product(pic='nothing.png');s.fails('missing file')
    def test_overflow(s): s.layout('brand:[.06,.80,.16]','brand:[.06,1.4,.5]');s.fails('leaves the print area')
    def test_overlap(s): s.layout('NAME_GAP=1.08','NAME_GAP=.3');s.fails('overlaps')
    def test_tight_spacing(s): s.layout('type:[.55,.50,.045],claim:[.64,','type:[.55,.50,.045],claim:[.590,');s.assertIn('almost touch',run('kit.py','check',s.d)[1])
    def test_script_error(s): s.layout("put('brand'","oops();put('brand'");s.fails('script error')
    def test_unusual_text(s):
        s.product(name=["Kid's </script>",'\u201c\u00c9t\u00e9\u201d & Co']);c,o=run('kit.py','check',s.d);s.assertEqual(c,0,o)
    def test_versions(s):
        s.assertEqual(run('kit.py','build',s.d,'--version','v1')[0],0);s.product(brandInk='#0c3f4a')
        c,o=run('kit.py','build',s.d,'--version','v1');s.assertEqual(c,1);s.assertIn('already exists',o)
        s.assertEqual(run('kit.py','check',s.d,'--version','v1')[0],0);s.assertEqual(run('kit.py','build',s.d,'--version','v2')[0],1)
        s.assertEqual(run('kit.py','compare',s.d,'v1','v2')[0],0);s.assertTrue((s.d/'out/v1-vs-v2.png').exists())
    def test_measure(s): c,o=run('kit.py','measure',s.d/'plate.png','--pack','260,150,940,1450','--mm','130','name=300,300,640,430');s.assertEqual(c,0,o);s.assertIn('10.0% high, 50% wide, 13.0 mm',o)
class Skills(unittest.TestCase):
    def setUp(s): s.t=tempfile.TemporaryDirectory();s.d=Path(s.t.name)
    def tearDown(s): s.t.cleanup()
    def test_mould_goes_to_the_project(s):
        c,o=run('mould.py','acme-packs','--brand','Acme "Best": & Co',cwd=s.d);s.assertEqual(c,0,o);s.assertNotIn('NOT ACTIVE',o)
        f=s.d/'.claude/skills/acme-packs';t=(f/'SKILL.md').read_text(encoding='utf-8');s.assertNotIn(str(R),t);s.assertNotIn('{{',(f/'profile.md').read_text(encoding='utf-8'))
        json.loads(t.split('description: ')[1].split('\n')[0]);s.assertEqual(run('mould.py','acme-packs','--brand','X',cwd=s.d)[0],1)
    def test_mould_elsewhere_warns(s): s.assertIn('NOT ACTIVE',run('mould.py','acme-packs','--brand','Acme','--dest',s.d/'x')[1])
    def test_bad_name(s): s.assertEqual(run('mould.py','Bad Name','--brand','X',cwd=s.d)[0],1)
    def test_project(s):
        s.assertEqual(run('new_project.py','lemon-soap','Lemon "Soap"',cwd=s.d)[0],0);p=s.d/'packaging/lemon-soap'
        for f in ('brief.md','profile.md','research/research.md'): s.assertIn('Lemon "Soap"',(p/f).read_text(encoding='utf-8'))
        (p/'brief.md').write_text('mine');run('new_project.py','lemon-soap','Other',cwd=s.d);s.assertEqual((p/'brief.md').read_text(),'mine')
if __name__=='__main__': unittest.main()
