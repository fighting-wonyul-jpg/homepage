# 2026-12-16 원장님 요청: 연구 규모·근거 부족 문장 마지막 4편 순화 (+고혈압 추나 문구 규칙대로)
import sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import read, write, touch, touch_sitemap
R={
'adhd':[(' 침이나 한약이 ADHD의 핵심 증상을 개선한다는 연구는 아직 규모가 작고 질이 충분하지 않습니다.','')],
'hypertension':[('침이 혈압을 낮춘다는 연구가 있지만 규모가 작고 결과가 엇갈려, 혈압약을 대신할 근거로 볼 수는 없습니다.','침은 혈압약을 드시면서 함께 받으며, 뒷목 뻣뻣함과 두통, 몸의 긴장을 덜어 주는 데 씁니다.'),
                ('진찰 후 추나 요법을 상담할 수 있으며','진찰 후 추나 요법을 시행하며')],
'postpartum-depression':[('산후 우울에 대한 침 연구는 규모가 작고 결과가 일정하지 않아, 침은 수면과 긴장을 돕는 보조 치료로 활용합니다.','침은 산후의 얕은 잠과 긴장을 풀어 마음이 쉴 틈을 만드는 데 씁니다.')],
'vitiligo':[('침·약침·한약을 보조로 병행하며, 한방 치료 연구는 아직 규모가 작습니다.','침·약침·한약을 함께 병행합니다.')],
}
for slug,pairs in R.items():
    s=read(slug)
    for o,n in pairs:
        assert s.count(o)>=1,(slug,o[:20]); s=s.replace(o,n)
    write(slug,touch(s))
touch_sitemap(list(R))
