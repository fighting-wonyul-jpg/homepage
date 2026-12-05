# 지역 안내 페이지: 부평·계양에서 오시는 길 (원장님 요청 2026-12-05). 걸리는 시간은 원장님 제공.
import re,json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import COL, BASE
t=open(COL+'doctor.html',encoding='utf-8').read()
URL=BASE+'column/visit-bupyeong-gyeyang.html'
TITLE='부평·계양에서 오시는 길 | 부평구·계양구에서 가까운 한의원, 365스마일한의원'
DESC='부평구청역에서 인천7호선을 타고 석남역에서 인천2호선으로, 계양역에서 공항철도를 타고 검암역에서 인천2호선으로 갈아타 가정중앙시장역에 내리면 365스마일한의원입니다. 길과 주차, 진료시간 안내.'
h=t[:t.index('<script type="application/ld+json">')]
h=re.sub(r'<title>.*?</title>',f'<title>{TITLE}</title>',h)
h=re.sub(r'<meta name="keywords" content="[^"]*">','<meta name="keywords" content="부평 한의원, 계양 한의원, 부평구청역 한의원, 계양역 한의원, 석남역 한의원, 가정중앙시장역 한의원, 365스마일한의원">',h)
for k in ['name="description"','property="og:description"']:
    h=re.sub(r'<meta '+k+' content="[^"]*">',f'<meta {k} content="{DESC}">',h)
h=re.sub(r'<meta property="og:title" content="[^"]*">',f'<meta property="og:title" content="{TITLE}">',h)
h=h.replace(BASE+'column/doctor.html',URL).replace('<meta property="og:type" content="profile">','<meta property="og:type" content="website">')
ld={"@context":"https://schema.org","@type":"WebPage","name":TITLE,"url":URL,"inLanguage":"ko","about":{"@id":BASE+"column/#clinic"}}
rest=t[t.index('</script>',t.index('<script type="application/ld+json">'))+len('</script>'):]
head_rest=rest[:rest.index('<article>')]
tail=rest[rest.index('  <section class="visit">'):]
PICK=[
 ('통증·신경통','cat-pain',['neck-disc','neck-tension','frozen-shoulder','carpal-tunnel','lumbar-disc','acute-back-pain','spinal-stenosis','sciatica','knee-arthritis','plantar-fasciitis','muscle-strain','headache','tmj','traffic-accident']),
 ('마음·수면·심장','cat-mind',['insomnia','burnout','panic-disorder','anxiety-disorder','autonomic-imbalance','hwabyung']),
 ('소화기','cat-digestive',['chronic-dyspepsia','ibs','reflux-esophagitis','damjeok','gastritis']),
 ('눈·코·귀·목','cat-ent',['allergic-rhinitis','dizziness','tinnitus','globus','dry-eye','dry-mouth']),
 ('피부','cat-skin',['acne','atopic-dermatitis','urticaria','seborrheic-dermatitis','hair-loss','eczema']),
 ('여성·임신·남성','cat-women',['menstrual-pain','menopause','irregular-period','preconception','postpartum','prostatitis']),
 ('소아','cat-children',['child-growth','tic-disorder','child-appetite','child-rhinitis','adhd','child-atopic']),
 ('다이어트','cat-diet',['obesity','menopause-diet','postpartum-weight','child-obesity','underweight']),
 ('기력·만성질환','cat-chronic',['chronic-fatigue','tonic-herbs','student-fatigue','cold-hands-feet','hypertension','hypothyroidism']),
]
import json as _j
_L=_j.load(open('tools/site.json'))['labels']
_G={g[0]:g[1] for g in _j.load(open('tools/site.json'))['groups']}
GROUPS=''
for name,_c,sl in PICK:
    GROUPS+=f'  <h3><a href="{_G[name]}.html">{name}</a></h3>\n  <p class="tags">'+' · '.join(f'<a href="{s}.html">{_L[s]}</a>' for s in sl)+'</p>\n'
def card(slug,label): return f'<li><a href="{slug}.html">{label}</a></li>'
body=f'''<article>
  <p class="crumb"><a href="./">건강 칼럼</a> · 부평·계양에서 오시는 길</p>
  <h1>부평·계양에서 오시는 길</h1>
  <p class="meta">365스마일한의원 · 인천 서해구(구 서구) 가정동</p>

  <p>365스마일한의원은 부평구·계양구와 맞닿은 서해구 가정동에 있습니다. 지하철은 한 번 갈아타면 되고, 차로 오셔도 건물 바로 앞에 주차장이 있습니다.</p>

  <h2>부평에서 지하철로 오실 때</h2>
  <ul>
    <li><b>부평구청역</b>에서 서울7호선 <b>석남 방면</b> 열차를 타세요. 산곡역 다음이 석남역입니다.</li>
    <li><b>석남역</b>에서 인천2호선 <b>검단오류 방면</b>으로 갈아타고, 바로 다음 역인 <b>가정중앙시장역</b>에서 내리세요.</li>
    <li>부평구청역에서 가정중앙시장역까지 약 20분 걸립니다.</li>
    <li>부평역 근처라면 인천1호선으로 부평구청역까지 간 뒤 같은 길로 오시면 됩니다.</li>
  </ul>

  <h2>계양에서 지하철로 오실 때</h2>
  <ul>
    <li><b>계양역</b>에서 공항철도 <b>서울역 반대 방향(인천공항 방면)</b> 열차를 타고 바로 다음 역인 <b>검암역</b>에서 내리세요.</li>
    <li><b>검암역</b>에서 인천2호선 <b>운연 방면</b>으로 갈아타 <b>가정중앙시장역</b>에서 내리세요.</li>
    <li>계양역에서 가정중앙시장역까지 약 30분 걸립니다.</li>
  </ul>
  <p>가정중앙시장역에서 한의원까지는 걸어서 5분 정도입니다. 한의원은 가경주로 46, 2층입니다.</p>

  <h2>자동차로 오실 때</h2>
  <ul>
    <li>부평역·부평구청 근처에서 차로 약 25분, 계양구청·작전동 근처에서도 차로 약 25분 걸립니다. 출퇴근 시간에는 조금 더 걸릴 수 있습니다.</li>
    <li>내비게이션에는 <b>"365스마일한의원"</b> 또는 <b>"가경주로 46"</b>을 입력하세요.</li>
    <li>주차: 한의원 건물 바로 앞 1층 <b>도원주차장</b>, 또는 걸어서 5분 거리의 <b>가정주차장</b>을 이용하세요.</li>
  </ul>
  <p><a href="https://m.blog.naver.com/PostView.naver?blogId=kimyiho8787&amp;logNo=224389441368" target="_blank" rel="noopener">영상으로 보는 길 안내 (원장님 블로그) →</a></p>

  <h2>진료시간</h2>
  <ul>
    <li>평일 09:00~20:00 (점심 13:00~14:00, 접수 마감 19:30)</li>
    <li>토·일·공휴일 09:00~15:00 (접수 마감 14:30)</li>
  </ul>
  <p>평일 저녁 8시까지 진료해 퇴근길에 들르기 좋고, 토·일·공휴일에도 오후 3시까지 진료합니다.</p>

  <h2>분류별 진료 칼럼</h2>
  <p>오래 앉아 일하는 직장인의 목·허리 통증부터 아이 성장, 갱년기까지 분류별로 모았습니다. 분류 이름을 누르면 칼럼 전체가 나옵니다.</p>
{GROUPS}
'''
page=h+'<script type="application/ld+json">\n'+json.dumps(ld,ensure_ascii=False,indent=2)+'\n</script>'+head_rest+body+tail
open(COL+'visit-bupyeong-gyeyang.html','w',encoding='utf-8').write(page); print('visit-bupyeong-gyeyang.html',len(page))
from _common import touch_sitemap
sm=open('sitemap.xml',encoding='utf-8').read()
if 'column/visit-bupyeong-gyeyang.html' not in sm: touch_sitemap(['visit-bupyeong-gyeyang'])
