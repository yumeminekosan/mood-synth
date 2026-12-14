from pathlib import Path
p=Path
s=p('mood-synth-v0.28.html').read_text()
def swap(a,b):
 global s
 assert s.count(a)==1,(a[:90],s.count(a))
 s=s.replace(a,b,1)
swap('0.28 · 一鍵呼叫 sitter','0.29 · 稀有度與特殊閃卡')
swap('01 / 感受</div><div class="deck-stars"','01 / 玩家主題卡</div><div class="deck-stars"')
swap('02 / 藥卡</div><div class="deck-stars"','02 / 怪物卡</div><div class="deck-stars"')
swap('03 / 融合</div><div class="deck-stars"','03 / 玩家融合卡</div><div class="deck-stars"')

swap('卡面造型星：感受 2 星、藥卡 3 星、完成融合 4 星。不代表藥效或風險；研究頻率五星只在特殊卡顯示。','情緒星按圖鑑模板；融合星按自評的強度與情緒張力。怪物卡的收藏星只看本目錄的商品名數量，不代表臨床少見、藥效或安全。六星危險 Boss 是原始標籤警示，不是收藏等級。研究頻率另列。')
swap('<div class="deck-stars" aria-label="造型兩星">★★</div>','<div class="deck-stars" id="deckMoodStars"></div><small class="deck-tier" id="deckMoodTier"></small>')
swap('<div class="deck-stars" id="deckDrugStars" aria-label="造型三星" hidden>★★★</div>','<div class="deck-stars" id="deckDrugStars" hidden></div><small class="deck-tier" id="deckDrugTier" hidden></small>')
swap('<div class="deck-stars" id="deckFusionStars" aria-label="造型四星" hidden>★★★★</div>','<span id="deckFoilName" class="foil-badge" hidden></span><div class="deck-stars" id="deckFusionStars" hidden></div><small class="deck-tier" id="deckFusionTier" hidden></small>')
swap('<h4 id="mixInkName">尚未選擇藥物卡</h4></article>','<h4 id="mixInkName">尚未選擇藥物卡</h4><p class="deck-warning" id="deckDrugWarning" hidden></p></article>')
swap('<div class="deck-eyebrow">02 / 怪物卡</div>','<div class="deck-eyebrow">02 / 怪物卡</div><div id="deckBoss" class="deck-boss" hidden><strong>⚠ 六星危險 Boss</strong><small id="deckBossText"></small><a id="deckBossSource" target="_blank" rel="noopener noreferrer">原始警示</a></div>')

swap('.deck-drug{background:#292035;border-color:#927ab2}', '''.deck-drug{background:#292035;border-color:#927ab2}
.deck-card[data-tier="1"] .deck-stars{color:#cbd3e2}
.deck-card[data-tier="3"] .deck-stars{color:#c6b3ff}
.deck-card[data-tier="4"] .deck-stars,.deck-card[data-tier="5"] .deck-stars{color:#ffd88b}
.deck-card.foil{background:linear-gradient(137deg,#25324a,#38264e 48%,#153d41);border-color:#e4b9f2}
.deck-card.foil .swatch{border:2px solid #e4b9f2}
.foil-badge{display:block;color:#f9d7ff;font-size:.73rem;line-height:1.3}
.foil-badge[hidden],.deck-tier[hidden]{display:none}
.deck-tier{display:block;color:#ded9ea;margin-bottom:.22rem!important}
.deck-card.has-boss{border-color:#d78a82}.deck-boss{margin-top:.45rem;padding:4px;border:1px solid #d78a82;border-radius:5px;background:#3c2527;color:#ffe4e1;font-size:.75rem;overflow-wrap:anywhere}.deck-boss small{display:block}.deck-boss a{color:#ffdbd3}.deck-boss[hidden]{display:none}
.deck-warning{color:#ffe1c9;border-left:2px solid #e3a783;margin:.45rem 0 0;padding-left:4px;font-size:.72rem;line-height:1.3}
''')
swap('aliases:[...new Set([key,...brands,','brandCount:new Set(brands.map(normalizeName).filter(b=>b&&b!==key)).size,\n   aliases:[...new Set([key,...brands,')
swap('<p id="match" aria-live="polite"></p>','<p id="match" aria-live="polite"></p><p id="spectrumRarity" class="deck-stars"></p>')
swap('function renderRealVisual(){','''const deckRarityNames=['','普通','少見','稀有','超稀有','特殊閃卡'];
function emotionRarity(v,template,chosen){
 const [a,r,c]=v;
 const contrast=(a>=75&&r<=30)||(a>=65&&r>=75&&c>=70)||(c<=25&&r>=75);
 const ordinary=/^(沉靜|安定|平穩)/.test(template)&&c>=35&&c<=68;
 let stars=ordinary?1:2;
 if(chosen==='矛盾'||contrast)stars=3;
 if((a>=85&&r<=22)||(a>=80&&r>=80&&c<=20))stars=4;
 return {stars,contrast};
}
function fusionRarity(v,baseTier,chosen,bodySelected){
 const [a,r,c]=v;
 // Visual deck rules use self-report only; no dose, adverse effect, or pharmacology is scored.
 const intense=Number(a>=78)+Number(r>=78)+Number(c<=22);
 const foil=(a>=80&&r<=25)?'安靜的警報':(a>=65&&r>=75&&c>=70)?'緊繃與掌控':(chosen==='矛盾'&&bodySelected&&a>=60&&r>=60)?'兩股力':null;
 const stars=foil?5:intense>=2?4:(baseTier>=3||intense>=1||(chosen&&bodySelected))?3:Math.max(1,baseTier);
 return {stars,foil};
}
function showDeckRarity(starId,tierId,stars,caption,show=true){
 const el=$(starId), tag=$(tierId);
 el.hidden=!show||!stars;tag.hidden=!show;
 el.textContent=stars?'★'.repeat(stars):'';
 el.setAttribute('aria-label',stars?caption+'，'+stars+' 星':'不評級');
 tag.textContent=show?caption:'';
 el.closest('.deck-card').dataset.tier=String(stars||0);
}
function renderRealVisual(){''')
swap(""" $('deckDrugStars').hidden=!rec;
 $('deckFusionStars').hidden=!rec||weight===0;""",""" const explicitEmotion=$('emotionCardName').value;
 const emotionalBase=!body||hitop, selectedBody=!!body&&!hitop&&input!=='neutral';
 const em=emotionRarity(state.v,nearest(state.v).name,explicitEmotion);
 const baseTier=emotionalBase?em.stars:1;
 $('spectrumRarity').textContent='★'.repeat(em.stars)+' · '+deckRarityNames[em.stars];
 showDeckRarity('deckMoodStars','deckMoodTier',baseTier,deckRarityNames[baseTier]);
 const names=rec?.brandCount??0, dStar=names===0?0:names===1?3:names<=3?2:1;
 showDeckRarity('deckDrugStars','deckDrugTier',dStar,names?('目錄 '+names+' 個商品名'):'未分級',!!rec);
 const warning=rec?.info?.warning, wLabel=Object.hasOwn(reviewedTerms,rec?.key??'');
 // Six is a warning badge only. Do not infer a boxed warning from unreviewed sources.
 const boss=!!rec?.info?.cite&&(/黑框警示/.test(warning??'')||['midazolam','sertraline','fluoxetine hydrochloride','bupropion hydrochloride'].includes(rec.referenceKey));
 $('deckBoss').hidden=!boss;
 $('deckBoss').closest('.deck-card').classList.toggle('has-boss',boss);
 $('deckBossText').textContent=boss?warning:'';
 if(boss)$('deckBossSource').href=rec.info.cite;else $('deckBossSource').removeAttribute('href');
 $('deckDrugWarning').hidden=!rec||boss;
 $('deckDrugWarning').textContent=warning?'原始標籤警示另列':wLabel?'部分反應已核對':'具有未知風險';
 const fusionActive=!!rec&&weight>0;
 const deck=fusionRarity(state.v,em.stars,explicitEmotion,selectedBody);
 showDeckRarity('deckFusionStars','deckFusionTier',deck.stars,deckRarityNames[deck.stars],fusionActive);
 $('deckFoilName').hidden=!fusionActive||!deck.foil;
 $('deckFoilName').textContent=deck.foil?'✦ '+deck.foil:'';
 $('deckFoilName').closest('.deck-card').classList.toggle('foil',fusionActive&&!!deck.foil);""")
p('mood-synth-v0.29.html').write_text(s)
out=p('dist/mood029');out.mkdir(exist_ok=True);(out/'index.html').write_text(s)
