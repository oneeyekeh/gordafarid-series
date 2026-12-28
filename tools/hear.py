"""hear.py : shared listening helpers. hear(wav, language) = what Whisper writes; tg() turns Tajik letters into sounds; norm() forgives harmless spelling differences.
Never add a spelling to norm() that hides a wrong vowel (قول for غول once did)."""
import os,re,subprocess
M=os.environ.get('WHISPER_MODEL') or os.path.expanduser('~/.cache/hyperframes/whisper/models/ggml-large-v3.bin')
TG={'а':'a','о':'A','о̄':'A','э':'e','е':'e','и':'i','ӣ':'i','у':'u','ӯ':'o','б':'b','п':'p','т':'t','с':'s','ҷ':'j','ж':'j','ч':'C','х':'x','ҳ':'h','қ':'q','ғ':'q','г':'g','к':'k','д':'d','з':'z','р':'r','ш':'S','ф':'f','л':'l','м':'m','н':'n','в':'v','й':'y','я':'ya','ю':'yu','ё':'yo','ы':'i','і':'i','ӯ':'o','є':'ye','ї':'yi','ґ':'g','щ':'S','ц':'s','ъ':'','ь':'','ә':'a'}
def tg(t): return re.sub(r'\s+',' ',''.join(TG.get(c,' ' if not c.isalpha() else c) for c in t.lower().replace('10','дах ').replace('20','бист '))).strip()
SOFT={('A','o'):.35,('o','u'):.45,('A','a'):.45,('e','i'):.4,('q','x'):.4,('h','x'):.4,('q','g'):.4,('q','k'):.4,('k','g'):.4,('e','a'):.5,('d','t'):.35,('s','z'):.35,('f','v'):.4,('b','p'):.4,('C','j'):.4,('S','C'):.5,('s','S'):.5}
def sub(a,b): return 0 if a==b else SOFT.get((a,b),SOFT.get((b,a),1))
def norm(t):
    t=re.sub('[\u064b-\u0652\u200c\u200f\u200e]','',t); t=t.replace('ي','ی').replace('ك','ک').replace('آ','ا').replace('ئ','ی')
    t=re.sub(r'[^\u0600-\u06ff ]','',re.sub(r'[،؟!…«».,?\-:؛]',' ',t))
    for a,b in (('خاب','خواب'),('مزاهم','مزاحم'),('خوروپوف','خروپف'),('خورپوف','خروپف'),('خورپف','خروپف'),('خرپف','خروپف'),('خوروپف','خروپف'),('دوزدی','دزدی'),('مامانم رو','مامانمو'),('کلاهم رو','کلاهمو'),('قابلمم رو','قابلممو'),('قابلمه رو','قابلممو'),('قابلمه مو','قابلممو'),('هدیه است','هدیست'),('هدیهست','هدیست'),('هدیه ست','هدیست'),('هیچ چی','هیچی'),('نصف شب','نصفهشب'),('دوستا من','دوستامن'),('دوستای من','دوستامن'),('همه شون','همشون'),('همهشون','همشون'),('پا شد','پاشد'),('ده تا','دهتا'),('10 تا','دهتا'),('اکس','عکس'),('بیس سال','بیست سال'),('هفته گربه','هفتتاگربه'),('هفت تا','هفتتا'),('پاکت و این','پاکتواین'),('به هم داد','بهمداد'),('بهم داد','بهمداد'),('می ','می'),('نمی ','نمی')): t=t.replace(a,b)
    return t.replace(' ','')
def lev(a,b):
    D=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,D[0]=D[0],i
        for j,y in enumerate(b,1): p,D[j]=D[j],min(D[j]+1,D[j-1]+1,p+(x!=y))
    return D[-1]
def once(t):
    """Whisper sometimes writes a phrase twice; keep it once"""
    o=[]
    for p in re.split(r'(?:^|\s)[-–]\s*|(?<=[.?!])\s+',t):
        p=p.strip()
        if p and p not in o: o.append(p)
    return ' '.join(o)
JUNK=re.compile(r'(?:Субтитры|Продолжение|Редактор|Музыка)[^.!?]*[.!?]?|\[?موسیقی\]?')   # what Whisper writes for silence
def hear(w,l): return JUNK.sub('',once(' '.join(subprocess.run(['whisper-cli','-t','4','-l',l,'-m',M,'-f',w,'-nt','-np'],capture_output=True).stdout.decode('utf-8','replace').split())))
