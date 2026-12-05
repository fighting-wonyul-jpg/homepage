# 지역 안내 페이지: 검단에서 오시는 길 (원장님 요청 2026-12-05, 시간은 원장님 제공)
import re,json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import COL, BASE
t=open(COL+'doctor.html',encoding='utf-8').read()
URL=BASE+'column/visit-geomdan.html'
TITLE='검단에서 오시는 길 | 인천 검단 가까운 한의원, 365스마일한의원'
DESC='검단(검단사거리·마전·완정·독정)에서 인천2호선을 타면 환승 없이 가정중앙시장역에 내려 365스마일한의원에 오실 수 있습니다. 지하철·자동차 길, 주차, 진료시간 안내.'
h=t[:t.index('<script type="application/ld+json">')]
h=re.sub(r'<title>.*?</title>',f'<title>{TITLE}</title>',h)
h=re.sub(r'<meta name="keywords" content="[^"]*">','<meta name="keywords" content="검단 한의원, 검단에서 가까운 한의원, 인천 검단구 한의원, 검단사거리역 한의원, 가정중앙시장역 한의원, 365스마일한의원">',h)
for k in ['name="description"','property="og:description"']:
    h=re.sub(r'<meta '+k+' content="[^"]*">',f'<meta {k} content="{DESC}">',h)
h=re.sub(r'<meta property="og:title" content="[^"]*">',f'<meta property="og:title" content="{TITLE}">',h)
h=h.replace(BASE+'column/doctor.html',URL).replace('<meta property="og:type" content="profile">','<meta property="og:type" content="website">')
ld={"@context":"https://schema.org","@type":"WebPage","name":TITLE,"url":URL,"inLanguage":"ko","about":{"@id":BASE+"column/#clinic"}}
rest=t[t.index('</script>',t.index('<script type="application/ld+json">'))+len('</script>'):]
head_rest=rest[:rest.index('<article>')]
tail=rest[rest.index('  <section class="visit">'):]
PICK=[
 ('통증·신경통','cat-pain',['lumbar-disc','spinal-stenosis','sciatica','acute-back-pain','neck-disc','frozen-shoulder','carpal-tunnel','knee-arthritis','plantar-fasciitis','ankle-sprain','headache','tmj','facial-palsy','traffic-accident']),
 ('마음·수면·심장','cat-mind',['insomnia','panic-disorder','autonomic-imbalance','hwabyung','depression','arrhythmia']),
 ('소화기','cat-digestive',['damjeok','reflux-esophagitis','chronic-dyspepsia','ibs','constipation']),
 ('눈·코·귀·목','cat-ent',['dizziness','tinnitus','allergic-rhinitis','sinusitis','dry-mouth','taste-disorder']),
 ('피부','cat-skin',['atopic-dermatitis','urticaria','acne','eczema','psoriasis','hair-loss']),
 ('여성·임신·남성','cat-women',['menopause','menstrual-pain','pms','pcos','infertility','postpartum','male-menopause']),
 ('소아','cat-children',['child-growth','tic-disorder','child-rhinitis','child-immunity','child-appetite','enuresis']),
 ('다이어트','cat-diet',['obesity','menopause-diet','postpartum-weight','child-obesity','underweight']),
 ('기력·만성질환','cat-fatigue',['tonic-herbs','chronic-fatigue','cold-hands-feet','edema','low-immunity','hypothyroidism']),
]
import json as _j
_L=_j.load(open('tools/site.json'))['labels']
_G={g[0]:g[1] for g in _j.load(open('tools/site.json'))['groups']}
GROUPS=''
for name,_c,sl in PICK:
    GROUPS+=f'  <h3><a href="{_G[name]}.html">{name}</a></h3>\n  <p class="tags">'+' · '.join(f'<a href="{s}.html">{_L[s]}</a>' for s in sl)+'</p>\n'
def card(slug,label): return f'<li><a href="{slug}.html">{label}</a></li>'
body=f'''<article>
  <p class="crumb"><a href="./">건강 칼럼</a> · 검단에서 오시는 길</p>
  <h1>검단에서 오시는 길</h1>
  <p class="meta">365스마일한의원 · 인천 서해구(구 서구) 가정동</p>

  <p>검단에 사시는 분들도 365스마일한의원에 많이 오십니다. 인천2호선 한 노선으로 이어져 있어 <b>갈아타지 않고</b> 오실 수 있고, 차로 오셔도 건물 바로 앞에 주차장이 있습니다.</p>

  <h2>지하철로 오실 때 (인천2호선)</h2>
  <ul>
    <li>검단오류·왕길·검단사거리·마전·완정·독정역에서 <b>운연 방면</b> 열차를 타세요.</li>
    <li><b>가정중앙시장역</b>에서 내리면 됩니다. 갈아탈 필요가 없습니다.</li>
    <li>검단사거리역에서 가정중앙시장역까지 약 25분 걸립니다.</li>
    <li>가정중앙시장역에서 한의원까지는 걸어서 5분 정도입니다. 한의원은 가경주로 46, 2층입니다.</li>
  </ul>

  <h2>자동차로 오실 때</h2>
  <ul>
    <li>검단 신도시에서 차로 약 30분 걸립니다. 출퇴근 시간에는 조금 더 걸릴 수 있습니다.</li>
    <li>내비게이션에는 <b>"365스마일한의원"</b> 또는 <b>"가경주로 46"</b>을 입력하세요.</li>
    <li>주차: 한의원 건물 바로 앞 1층 <b>도원주차장</b>, 또는 걸어서 5분 거리의 <b>가정주차장</b>을 이용하세요.</li>
  </ul>
  <p><a href="https://m.blog.naver.com/PostView.naver?blogId=kimyiho8787&amp;logNo=224389441368" target="_blank" rel="noopener">영상으로 보는 길 안내 (원장님 블로그) →</a></p>

  <h2>진료시간</h2>
  <ul>
    <li>평일 09:00~20:00 (점심 13:00~14:00, 접수 마감 19:30)</li>
    <li>토·일·공휴일 09:00~15:00 (접수 마감 14:30)</li>
  </ul>
  <p>퇴근 뒤 저녁 시간과 주말에도 진료하므로, 평일에 시간 내기 어려운 분도 오시기 편합니다.</p>

  <h2>분류별 진료 칼럼</h2>
  <p>증상에 맞는 칼럼을 읽어 보시고, 궁금한 점은 진료 때 편하게 물어보세요. 분류 이름을 누르면 그 분류의 칼럼 전체를 볼 수 있습니다.</p>
{GROUPS}
'''
page=h+'<script type="application/ld+json">\n'+json.dumps(ld,ensure_ascii=False,indent=2)+'\n</script>'+head_rest+body+tail
open(COL+'visit-geomdan.html','w',encoding='utf-8').write(page); print('visit-geomdan.html',len(page))
from _common import touch_sitemap
sm=open('sitemap.xml',encoding='utf-8').read()
if 'column/visit-geomdan.html' not in sm: touch_sitemap(['visit-geomdan'])
