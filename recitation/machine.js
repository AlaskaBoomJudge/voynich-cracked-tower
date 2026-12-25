/* Experimental shared sound table and scribal rendering. All text is synthetic EVA. */
'use strict';
const Workshop=(()=>{
 const vowels='aeiou',heads={'-':'',K:'t',T:'k',P:'sh',N:'cth',R:'ch',S:'kch'};
 const ends={'-':['aiin','ey','ol','y','eey'],N:['an','en','ain','oin','iin'],R:['ar','er','ir','or','eor'],S:['as','es','is','os','eos'],T:['al','edy','eol','ody','eedy']};
 function soundTable(key){
   const [on,v,c]=key;
   const tail=ends[c][vowels.indexOf(v)];
   return heads[on]+tail;
 }
 const inv=new Map();
 for(const a in heads)for(const v of vowels)for(const c in ends){
   const k=a+v+c;
   if(inv.has(soundTable(k)))throw Error('Ambiguous sound table');
   inv.set(soundTable(k),k);
 }
 function strip(w){
   return w.replace(/^(?:d(?=a)|qo(?=[ktpf])|[oy](?=[ktpf])|q(?=o)|[dsy](?=[cs]h))/,'').replace(/([lrs])y$/,'$1');
 }
 function parse(text){
   const all=[];
   for(const word of text.toLowerCase().replaceAll('æ','ae').replaceAll('œ','oe').normalize('NFD').replace(/[\u0300-\u036f]/g,'').match(/[a-z]+/g)||[]){
     const gs=word.replace(/^i(?=[aeiouy])/,'j').match(/qu|ph|th|ch|ae|oe|au|./g);
     const vv=gs.map((s,j)=>/^[aeiouy]/.test(s)?j:-1).filter(i=>i>=0);
     let a=0;
     vv.forEach((v,j)=>{
       let b=gs.length;
       if(j+1<vv.length){
         const z=vv[j+1];b=Math.max(v+1,z-1);
         if(z>=v+3&&['l','r'].includes(gs[z-1])&&['p','b','t','d','c','g','f','ph','th','ch'].includes(gs[z-2]))b--;
       }
       const l=gs.slice(a,v).join(''),r=gs.slice(v+1,b).join('');
       const first=!l?'-':/^[cgkq]/.test(l)?'K':/^[dt]/.test(l)?'T':/^[sxz]/.test(l)?'S':/^[bpfv]/.test(l)?'P':/^[mn]/.test(l)?'N':'R';
       const mid=({ae:'e',oe:'e',au:'o',y:'i'})[gs[v]]||gs[v];
       const last=!r?'-':/[mn]$/.test(r)?'N':/[rl]$/.test(r)?'R':/[sx]$/.test(r)?'S':'T';
       all.push({word,part:gs.slice(a,b).join(''),key:first+mid+last});
       a=b;
     });
   }
   return all;
 }
 function shift(key,prev,undo=false){
   const step=(vowels.indexOf(key[1])+(undo?1:-1)*vowels.indexOf(prev)+5)%5;
   return key[0]+vowels[step]+key[2];
 }
 function decode(words,interval=false){
   let prev='a';
   return words.map(w=>{
     const k=inv.get(strip(w));
     if(!k)throw Error('No cue for '+w);
     const v=interval?shift(k,prev,true):k;prev=v[1];return v;
   });
 }
 function random(seed){
   let u=seed>>>0;
   return ()=>{u=(u+0x6D2B79F5)>>>0;let t=Math.imul(u^u>>>15,1|u);t^=t+Math.imul(t^t>>>7,61|t);return ((t^t>>>14)>>>0)/4294967296};
 }
 function draw(T,rng,keys,prior=6){
   for(let j=0;j<keys.length;j++){
     const t=T[keys[j]];if(!t)continue;
     const n=t.reduce((s,p)=>s+p[1],0);
     if(j+1<keys.length&&rng()<prior/(n+prior))continue;
     let q=n*rng();
     for(const [item,w] of t){q-=w;if(q<0)return item}
   }
   return '';
 }
 function newStem(T,rng,L,R,p){
   const z=L==='in'?R:L;
   for(let attempt=0;attempt<12;attempt++){
     let a='~',b=draw(T,rng,['H/'+z+'/'+p,'H/'+z,'H']),w=b;
     for(let i=1;i<10;i++){
       const tail=draw(T,rng,['R/'+R+'/'+a+'/'+b,'T/'+a+'/'+b,'T/'+b],4);
       if(!tail||tail==='$')break;
       w+=tail;a=b;b=tail;
     }
     if(w&&strip(w)===w)return w;
   }
   return 'ol';
 }
 function family(s){return /^[ktpf]/.test(s)?'G':/^[cs]h/.test(s)?'B':/^[ao]/.test(s)?s[0]:''}
 function readVowel(w){return ({y:'i',l:'e',n:'a',r:'o'})[strip(w).at(-1)]||'u'}
 function vowelStem(T,rng,L,R,p,v){
   // Rejection sampling is an implementation convenience. A human could use five bins.
   for(let i=0;i<64;i++){
     const s=newStem(T,rng,L,R,p);
     if(readVowel(s)===v)return s;
   }
   return ({a:'aiin',e:'ol',i:'chy',o:'or',u:'sho'})[v];
 }
 function byHand(stem,L,R,p,above){
   // A deterministic foil needing no reference frequencies or random draws.
   let pre='',y='';
   const f=family(stem),gap=['small','large','gap'].includes(L);
   if(f==='G'){
     if(gap)pre=L==='large'?'y':'o';
     else if(L==='line')pre=above==='o'?'qo':'o';
     else if(L==='in')pre=p==='y'?'qo':'lnr'.includes(p)?'o':'';
   }else if(f==='B'&&(L==='line'||L==='large'))pre='d';
   else if(f==='a'&&(L!=='in'||!['r','s'].includes(p)))pre='d';
   else if(f==='o'&&((L==='in'&&p==='y')||(L==='line'&&above==='o')))pre='q';
   if(R!=='in'&&/[lrs]$/.test(stem))y='y';
   return [pre,y];
 }
 function write(T,layout,options={}){
   const {mode='free',seed=47,manual=false,cues=[],echo=0}=options;
   const result=[];let above='',j=0,prev='a',pool=[];
   for(const row of layout){
     let line=[];
     for(let b=0;b<row.length;b++){
       const [n,entry]=row[b];
       for(let i=0;i<n;i++,j++){
         const L=i===0?entry:'in',R=i===n-1?(b===row.length-1?'end':'stop'):'in';
         const kind=L==='large'||L==='small'?'gap':L;
         const p=i?line.at(-1).word.at(-1):'-';
         if(L==='open'){pool=[];above=''}
         if(mode!=='free'&&!cues[j])throw Error('Missing input at cue '+j);
         const cue=mode==='free'?null:cues[j];
         const key=cue?(mode==='interval'?shift(cue.key,prev):cue.key):'';
         if(cue)prev=cue.key[1];
         // Separate streams for content, prefix and suffix at each position.
         const seed0=(seed+Math.imul(j+1,0x9e3779b1))>>>0;
         const rng=random(seed0);
         const stem=mode==='vowels'?vowelStem(T,rng,kind,R,p,key[1]):cue?soundTable(key):echo&&pool.length&&rng()<echo?pool[Math.floor(rng()*pool.length)]:newStem(T,rng,kind,R,p);
         pool.push(stem);if(pool.length>24)pool.shift();
         let pre='',y='';
         const f=family(stem);
         if(manual)[pre,y]=byHand(stem,L,R,p,above);
         else{
           if(f){
             const path='P/'+f+'/';
             const keys=L==='in'?[path+'in/'+p,path+'in']:L===kind?[path+kind]:[path+L,path+kind];
             if(!T[keys.at(-1)])keys.push('P/'+f);
             pre=draw(T,random(seed0^0xa341316c),keys,5);
           }
           if(/[lrs]$/.test(stem))y=draw(T,random(seed0^0xc8013ea4),['Y/'+R+'/'+stem.at(-1),'Y/'+R],5);
         }
         const word=pre+stem+y;
         if(strip(word)!==stem)throw Error('Inconsistent spelling '+word);
         line.push({word,stem,pre,y,key,cue,L,R,p});
       }
     }
     above=line[0].word.startsWith('qo')?'q':line[0].word.startsWith('o')?'o':'';
     result.push(line);
   }
   return result;
 }
 function plan(n,columns,breakAfter,width){
   const lines=[];
   while(n>0){
     const k=Math.min(n,columns),z=lines.length%5===0?'open':'line';
     lines.push(breakAfter>0&&breakAfter<k?[[breakAfter,z],[k-breakAfter,width]]:[[k,z]]);
     n-=k;
   }
   return lines;
 }
 function format(rows){return rows.map(r=>r.map(t=>(['small','large','gap'].includes(t.L)?'| ':'')+t.word).join(' ')).join('\n')}
 return {parse,strip,decode,plan,write,format,soundTable,heads,ends,shift,readVowel};
})();
if(typeof module!=='undefined')module.exports=Workshop;
