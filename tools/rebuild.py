"""처음부터 끝까지 다시 만든다. 사용: python -X utf8 tools/rebuild.py "<원본 상태의 게임 폴더>" """
import sys,os,subprocess
T=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(T); game=sys.argv[1].rstrip('/\\').replace('\\','/'); os.makedirs(R+'/build',exist_ok=True); env=dict(os.environ,SMB4_DIR=game)
def run(*a): print('>',*a,flush=True); subprocess.run([sys.executable,'-X','utf8',f'{T}/{a[0]}',*a[1:]],cwd=R,env=env,check=True)
run('extract.py',game); run('split.py'); run('qa.py')
ps=[subprocess.Popen([sys.executable,'-X','utf8',f'{T}/mkimg.py',n,R+'/build'],cwd=R,env=env) for n in('nw','kbm','xb')]
if any([p.wait() for p in ps]): raise SystemExit('mkimg 실패')
run('mkchem.py',R+'/build'); run('build.py')
