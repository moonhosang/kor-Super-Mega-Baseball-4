// Super Mega Baseball 4 한국어 패치 설치기 (.NET Framework 4, 추가 설치 불필요)
using System;using System.Collections.Generic;using System.Drawing;using System.IO;using System.IO.Compression;using System.Linq;using System.Reflection;using System.Security.Cryptography;using System.Text;using System.Text.RegularExpressions;using System.Threading;using System.Threading.Tasks;using System.Windows.Forms;using Microsoft.Win32;
[assembly:AssemblyTitle("Super Mega Baseball 4 Korean Patch")][assembly:AssemblyVersion("1.0.0.0")]
class Patch{
  const string BK="KoreanPatch_Backup"; string game,assets,bak; Action<string,int> log;
  public Patch(string g,Action<string,int> l){game=g;assets=Path.Combine(g,"D3D12","assets");bak=Path.Combine(g,BK);log=l;}
  public static bool Valid(string g){return !string.IsNullOrEmpty(g)&&File.Exists(Path.Combine(g,"D3D12","assets","Root.mt"))&&File.Exists(Path.Combine(g,"D3D12","assets","localization","localization.ja-JP.mt"));}
  public static bool Running(){return System.Diagnostics.Process.GetProcessesByName("supermegabaseball").Length>0;}
  static byte[] Inflate(byte[] b){using(var i=new DeflateStream(new MemoryStream(b),CompressionMode.Decompress))using(var o=new MemoryStream()){i.CopyTo(o,1<<20);return o.ToArray();}}
  static byte[] Deflate(byte[] b,CompressionLevel l){var o=new MemoryStream();using(var d=new DeflateStream(o,l,true))d.Write(b,0,b.Length);return o.ToArray();}
  static string Sha(byte[] b){using(var s=SHA256.Create())return BitConverter.ToString(s.ComputeHash(b)).Replace("-","").ToLower();}
  // 게임의 조각 파일 이름 = 압축을 푼 내용의 MD5 (base32)
  static string Name32(byte[] d){byte[] h;using(var m=MD5.Create())h=m.ComputeHash(d);var s=new StringBuilder();int v=0,n=0;foreach(byte x in h){v=(v<<8|x)&0xffff;n+=8;while(n>=5){n-=5;s.Append("abcdefghijklmnopqrstuvwxyz234567"[v>>n&31]);}}if(n>0)s.Append("abcdefghijklmnopqrstuvwxyz234567"[v<<(5-n)&31]);return s.ToString();}
  // 조각은 이어 붙여 읽히므로 '마지막 블록' 표시가 없어야 한다: 무압축 deflate 블록으로 기록
  static byte[] Stored(byte[] d){var o=new MemoryStream(d.Length+d.Length/65535*5+16);for(int p=0;p<d.Length;){int k=Math.Min(65535,d.Length-p);o.WriteByte(0);o.WriteByte((byte)k);o.WriteByte((byte)(k>>8));o.WriteByte((byte)~k);o.WriteByte((byte)(~k>>8));o.Write(d,p,k);p+=k;}return o.ToArray();}
  static uint U(byte[] b,int o){return BitConverter.ToUInt32(b,o);} static void P(byte[] b,int o,int v){BitConverter.GetBytes(v).CopyTo(b,o);}
  static int VI(byte[] b,ref int p){int v=0,s=0;while(true){int c=b[p++];v|=(c&127)<<s;s+=7;if(c<128)return v;}}
  static void VO(List<byte> o,int v){while(v>127){o.Add((byte)(v&127|128));v>>=7;}o.Add((byte)v);}
  const int ENT=0x9a5;
  class Loc{public int n,osz,asz,afs,tot,fx,pool,tend;public int[] K,V;public byte[] mid;public byte[] d;
    public byte[] Str(int o){int e=pool+o;while(d[e]!=0)e++;var r=new byte[e-pool-o];Buffer.BlockCopy(d,pool+o,r,0,r.Length);return r;}
    public Loc(byte[] x){d=x;n=(int)U(d,0x929);osz=(int)U(d,0x931);asz=(int)U(d,0x935);afs=(int)U(d,0x14);tot=(int)U(d,0x38);fx=ENT+tot;pool=ENT+osz;int p=fx+27;K=new int[n];V=new int[n];for(int i=0;i<n;i++)K[i]=VI(d,ref p);mid=new[]{d[p],d[p+1]};p+=2;for(int i=0;i<n;i++)V[i]=VI(d,ref p);tend=p;}
  }
  class BC:IComparer<byte[]>{public int Compare(byte[] a,byte[] b){int n=Math.Min(a.Length,b.Length);for(int i=0;i<n;i++)if(a[i]!=b[i])return a[i]-b[i];return a.Length-b.Length;}}
  static byte[] Build(Loc r,byte[][] vals){
    var off=new SortedDictionary<byte[],int>(new BC());var keys=r.K.Select(k=>r.Str(k)).ToArray();foreach(var k in keys)off[k]=0;foreach(var v in vals)off[v]=0;
    var P0=new MemoryStream();foreach(var s in off.Keys.ToArray()){off[s]=(int)P0.Length;P0.Write(s,0,s.Length);P0.WriteByte(0);if((P0.Length&1)==1)P0.WriteByte(0);}
    while(((P0.Length-r.asz)%8)!=0)P0.WriteByte(0);
    var t=new List<byte>();foreach(var k in keys)VO(t,off[k]);t.AddRange(r.mid);foreach(var v in vals)VO(t,off[v]);
    int old=r.tend-(r.fx+27),pl=(int)P0.Length;var o=new MemoryStream();o.Write(r.d,0,r.pool);P0.WriteTo(o);o.Write(r.d,r.pool+r.asz,r.fx-r.pool-r.asz+27);o.Write(t.ToArray(),0,t.Count);o.Write(r.d,r.tend,r.d.Length-r.tend);
    var b=o.ToArray();P(b,0x14,r.afs+t.Count-old);P(b,0x38,r.tot+pl-r.asz);P(b,0x92d,r.osz+pl);P(b,0x935,pl);return b;}
  static byte[] RB(BinaryReader r){int n=r.ReadInt32();return r.ReadBytes(n);}
  // 패치는 항상 정해진 자리를 통째로 새로 쓰고, 입력이 아니라 '완성된 결과'의 해시를 검사한다.
  // 그래서 원본 위에든, 다른 버전의 패치 위에든, 백업이 있든 없든 같은 결과가 나온다.
  IEnumerable<byte[]> Bases(string rel){string b=Path.Combine(bak,rel);if(File.Exists(b))yield return File.ReadAllBytes(b);yield return File.ReadAllBytes(Path.Combine(assets,rel));}
  byte[] Make(string rel,string want,Func<byte[],byte[]> f){foreach(var b in Bases(rel)){byte[] o=null;try{o=f(b);}catch(Exception){}if(o!=null&&Sha(o)==want)return o;}throw new NeedVerify(BadVer);}
  byte[] Orig(string rel){return Bases(rel).First();}
  // original: 지금 파일이 게임 원본일 때만 백업한다 (이미 패치된 파일을 원본으로 착각하지 않도록)
  void Put(string rel,byte[] data,bool original){string dst=Path.Combine(assets,rel);if(original)Backup(rel);string t=dst+".kotmp";File.WriteAllBytes(t,data);File.Copy(t,dst,true);File.Delete(t);}
  static List<string> Names(byte[] b){var l=new List<string>();for(int p=0;p<b.Length;p+=1+b[p])l.Add(Encoding.ASCII.GetString(b,p+1,b[p]));return l;}
  static byte[] Index(byte[] b,int pos,string name){var l=Names(b);l[pos]=name;var o=new MemoryStream();foreach(var s in l){o.WriteByte((byte)s.Length);o.Write(Encoding.ASCII.GetBytes(s),0,s.Length);}return o.ToArray();}
  const string Tail="\n\n확인이 끝나면 이 설치기에서 '한국어 패치 설치'를 다시 누르세요. 지금은 아무 파일도 변경하지 않았습니다.";
  const string BadVer="게임 파일이 이 패치가 지원하는 버전과 다릅니다.\n\nSteam에서 '게임 파일 무결성 검사'를 하면 대부분 해결됩니다. 그래도 같은 메시지가 나오면 게임이 업데이트된 것이므로 새 패치가 필요합니다."+Tail;
  // 백업 없이 한글 텍스트가 들어 있으면 이전 패치가 설치된 상태
  bool OldPatch(string ja){try{return !File.Exists(Path.Combine(bak,ja))&&Encoding.UTF8.GetString(Inflate(File.ReadAllBytes(Path.Combine(assets,ja)))).Contains("프랜차이즈");}catch(Exception){return false;}}
  static string RS(BinaryReader r){return Encoding.ASCII.GetString(RB(r));}
  string hr,hj,he,co,cn,hx,ix,pre;int pos; // 원본 해시, 팀 케미 그림이 든 조각의 원래 이름과 새 이름, 조각 목록 파일과 위치
  BinaryReader Open(){byte[] pay;using(var s=Assembly.GetExecutingAssembly().GetManifestResourceStream("payload"))using(var m=new MemoryStream()){s.CopyTo(m);pay=Inflate(m.ToArray());}
    var r=new BinaryReader(new MemoryStream(pay));hr=RS(r);hj=RS(r);he=RS(r);string pk=RS(r);co=RS(r);cn=RS(r);hx=RS(r);pos=r.ReadInt32();ix=pk+".mt.index";pre="assets\\"+pk+".";return r;}
  byte[] OrigIndex(){return Make(ix,hx,b=>Index(b,pos,pre+co+".mt"));} // 바뀌는 칸은 하나뿐이라 원래 이름으로 돌리면 원본 목록이 된다
  void DropChunk(string was){if(was!=pre+co+".mt"&&was.StartsWith(pre)){string f=Path.Combine(assets,Path.GetFileName(was));if(File.Exists(f))File.Delete(f);}} // 패치가 추가한 조각만 지운다
  void Backup(string rel){string b=Path.Combine(bak,rel);if(File.Exists(b))return;Directory.CreateDirectory(Path.GetDirectoryName(b));string bt=b+".tmp";File.Copy(Path.Combine(assets,rel),bt,true);File.Move(bt,b);}
  public void Install(){
    var r=Open();string wr=RS(r),wj=RS(r);
    string L="localization\\localization.";
    log("게임 파일을 확인하는 중...",2);
    // 게임이 업데이트되어 현재 파일이 새 원본이면, 오래된 백업 대신 현재 파일을 사용
    foreach(var x in new[]{new[]{"Root.mt",hr},new[]{L+"ja-JP.mt",hj}}){string b=Path.Combine(bak,x[0]);if(File.Exists(b)&&Sha(File.ReadAllBytes(b))!=x[1]&&Sha(File.ReadAllBytes(Path.Combine(assets,x[0])))==x[1])File.Delete(b);}
    byte[] en=File.ReadAllBytes(Path.Combine(assets,L+"en-US.mt"));if(Sha(en)!=he)throw new NeedVerify(BadVer);
    bool o0=Sha(File.ReadAllBytes(Path.Combine(assets,"Root.mt")))==hr,o1=Sha(File.ReadAllBytes(Path.Combine(assets,L+"ja-JP.mt")))==hj; // 지금 원본 상태인가
    log("한국어 텍스트를 만드는 중...",6);
    var E=new Loc(Inflate(en));int n=r.ReadInt32();if(n!=E.n)throw new NeedVerify(BadVer);
    var vals=new byte[n][];for(int i=0;i<n;i++)vals[i]=r.ReadByte()==1?RB(r):E.Str(E.V[i]);
    byte[] loc=Deflate(Make(L+"ja-JP.mt",wj,b=>{var J=new Loc(Inflate(b));if(J.n!=n)throw new Exception();return Build(J,vals);}),CompressionLevel.Optimal);
    log("한글 폰트를 만드는 중...",10);
    int c=r.ReadInt32();var runs=new List<KeyValuePair<int,byte[]>>();for(int i=0;i<c;i++){int o=r.ReadInt32();runs.Add(new KeyValuePair<int,byte[]>(o,RB(r)));}
    byte[] rootN=Deflate(Make("Root.mt",wr,b=>{var R=Inflate(b);foreach(var x in runs)x.Value.CopyTo(R,x.Key);return R;}),CompressionLevel.Optimal);
    var tiles=new List<KeyValuePair<string,byte[]>>();c=r.ReadInt32();for(int i=0;i<c;i++){string nm=Encoding.UTF8.GetString(RB(r));tiles.Add(new KeyValuePair<string,byte[]>(nm,RB(r)));}
    var over=new Dictionary<string,byte[][]>();c=r.ReadInt32();for(int i=0;i<c;i++){string nm=Encoding.UTF8.GetString(RB(r)).Replace('/','\\');over[nm]=new[]{RB(r),RB(r)};}
    // 팀 케미 도움말 그림
    int ce=r.ReadInt32(),cj=r.ReadInt32(),cl=r.ReadInt32();byte[] ci=RB(r),cd=RB(r);
    string cf=Path.Combine(assets,Path.GetFileName(pre+co+".mt")),ib=Path.Combine(bak,ix);byte[] cur=File.ReadAllBytes(Path.Combine(assets,ix));bool o2=Sha(cur)==hx;
    if(o2&&File.Exists(ib))File.Delete(ib); // 현재 목록이 원본이면 옛 백업을 쓰지 않음
    byte[] list=Index(OrigIndex(),pos,pre+cn+".mt");string was=Names(cur)[pos];
    byte[] chunk=File.Exists(cf)?Inflate(File.ReadAllBytes(cf)):new byte[0];if(Name32(chunk)!=co)throw new NeedVerify(BadVer);
    Buffer.BlockCopy(chunk,ce,chunk,cj,cl);for(int i=0;i<ci.Length/4;i++)Buffer.BlockCopy(cd,i*16,chunk,cj+BitConverter.ToInt32(ci,i*4)*16,16);
    if(Name32(chunk)!=cn)throw new NeedVerify(BadVer);
    // 백업은 게임이 원본 상태일 때 시작하고, 이미 있는 온전한 백업에만 더한다 (불완전한 백업을 만들지 않음)
    string nf=Path.GetFileName(pre+cn+".mt");if(o0)Backup("Root.mt");bool keep=HasBackup;
    if(keep){File.WriteAllText(Path.Combine(bak,Added),nf);File.WriteAllText(Path.Combine(bak,Note),"한국어 패치가 백업한 게임 원본 파일입니다.\r\n'원본으로 복원'할 때 필요하니 지우지 마세요.\r\n지웠더라도 패치는 다시 설치할 수 있고, 원본은 Steam의 '게임 파일 무결성 검사'로 되돌릴 수 있습니다.\r\n",Encoding.UTF8);}
    log("폰트를 설치하는 중...",15);
    int done=0;foreach(var t in tiles){string rel="gui\\baseball\\fonts\\sdf\\"+t.Key;var d=Inflate(Orig(rel));if(d.Length<16384+2000)throw new Exception("폰트 파일 형식이 다릅니다: "+t.Key);Buffer.BlockCopy(t.Value,0,d,d.Length-16384,16384);Put(rel,Deflate(d,CompressionLevel.Optimal),o0);if(++done%50==0)log("폰트를 설치하는 중... "+done+"/"+tiles.Count,15+done*25/tiles.Count);}
    string atl=Path.Combine(assets,"gui\\baseball\\ImageAtlases");var fs=Directory.GetFiles(atl,"*.stream",SearchOption.AllDirectories).Where(f=>f.Substring(atl.Length).Contains("JP")).ToArray();done=0;
    Parallel.ForEach(fs,new ParallelOptions{MaxDegreeOfParallelism=Math.Max(1,Math.Min(4,Environment.ProcessorCount/2))},f=>{
      string sub=f.Substring(atl.Length+1),rel="gui\\baseball\\ImageAtlases\\"+sub,e=Path.Combine(atl,sub.Replace("JP",""));
      if(File.Exists(e)){var d=Inflate(Orig(rel));var x=Inflate(File.ReadAllBytes(e));int a=(int)U(d,80),b=(int)U(x,80);
        if(a==b&&a>0&&a<d.Length&&b<x.Length){Buffer.BlockCopy(x,x.Length-b,d,d.Length-a,a);byte[][] ov;if(over.TryGetValue(sub,out ov)){int st=d.Length-a;for(int i=0;i<ov[0].Length/4;i++)Buffer.BlockCopy(ov[1],i*16,d,st+BitConverter.ToInt32(ov[0],i*4)*16,16);}
          Put(rel,Deflate(d,CompressionLevel.Optimal),o0);}}
      int k=Interlocked.Increment(ref done);log("도움말 이미지를 설치하는 중... "+k+"/"+fs.Length,40+k*52/fs.Length);});
    log("마무리하는 중...",95);File.WriteAllBytes(Path.Combine(assets,nf),Stored(chunk));Put(ix,list,o2&&keep);if(was!=pre+cn+".mt")DropChunk(was);
    Put("Root.mt",rootN,o0);Put(L+"ja-JP.mt",loc,o1&&keep);
    log("설치 완료",100);}
  const string Note="이 폴더를 지우지 마세요.txt";
  const string Added="added.txt"; // 패치가 새로 만든 파일 이름
  public bool HasBackup{get{return File.Exists(Path.Combine(bak,"Root.mt"));}}
  public void Restore(){if(!HasBackup){if(OldPatch("localization\\localization.ja-JP.mt"))throw new NeedVerify("원본 백업 폴더(KoreanPatch_Backup)가 없어 복원할 수 없습니다.\n\nSteam에서 '게임 파일 무결성 검사'를 하면 원본으로 돌아갑니다.");throw new Exception("패치가 설치되지 않은 상태라 복원할 것이 없습니다.");}Open();string was=Names(File.ReadAllBytes(Path.Combine(assets,ix)))[pos];byte[] oi=null;if(!File.Exists(Path.Combine(bak,ix)))oi=OrigIndex();
    var f=Directory.GetFiles(bak,"*",SearchOption.AllDirectories).Where(x=>!x.EndsWith(".tmp")&&Path.GetFileName(x)!=Added&&Path.GetFileName(x)!=Note).OrderBy(x=>x.EndsWith("Root.mt")||x.EndsWith("ja-JP.mt")).ToArray();int i=0;foreach(var x in f){File.Copy(x,Path.Combine(assets,x.Substring(bak.Length+1)),true);i++;if(i%40==0)log("원본을 복원하는 중... "+i+"/"+f.Length,i*100/f.Length);}if(oi!=null)File.WriteAllBytes(Path.Combine(assets,ix),oi);DropChunk(was);Directory.Delete(bak,true);log("원본 복원 완료",100);}
}
class NeedVerify:Exception{public NeedVerify(string m):base(m){}}
class Win:Form{
  TextBox path=new TextBox();Label st=new Label();ProgressBar bar=new ProgressBar();Button ins=new Button(),res=new Button(),br=new Button();
  static string Near(){try{var d=new FileInfo(System.Reflection.Assembly.GetExecutingAssembly().Location).Directory;for(;d!=null;d=d.Parent)if(Patch.Valid(d.FullName))return d.FullName;}catch(Exception){}return "";} // 게임 폴더(또는 그 하위 폴더)에 압축을 푼 경우
  static string Find(){string near=Near();if(near!="")return near;var l=new List<string>();foreach(var k in new[]{@"HKEY_CURRENT_USER\Software\Valve\Steam|SteamPath",@"HKEY_LOCAL_MACHINE\SOFTWARE\WOW6432Node\Valve\Steam|InstallPath"}){var s=k.Split('|');var v=Registry.GetValue(s[0],s[1],null) as string;if(v!=null)l.Add(v.Replace('/','\\'));}
    foreach(var s in l.ToArray()){string f=Path.Combine(s,"steamapps","libraryfolders.vdf");if(File.Exists(f))foreach(Match m in Regex.Matches(File.ReadAllText(f),"\"path\"\\s+\"([^\"]+)\""))l.Add(m.Groups[1].Value.Replace("\\\\","\\"));}
    l.Insert(0,"");foreach(var s in l){string g=s==""?AppDomain.CurrentDomain.BaseDirectory.TrimEnd('\\'):Path.Combine(s,"steamapps","common","Super Mega Baseball 4");if(Patch.Valid(g))return g;}return "";}
  void Check(){bool ok=Patch.Valid(path.Text.Trim());st.ForeColor=ok?Color.FromArgb(20,110,60):Color.FromArgb(180,50,20);st.Text=ok?"✔ 게임을 찾았습니다. '한국어 패치 설치'를 누르세요.":"✖ 게임을 찾지 못했습니다. '찾기...'로 Super Mega Baseball 4 폴더를 지정하세요.";}
  protected override void OnShown(EventArgs e){base.OnShown(e);path.Select(0,0);ins.Select();}
  Win(){Text="Super Mega Baseball 4 한국어 패치 1.0";Font=new Font("맑은 고딕",9.5f);AutoScaleMode=AutoScaleMode.None;Font=new Font("맑은 고딕",15f,FontStyle.Regular,GraphicsUnit.Pixel);ClientSize=new Size(660,250);FormBorderStyle=FormBorderStyle.FixedDialog;MaximizeBox=false;StartPosition=FormStartPosition.CenterScreen;
    var a=new Label{Text="게임 설치 폴더",Location=new Point(16,16),AutoSize=true};path.SetBounds(16,40,540,26);path.Text=Find();br.Text="찾기...";br.SetBounds(564,39,80,27);
    var b=new Label{Text="설치 후 Steam에서 게임 우클릭 > 속성 > 일반 > 언어를\n'일본어(日本語)'로 바꾸면 한국어로 나옵니다.",Location=new Point(16,76),Size=new Size(628,48)};
    st.SetBounds(16,130,628,22);path.TextChanged+=(s,e)=>Check();Check();bar.SetBounds(16,154,628,20);ins.Text="한국어 패치 설치";ins.SetBounds(16,192,310,40);res.Text="원본으로 복원";res.SetBounds(334,192,310,40);
    Controls.AddRange(new Control[]{a,path,br,b,st,bar,ins,res});
    br.Click+=(s,e)=>{using(var d=new FolderBrowserDialog{Description="Super Mega Baseball 4 폴더를 선택하세요"})if(d.ShowDialog()==DialogResult.OK)path.Text=d.SelectedPath;};
    ins.Click+=(s,e)=>Go(p=>p.Install(),"설치가 끝났습니다.\n\nSteam 라이브러리에서 게임을 우클릭 > 속성 > 일반 > 언어를 '일본어(日本語)'로 바꾼 뒤 실행하세요.");res.Click+=(s,e)=>Go(p=>p.Restore(),"원본으로 복원했습니다. Steam 언어 설정도 되돌리세요.");}
  void Go(Action<Patch> f,string ok){string g=path.Text.Trim();if(!Patch.Valid(g)){MessageBox.Show(this,"Super Mega Baseball 4 폴더가 아닙니다.",Text);return;}if(Patch.Running()){MessageBox.Show(this,"게임을 종료한 뒤 다시 시도하세요.",Text);return;}
    ins.Enabled=res.Enabled=br.Enabled=false;st.ForeColor=SystemColors.ControlText;Task.Run(()=>{string er=null;bool ver=false;try{f(new Patch(g,(m,v)=>BeginInvoke((Action)(()=>{st.Text=m;bar.Value=Math.Min(100,v);}))));}catch(UnauthorizedAccessException){er="파일에 쓸 권한이 없습니다. 이 프로그램을 우클릭 > '관리자 권한으로 실행'하세요.";}catch(NeedVerify x){er=x.Message;ver=true;}catch(Exception x){er=x is AggregateException?x.InnerException.Message:x.Message;}
      BeginInvoke((Action)(()=>{ins.Enabled=res.Enabled=br.Enabled=true;if(er!=null)st.Text="완료하지 못했습니다.";if(ver){if(MessageBox.Show(this,er+"\n\n지금 Steam 무결성 검사를 시작할까요?",Text,MessageBoxButtons.YesNo,MessageBoxIcon.Warning)==DialogResult.Yes)try{System.Diagnostics.Process.Start("steam://validate/1487210");}catch(Exception){MessageBox.Show(this,"Steam을 열지 못했습니다. Steam에서 게임 우클릭 > 속성 > 설치된 파일 > '게임 파일 무결성 검사'를 누르세요.",Text);}}else MessageBox.Show(this,er??ok,Text,MessageBoxButtons.OK,er==null?MessageBoxIcon.Information:MessageBoxIcon.Error);}));});}
  [STAThread]static int Main(string[] v){if(v.Length==2&&(v[0]=="/install"||v[0]=="/restore")){try{if(!Patch.Valid(v[1]))return 2;var p=new Patch(v[1],(m,x)=>{});if(v[0]=="/install")p.Install();else p.Restore();return 0;}catch(Exception x){File.WriteAllText(Path.Combine(Path.GetTempPath(),"smb4ko_error.txt"),x.ToString());return 1;}}
    Application.EnableVisualStyles();Application.Run(new Win());return 0;}
}
