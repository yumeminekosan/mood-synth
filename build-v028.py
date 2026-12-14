from pathlib import Path
import json
p=Path;s=p('mood-synth-v0.27.html').read_text()
def swap(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b,1)
swap('0.27 · 藥物知識庫與 Kaffee 曲線取捨','0.28 · 一鍵呼叫 sitter')
swap('<button id="quickHelp" type="button">我感到不適</button></header>','''<div class="row quick-actions" aria-label="快速求助"><button id="quickHelp" type="button">我感到不適</button><a id="quickSitter" class="call-sitter" hidden>呼叫 sitter</a></div><p id="quickHelpStatus" role="status"></p><button id="undoQuickHelp" type="button" hidden>撤回剛才的標記</button></header>''')
swap('</style><main>','''#helpPanel{width:min(94vw,580px);max-height:88vh;max-height:88dvh;overflow:auto}
.call-sitter{display:inline-flex;align-items:center;min-height:44px;padding:.6rem .8rem;border:1px solid #f4bd9a;border-radius:8px;color:#1b1616;background:#f4bd9a;font-weight:700;text-decoration:none}
.call-sitter[hidden]{display:none}.call-sitter:focus-visible{outline:3px solid white;outline-offset:3px}
.deck-card.marked-discomfort{outline:2px solid #edb08d;outline-offset:-2px}.help-turn{border-top:1px solid #535c72;padding-top:.75rem;margin-top:.9rem}#quickHelpStatus:empty{display:none}
@media(max-width:580px){main{padding-bottom:calc(88px + env(safe-area-inset-bottom,0px))}.quick-actions{position:fixed;z-index:5;bottom:0;left:0;right:0;background:#101218;border-top:1px solid #535c72;padding:.5rem .75rem calc(.5rem + env(safe-area-inset-bottom,0px));justify-content:center}.quick-actions>*{flex:1;max-width:220px;justify-content:center}}
</style><main>''')
a=s.index('<section class="help">');b=s.index('<section><h2>06 /',a)
s=s[:a]+'''<section class="help" id="helpSettings"><h2>05 / 我感到不適</h2><p class="sub" id="sitterSetup">保存 sitter 電話後，會出現獨立的「呼叫 sitter」。沒有設定也可純記錄。</p>
<label>sitter 稱呼（可留空）<input id="sitterName" maxlength="40" autocomplete="off"></label>
<label>sitter 電話（可留空）<input id="phone" type="tel" maxlength="40" autocomplete="off" placeholder="手機號碼，可加國碼"></label>
<label>預寫給 sitter 的訊息（可留空）<textarea id="draft" maxlength="3000" placeholder="訊息由你自己寫。"></textarea></label>
<div class="row"><button id="saveHelp" type="button">保存 sitter 設定</button><button id="help" type="button">我感到不適</button></div><p id="sitterSaveStatus" role="status"></p></section>
<dialog id="helpPanel" aria-labelledby="helpTitle"><h2 id="helpTitle">我感到不適</h2><p id="acknowledge">你剛才說你感到不適。我看到了。你不需要先解釋原因。</p><p id="shownWords" hidden></p><p id="shownAxes"></p>
<p id="helpFlagText">已標記目前色片組合。沒有發出訊息，也沒有自動打電話。</p>
<div class="row"><a id="modalSitter" class="call-sitter" hidden>呼叫 sitter</a><button id="closeHelp" type="button" autofocus>僅保存並關閉</button><button id="noise" type="button" aria-pressed="false">播放白噪音</button><button id="undoHelp" type="button">撤回這次標記</button></div>
<p id="helpContactHint" class="sub"></p>
<details id="helpMessage" class="help-turn"><summary>傳訊息給 sitter</summary><label>這次的訊息（修改不會覆蓋預寫草稿）<textarea id="incidentDraft" maxlength="3000"></textarea></label>
<div class="row"><button id="shareSitter" type="button" hidden>分享這段訊息</button><a id="sms" class="call-sitter" hidden>開啟與 sitter 的簡訊</a><button id="copy" type="button">複製訊息</button></div>
<p class="sub">若簡訊沒有帶入文字，可先複製、開啟簡訊後再貼上。發送由你在裝置上確認。</p>
<label id="manualCopy" hidden>手動選取草稿<textarea id="manualDraft" readonly></textarea></label></details><p id="helpStatus" role="status"></p>
<details class="help-turn"><summary>緊急支援（不會自動撥號）</summary><p>如果可能用藥過量、呼吸困難、無法保持清醒，或此刻可能傷害自己：在英國可撥 <a href="tel:999">999</a>。<a href="https://www.nhs.uk/conditions/poisoning/" rel="noopener noreferrer" target="_blank">NHS 中毒資訊</a>；在其他地區使用當地緊急電話。</p></details></dialog>
'''+s[b:]
swap('baseline:\'\',phone:\'\',draft:\'\'','baseline:\'\',phone:\'\',draft:\'\',sitterName:\'\'')
swap('let persistent=true, state=empty(), lastMark=null, noise;','let persistent=true, state=empty(), lastMark=null, quickMark=null, paintedFusion=null, noise;')
swap('function currentKey(){','function legacyHelpKey(){')
swap("""function renderPuzzleFlag(){
 $('alert').hidden=!state.records.some(e=>e.type==='flag'&&e.combo===currentKey());
}""","""function currentKey(){
 const drug=$('drugRef').value;
 const shown=drug&&paintedFusion?.drug===drug?paintedFusion:null;
 const color=shown?.color??palette(state.v);
 const [bucket,card,base]=JSON.parse(legacyHelpKey());
 return JSON.stringify([bucket,card,'rgb-v028:'+JSON.stringify([base,color]),0]);
}
function renderPuzzleFlag(){
 const exact=currentKey(), old=legacyHelpKey(), records=state.records.filter(e=>e.type==='flag');
 const match=records.some(e=>e.combo===exact), legacy=records.some(e=>e.combo===old);
 const [bucket,card,base]=JSON.parse(old);
 const related=records.some(e=>{
  try{const arr=JSON.parse(e.combo);return arr[0]===bucket&&arr[1]===card&&arr[2].startsWith('rgb-v028:')&&JSON.parse(arr[2].slice(9))[0]===base;}catch{return false;}
 });
 $('alert').hidden=!(match||legacy||related);
 $('alert').textContent=match?'你曾把這組拼圖的這個顏色標記為不適。這是你的記錄，不是風險評級。':related?'你曾把這組拼圖的另一個色深標記為不適。':'你曾把相近的拼圖標記為不適；舊版記錄未保存當時的顏色。';
 $('realMixThird').closest('.deck-card').classList.toggle('marked-discomfort',match);
}""")
swap("['baseline','phone','draft']","['baseline','phone','draft','sitterName']")
swap("renderPuzzleFlag();\n renderPreUse(rec);","renderPreUse(rec);")
swap(" $('realMixRgb').textContent=third;"," $('realMixRgb').textContent=third;\n paintedFusion={drug:rec?.key??'',base:hitop?'hitop':custom&&words?'custom:'+normalizeName(words):input,color:third};\n renderPuzzleFlag();")
a=s.index('function readHelp(){');b=s.index("$('noise').onclick=",a)
s=s[:a]+'''function sitterNumber(raw){
 const clean=String(raw??'').trim().replace(/[ ().-]/g,'');
 return /^\\+?[0-9]{7,15}$/.test(clean)?clean:'';
}
function refreshSitter(){
 const phone=sitterNumber(state.phone), name=state.sitterName?.trim()||'sitter';
 for(const id of ['quickSitter','modalSitter','sms']){
  const a=$(id);a.hidden=!phone;
  if(phone)a.href=(id==='sms'?'sms:':'tel:')+phone;else a.removeAttribute('href');
  if(id!=='sms')a.textContent='呼叫 '+name;
 }
 $('sitterSetup').textContent=phone?'已設定 '+name+'。可直接呼叫，或保留一段預寫訊息。':'保存 sitter 電話後，會出現獨立的「呼叫 sitter」。沒有設定也可純記錄。';
 $('helpContactHint').textContent=phone?'已設定 '+name+'。呼叫會交給裝置電話介面；網頁無法確認接通。':'還沒有設定 sitter。';
 $('shareSitter').hidden=typeof navigator.share!=='function';
}
$('saveHelp').onclick=()=>{
 const phone=$('phone').value.trim();
 if(phone&&!sitterNumber(phone)){$('sitterSaveStatus').textContent='這個號碼無法用於呼叫。原設定沒有更動。';$('phone').focus();return;}
 state.phone=phone;state.draft=$('draft').value;state.sitterName=$('sitterName').value.trim();save();
 refreshSitter();$('sitterSaveStatus').textContent=persistent?'已保存到此裝置的瀏覽器。':'目前只能在這個分頁暫存。';
};
function stopNoise(){if(noise){void noise.close();noise=null}$('noise').setAttribute('aria-pressed','false');$('noise').textContent='播放白噪音'}
function markDiscomfort(){
 const drug=byKey.get($('drugRef').value);
 const name=drug?$('bodyColorName').textContent+' / '+drug.ingredient+' · '+$('realMixRgb').textContent:nearest(state.v).name+' · '+palette(state.v);
 return add({type:'flag',time:Date.now(),combo:currentKey(),name},'已標記目前組合');
}
$('help').onclick=()=>{
 if($('helpPanel').open)return;
 lastMark=markDiscomfort();refreshSitter();
 $('helpFlagText').textContent=persistent?'已標記目前色片組合。沒有發出訊息，也沒有自動打電話。':'已在這個分頁暫時標記色片。沒有發出訊息，也沒有自動打電話。';
 $('helpStatus').textContent='';$('manualCopy').hidden=true;$('manualDraft').value='';$('incidentDraft').value=state.draft;$('helpMessage').open=false;
 const words=state.words.trim();$('shownWords').hidden=!words;$('shownWords').textContent=words?'你的原話：'+words:'';$('shownAxes').textContent='你記下：'+labels.map((n,i)=>n+' '+state.v[i]).join('／');
 $('helpPanel').showModal();
};
$('quickHelp').onclick=()=>$('help').click();
$('quickSitter').onclick=e=>{
 if(!sitterNumber(state.phone)){e.preventDefault();return;}
 quickMark=markDiscomfort();$('undoQuickHelp').hidden=false;
 $('quickHelpStatus').textContent='已標記目前拼圖。已請裝置開啟撥號，網頁不會知道有沒有接通。';
};
$('undoQuickHelp').onclick=()=>{if(quickMark)remove(quickMark);quickMark=null;$('undoQuickHelp').hidden=true;$('quickHelpStatus').textContent='已撤回標記；不影響裝置上的通話。';};
$('modalSitter').onclick=e=>{if(!sitterNumber(state.phone)){e.preventDefault();return;}$('helpStatus').textContent='已請裝置開啟撥號，尚未確認接通。';};
$('closeHelp').onclick=()=>$('helpPanel').close();
$('undoHelp').onclick=()=>{if(lastMark)remove(lastMark);lastMark=null;$('helpPanel').close();$('status').textContent='已撤回這次不適標記；不影響裝置已進行的操作。'};
$('helpPanel').addEventListener('close',()=>{stopNoise();$('incidentDraft').value='';$('manualDraft').value='';});
$('sms').onclick=e=>{if(!sitterNumber(state.phone)){e.preventDefault();return;}$('helpStatus').textContent='已請裝置開啟簡訊；網頁未發送。';};
$('copy').onclick=async()=>{const text=$('incidentDraft').value;
 if(!text.trim()){$('helpStatus').textContent='目前沒有訊息可複製。';return;}
 try{await navigator.clipboard.writeText(text);if($('helpPanel').open)$('helpStatus').textContent='已複製；未發送。';}
 catch{if(!$('helpPanel').open)return;$('manualDraft').value=text;$('manualCopy').hidden=false;$('manualDraft').focus();$('manualDraft').select();$('helpStatus').textContent='可在這裡手動複製；未發送。';}
};
$('shareSitter').onclick=async()=>{
 const text=$('incidentDraft').value;
 if(!text.trim()){$('helpStatus').textContent='目前沒有訊息可分享。';return;}
 try{await navigator.share({text});if($('helpPanel').open)$('helpStatus').textContent='已交給裝置的分享介面；網頁無法查證收件或發送。';}
 catch(e){if($('helpPanel').open)$('helpStatus').textContent=e.name==='AbortError'?'分享已取消。':'無法打開分享介面，可改用複製。';}
};
'''+s[b:]
swap("state=empty();lastMark=null;document.dispatchEvent","state=empty();lastMark=null;quickMark=null;$('undoQuickHelp').hidden=true;$('quickHelpStatus').textContent='';$('sitterSaveStatus').textContent='';refreshSitter();document.dispatchEvent")
swap("setForm();storageText();renderAll();","setForm();refreshSitter();storageText();renderAll();")
p('mood-synth-v0.28.html').write_text(s)
out=p('dist/mood028');out.mkdir(exist_ok=True);(out/'index.html').write_text(s)
