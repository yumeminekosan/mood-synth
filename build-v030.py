from pathlib import Path
p=Path
s=p('mood-synth-v0.29.html').read_text()
def swap(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
swap('0.29 · 稀有度與特殊閃卡','0.30 · 融合塔羅')
swap('03 / 玩家融合卡','03 / 最終塔羅')
swap('id="realMixThird" class="swatch" aria-hidden="true"></div>','id="realMixThird" class="swatch tarot-art" aria-hidden="true"><span id="tarotGlyph"></span></div>')
swap('<small id="realMixRgb"></small></article>','<small id="tarotCombination"></small><small id="realMixRgb"></small></article>')
swap('<p id="realFusionName" role="status"></p>','''<div id="tarotReading" class="tarot-reading" hidden>
 <h4 id="tarotReadingTitle"></h4>
 <p class="sub">象徵式推演，讀的是你的自評，不是預測服藥反應。藥卡參與牌面配色，不決定下一幕。</p>
 <dl><dt>牌意</dt><dd id="tarotMeaning"></dd><dt>下一幕</dt><dd id="tarotScene"></dd><dt>留給自己的問題</dt><dd id="tarotQuestion"></dd></dl>
 </div><p id="realFusionName" class="sub" role="status"></p>''')
swap('這張藥卡帶來的資料','藥物資料與警示（不參與解牌）')
swap('第三色仍是色彩融合。','這些研究不參與塔羅解牌。')
swap('</style><main>','''.deck-result .tarot-art{display:grid;place-items:center;position:relative;outline-offset:-4px;outline:1px solid #ffe3b599}
.deck-result .tarot-art:not(.revealed){outline:none}
#tarotGlyph{display:none;font-size:clamp(1.4rem,5vw,2.7rem);line-height:1;color:#fff6e7;text-shadow:0 1px 4px #101218;background:#251c38af;border-radius:50%;width:1.33em;height:1.33em;place-items:center}
.tarot-art.revealed #tarotGlyph{display:grid}
#tarotCombination:not(:empty),#realMixRgb:not(:empty){display:block}
.tarot-reading{border:1px solid #957ebb;border-radius:12px;padding:.8rem;background:#211a2d;color:#f6edfc}
.tarot-reading h4{margin:0;font-size:1.12rem}.tarot-reading dt{color:#f3d9ff;font-weight:700}.tarot-reading dd{margin:0 0 .7rem}
</style><main>''')
swap('function renderRealVisual(){','''const tarotDeck=Object.freeze({
 moon:['XVIII','☾','月亮','眼前有霧，未必每一道影子都需要立刻解釋。','下一幕也許不是找到答案，而是先辨認哪一句是你知道的，哪一句是你擔心的。','現在有哪一件事，不必今晚就弄清楚？'],
 hermit:['IX','◇','隱士','把燈照在腳邊，不必一次照亮整條路。','這一幕可以把世界縮到一件小事：一個地方、一句話、一個你看得見的輪廓。','此刻你想獨處，還是只想少一點聲音？'],
 strength:['VIII','✸','力量','力道還在；溫柔也能和它待在同一張牌裡。','下一幕可以是保留那股力氣，先決定要不要回應，而不是跟著最快的念頭走。','哪一件事值得你保留這份力氣？'],
 temperance:['XIV','⌘','節制','兩杯水彼此交換；不必把其中一杯倒空。','下一幕可以讓兩個感受同時在場，不急著決定哪個才算真的。','如果兩個感受都是真的，你會怎麼替它們命名？'],
 star:['XVII','✧','星星','光不必很亮，能辨認方向就夠。','下一幕可以為一個微小、具體的期待留一點地方。','有哪一個小小的期待，你願意先不否定？'],
 chariot:['VII','◆','戰車','動能和方向是兩件事：很想往前，不必立刻選路。','下一幕可以只選一個目標，其他路口暫時不做決定。','如果只走一步，你希望那一步往哪裡？'],
 justice:['XI','✦','正義','把事情和你對事情的感覺分開，不等於否定感覺。','下一幕可以各留一行：發生了什麼、它對你意味著什麼。','哪一部分是眼前的事實，哪一部分是你給它的名字？'],
 hanged:['XII','⋈','倒吊人','畫面暫停了；暫停本身也是一種位置。','下一幕可以只換一個觀看角度，不必逼自己馬上動起來。','同樣的處境，如果是朋友告訴你，你會先聽見什麼？']
});
function chooseTarot([a,r,c],named){
 if(named==='矛盾')return tarotDeck.temperance;
 if(named==='悲傷'||named==='麻木')return r>58?tarotDeck.hanged:tarotDeck.hermit;
 if(named==='喜悅')return r>=65?tarotDeck.chariot:tarotDeck.star;
 if(named==='憤怒')return c>=45?tarotDeck.strength:tarotDeck.chariot;
 if(named==='害怕'||a>=75&&c<60)return tarotDeck.moon;
 if(named==='平靜')return tarotDeck.star;
 if(r<=28&&c<45)return tarotDeck.hermit;
 if(r>=72)return c>=60?tarotDeck.strength:tarotDeck.chariot;
 if(c>=70)return tarotDeck.justice;
 if(a>=58)return tarotDeck.hanged;
 return tarotDeck.temperance;
}
function renderTarot(active,v,named,baseName,rec){
 const reading=$('tarotReading'), art=$('realMixThird');
 reading.hidden=!active;art.classList.toggle('revealed',active);
 const card=active?chooseTarot(v,named):null;
 const [number,glyph,name,meaning,scene,question]=card??['','','','','',''];
 $('tarotGlyph').textContent=glyph;
 $('tarotCombination').textContent=active?baseName+' ＋ '+rec.name:'';
 $('tarotReadingTitle').textContent=active?number+' · '+name:'';
 $('tarotMeaning').textContent=meaning;$('tarotScene').textContent=scene;$('tarotQuestion').textContent=question;
 return active?number+' · '+name:'';
}
function renderRealVisual(){''')
swap("$('deckFusionTitle').textContent=rec&&weight>0?baseName+' · '+fused.name:(rec?'深度或拍數為零':'尚未融合');", """const majorArcana=renderTarot(fusionActive,state.v,explicitEmotion,baseName,rec);
 $('deckFusionTitle').textContent=majorArcana||(rec?'調整色深後翻牌':'尚未翻牌');""")
p('mood-synth-v0.30.html').write_text(s)
out=p('dist/mood030');out.mkdir(exist_ok=True);(out/'index.html').write_text(s)
