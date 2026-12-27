"""Episode 1, first Persian version: the model for every episode after it."""
EDL={}
v='takes/v2t1.mp4'; an='takes/anime1.mp4'; pp='takes/anime-paper.mp4'
# Persian, Muse Video 2: talk track built by fa_master.py; q = time in the ending clip
from fa_master import at as _at, TOTAL
fa='takes/fa-master.mp4'; X=.15; q=lambda s:_at(1,s)
def _fill(cover):      # condo everywhere, anime on top at (start, file, in, length)
    out=[];t=0
    for st,f,a,d in cover:
        if st-t>.001: out.append((fa,t,st,'condo'))
        out.append((f,a,a+d,'fb')); t=round(st+d,3)
    return out+[(fa,t,TOTAL,'condo')]
FA_COVER=[(7.3,an,.7,3.15),(10.45,an,4.55,2.3),(12.75,an,6.85,1.2),(13.95,an,8.05,1.6),(15.55,an,10.3,.68),(17.85,pp,0,1.9),(q(4.45),an,18.4,1.79),(q(12.2),an,24.1,1.22)]
FA_CAPS=[(.1,2.45,'g','همه می‌پرسن ما چی شد هم‌خونه شدیم،'),(2.5,4.0,'g','خب چون این منو از خونه‌م انداخت بیرون.'),(4.3,5.1,'m','گاراژ بود!'),(5.4,7.05,'g','من تو همون گاراژ زندگی می‌کردم!'),(7.15,8.8,'g','خلاصه، دارم موتور درست می‌کنم،'),(8.85,10.4,'g','یهو چاییم شروع می‌کنه به لرزیدن،'),(10.5,12.4,'s','انگار بیرون دایناسور اومده،'),(12.5,13.95,'g','بعد همه‌جا تاریک می‌شه،'),(14.0,14.75,'g','در می‌ره بالا،'),(14.8,15.35,'g','و کیه؟'),(15.6,15.93,'m','من.'),(16.4-X,18.0-X,'g','این! با کفش پاشنه‌بلند!'),(18.05-X,19.8-X,'g','یه کاغذم دستشه'),(19.95-X,21.35-X,'g','که سی روز وقت داری بری.')]
FA_CAPS+=[(q(a),q(b),k,t) for a,b,k,t in [(.75,2.1,'m','کاغذش خیلی رسمی بود.'),(3.05,4.4,'g','کاغذش خیلی نرم بود،'),(4.5,6.2,'g','منم دستامو باهاش پاک کردم.'),(6.7,8.6,'m','راستش از همون‌جا ازش خوشم اومد.'),(9.0,11.2,'s','واسه همین منو فرستادی باهاش بجنگم.'),(11.45,13.4,'m','واسه همین اینو فرستادم باهاش بجنگه.'),(14.0,15.6,'g','حالا حدس بزنین کی برد.')]]
EDL['ep1-fa']=dict(bed=(fa,0,TOTAL),music='takes/beat-long.mp3',amb=.35,mgain=.7,vo=[],rtl=True,segs=_fill(FA_COVER),caps=FA_CAPS)
