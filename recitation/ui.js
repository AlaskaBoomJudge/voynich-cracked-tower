'use strict';
const el=id=>document.getElementById(id);
const A=Workshop;
const defaults=Object.fromEntries(Array.from(document.querySelectorAll('input,select,textarea'),x=>[x.id,x.value]));
const int=id=>Math.max(+el(id).min,Math.min(+el(id).max,Math.trunc(+el(id).value||0)));
const modes={
 sound:'Each approximate syllable becomes a three-part cue. Select a token to follow its construction.',
 interval:'Keep the consonant classes. Record how the vowel changes from the last syllable, even across a gap.',
 vowels:'Keep only one vowel per syllable. Choose a generated stem that ends in the matching category.',
 free:'Let a model assemble tokens from glyph sequences. There is no hidden message in this sample.'
};
let lines=[],tokens=[],selected=0,track='',buttons=[],audio=null,timers=[];
function stop(){
 for(const id of timers)clearTimeout(id);
 timers=[];
 if(audio){audio.close().catch(()=>{});audio=null}
 buttons.forEach(b=>b.classList.remove('playing'));
 el('listen').textContent='Hear vowel pattern';
}
function selectToken(i){
 selected=i;
 buttons.forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)));
 const t=tokens[i];
 const prefix=t.pre?'prefix '+t.pre+' + ':'';
 const suffix=t.y?' + closing y':'';
 const state={open:'paragraph opening',line:'line opening',gap:'restart',large:'wide restart',small:'narrow restart',in:'after '+t.p}[t.L];
 const info=t.cue?t.cue.word+' → '+t.cue.part+' → '+(el('mode').value==='vowels'?t.cue.key[1]:t.cue.key)+(t.key!==t.cue.key?' → '+t.key:'')+' · ':'';
 el('detail').textContent='Token '+(i+1)+' · '+info+prefix+t.stem+suffix+' → '+t.word+' ('+state+')';
}
function update(){
 stop();
 const mode=el('mode').value,free=mode==='free',wide=el('width').value;
 const ruleOK=mode==='sound'||mode==='interval';
 el('style').querySelector('[value="rule"]').disabled=!ruleOK;
 if(!ruleOK&&el('style').value==='rule')el('style').value='1';
 const style=el('style').value,manual=style==='rule';
 el('seed').disabled=el('next').disabled=manual;
 el('inputArea').hidden=free;el('freeControls').hidden=!free;
 el('after').max=int('length')-1;el('after').disabled=wide==='off';
 if(Number(el('after').value)>Number(el('after').max))el('after').value=el('after').max;
 const cues=free?[]:A.parse(el('input').value);
 const n=free?int('number'):cues.length;
 el('description').textContent=modes[mode];
 el('caption').textContent='Synthetic EVA · '+n+' tokens';
 el('out').replaceChildren();el('save').disabled=!n;el('toggle').disabled=!n;
 el('recover').hidden=!n;el('listen').hidden=free;
 if(!n){
   el('detail').textContent='Enter a word with a vowel in the Latin alphabet.';
   lines=[];tokens=[];buttons=[];return;
 }
 const layout=A.plan(n,int('length'),wide==='off'?0:int('after'),wide);
 lines=A.write(profiles[style]||{},layout,{mode,seed:int('seed'),cues,manual,echo:+el('echo').value});
 tokens=lines.flat();buttons=[];
 for(const line of lines){
   const row=document.createElement('div');
   row.className='verse'+(line[0].L==='open'?' first':'');
   for(const t of line){
     if(t.L==='large'||t.L==='small'){
       const gap=document.createElement('span');
       gap.className='gap '+t.L;gap.textContent='│';gap.setAttribute('aria-label',t.L+' gap');row.append(gap);
     }
     const b=document.createElement('button'),idx=buttons.length;
     b.className='token';b.setAttribute('aria-label','Token '+(idx+1)+' '+t.word);
     for(const [v,mark] of [[t.pre,true],[t.stem,false],[t.y,true]]){
       if(!v)continue;
       const span=document.createElement('span');span.textContent=v;
       if(mark)span.className='mark';b.append(span);
     }
     b.onclick=()=>selectToken(idx);buttons.push(b);row.append(b);
   }
   el('out').append(row);
 }
 selectToken(Math.min(selected,n-1));
 const words=tokens.map(t=>t.word);
 if(free){
   el('check').textContent='No input stream';
   el('decoded').textContent=new Set(words).size+' spellings · '+new Set(words.map(A.strip)).size+' underlying forms';
   el('explain').textContent='Select a token to see how it was spelled. A recurring token can arise without deliberate reuse.';
   return;
 }
 const vowels=mode==='vowels';
 const recovered=vowels?words.map(A.readVowel):A.decode(words,mode==='interval');
 const passed=recovered.filter((c,i)=>c===(vowels?cues[i].key[1]:cues[i].key)).length;
 track=recovered.map(c=>vowels?c:c[1]).join('');
 el('check').textContent=passed+' / '+n+(vowels?' vowels':' cues')+' read back';
 const shown=recovered.slice(0,32);
 el('decoded').textContent=shown.join(' ')+(recovered.length>32?' …':'');
 el('explain').textContent='Recovery starts with the generated spellings. Several readings can share one cue. The first 32 vowels play as five invented notes, with no historical pitch assignments.';
}
el('listen').onclick=async()=>{
 if(audio){stop();return}
 try{
   const C=window.AudioContext||window.webkitAudioContext;
   const ctx=audio=new C();
   await ctx.resume();
   if(ctx!==audio)return;
   const notes=track.slice(0,32);
   el('listen').textContent='Stop sound';
   Array.from(notes).forEach((v,i)=>{
     const start=ctx.currentTime+.04+i*.245;
     const osc=ctx.createOscillator(),g=ctx.createGain();
     osc.frequency.value=[261.63,293.66,329.63,392,440]['aeiou'.indexOf(v)];
     g.gain.setValueAtTime(.0001,start);g.gain.exponentialRampToValueAtTime(.085,start+.015);g.gain.exponentialRampToValueAtTime(.0001,start+.235);
     osc.connect(g);g.connect(ctx.destination);osc.start(start);osc.stop(start+.24);
     timers.push(setTimeout(()=>{if(i)buttons[i-1].classList.remove('playing');buttons[i].classList.add('playing')},40+i*245));
   });
   timers.push(setTimeout(stop,70+245*notes.length));
 }catch{stop();el('explain').textContent='Audio playback is unavailable in this browser. The recovered cues are shown above.'}
};
el('toggle').onclick=()=>{
 const hide=el('out').classList.toggle('plain');
 el('toggle').textContent=hide?'Show colors':'Hide colors';
};
el('save').onclick=()=>{
 const header='Synthetic EVA · '+el('mode').selectedOptions[0].text+' · '+el('style').selectedOptions[0].text+' · seed '+int('seed');
 const file=new Blob([header+'\n\n'+A.format(lines)+'\n'],{type:'text/plain;charset=utf-8'});
 const a=document.createElement('a');a.href=URL.createObjectURL(file);a.download='synthetic-eva.txt';a.click();
 setTimeout(()=>URL.revokeObjectURL(a.href),1500);
};
el('next').onclick=()=>{el('seed').value=(int('seed')+1)%1000000;update()};
el('reset').onclick=()=>{
 for(const [id,val] of Object.entries(defaults))el(id).value=val;
 el('out').classList.remove('plain');el('toggle').textContent='Hide colors';selected=0;update()
};
for(const input of document.querySelectorAll('input,select,textarea')){
 input.addEventListener('input',update);
 if(input.type==='number')input.addEventListener('change',()=>{input.value=int(input.id);update()});
}
for(const [row,tail] of Object.entries(A.ends)){
 const d=document.createElement('div');d.textContent=(row==='-'?'Open':row)+' · '+tail.join('   ');el('table').append(d)
}
update();
