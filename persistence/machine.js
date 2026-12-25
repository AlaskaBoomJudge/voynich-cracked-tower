'use strict';
const LineModel=(()=>{
  function random(seed){
    let s=seed>>>0;
    return ()=>{let v=s=(s+0x6d2b79f5)>>>0;v=Math.imul(v^(v>>>15),1|v);v^=v+Math.imul(v^(v>>>7),v|61);return ((v^(v>>>14))>>>0)/4294967296};
  }
  function units(w){return w.match(/c[ktpf]h|[cs]h|e+|i+|./g)||[]}
  function strip(w){
    return w.replace(/^(?:d(?=a)|qo(?=[ktpf])|[oy](?=[ktpf])|q(?=o)|[dsy](?=[cs]h))/,'').replace(/([lrs])y$/,'$1');
  }
  const kind=h=>['k','t','p','f'].includes(h)?'G':['ch','sh'].includes(h)?'B':['a','o'].includes(h)?h:'-';
  const final=s=>!s?'-':s==='y'?'single_y':'yrlsno'.includes(s.at(-1))?s.at(-1):'other';
  const right=role=>['stop','end'].includes(role)?role:'normal';
  function token(c,h=units(c)[0]){return {h,r:c.slice(h.length),c}}
  function choose(list,rng){
    let total=0;
    for(const a of list)total+=a[1];
    let x=rng()*total;
    for(const a of list)if((x-=a[1])<0)return a[0];
    return list.at(-1)[0];
  }
  function smooth(T,keys,rng,prior=7){
    for(let i=0;i<keys.length;i++){
      const entries=T[keys[i]];
      if(!entries)continue;
      if(i<keys.length-1 && rng()<prior/(prior+entries.reduce((s,a)=>s+a[1],0)))continue;
      return choose(entries,rng);
    }
    return '';
  }
  function context(model,role,last){
    const all=model.heads['*'];
    let n=all.reduce((s,a)=>s+a[1],0);
    const p=Object.fromEntries(all.map(([h,m])=>[h,m/n]));
    for(const [key,weight] of [[role,18],[role+'/'+last,24]]){
      const subset=model.heads[key];
      if(!subset)continue;
      n=subset.reduce((s,a)=>s+a[1],0);
      for(const h in p)p[h]*=weight/(n+weight);
      for(const [h,m] of subset)p[h]+=m/(n+weight);
    }
    return p;
  }
  function memory(){
    const seen=[new Map(),new Map(),new Map()];
    let q=0;
    function clear(){q=0;for(const bank of seen)bank.clear()}
    function add(t){q++;seen[0].set(t.h,q);if(t.r)seen[1].set(t.r,q);seen[2].set(t.c,q)}
    function age(bank,x){
      const k=seen[bank].get(x);
      return k===undefined?0:Math.min(3,q-k+1);
    }
    function code(t){return age(0,t.h)+4*age(1,t.r)+16*age(2,t.c)}
    return {clear,add,code};
  }
  function multipliers(b){
    return Array.from({length:64},(_,code)=>{
      let v=0;
      for(let j=0;j<3;j++){
        const d=(code>>(j*2))&3;
        if(d)v+=b[3*j+d-1];
      }
      return Math.exp(v);
    });
  }
  function make(job){
    const M=job.model,forms=M.forms.map(([c,h])=>token(c,h)),lex=new Set(forms.map(t=>t.c)),banks={};
    const cond={};
    for(const status of ['end','stop','normal']){
      const totals={};
      const a=M.forms.map(([,h,n,l,s])=>{
        const count=status==='end'?l:status==='stop'?s:n-l-s;
        if(!totals[h])totals[h]=[0,0];
        totals[h][0]+=n;totals[h][1]+=count;
        return count;
      });
      cond[status]=M.forms.map(([,h,n],i)=>(a[i]+10*n/totals[h][0])/(totals[h][1]+10));
    }
    function bank(role,last){
      const key=role+'/'+last;
      if(banks[key])return banks[key];
      const p=context(M,role,last),d=cond[right(role)];
      let s=0;
      const cdf=Float64Array.from(forms,(t,i)=>s+=p[t.h]*d[i]);
      if(Math.abs(s-1)>1e-8)throw Error('Unnormalized distribution');
      return banks[key]={p,cdf};
    }
    function draw(cdf,rng){
      const u=rng();
      let i=0,k=cdf.length-1;
      while(i<k){const m=(i+k)>>>1;if(u<cdf[m])k=m;else i=m+1}
      return forms[i];
    }
    function newForm(p,rng){
      const first=Object.entries(p);
      for(let n=0;n<256;n++){
        let a='~',b=choose(first,rng),c=b;
        for(let j=1;j<11;j++){
          let x=smooth(M.char,[a+'/'+b,b],rng,4);
          if(!x||x==='$')break;
          c+=x;a=b;b=x;
        }
        if(!lex.has(c)&&strip(c)===c)return token(c);
      }
      throw Error('Cannot draw an unseen form');
    }
    function spell(t,role,last,rng){
      const f=kind(t.h),edge=right(role);
      const pre=f==='-'?'':smooth(M.surface,[f+'/'+role+'/'+last,f+'/'+role,f],rng);
      const post=/[lrs]$/.test(t.c)?smooth(M.surface,['Y/'+edge+'/'+t.c.at(-1),'Y/'+edge,'Y'],rng):'';
      const raw=pre+t.c+post;
      if(strip(raw)!==t.c)throw Error('Surface mismatch '+raw+' '+t.c);
      return {raw,pre,post};
    }
    function run(layout,seed,opts={}){
      const params=opts.params||job.params[opts.mode||'parts'];
      const W=multipliers(params),max=Math.max(...W),hist=memory();
      const step=random(seed),out=[];
      let k=0;
      for(const row of layout){
        let prev='',line=[];hist.clear();
        for(const role of row){
          if(role==='resume'){prev='';if(!opts.bridge)hist.clear()}
          const slotSeed=Math.floor(step()*4294967296),rng=random(slotSeed),last=final(prev);
          const {cdf,p}=bank(role,last);
          const supplied=opts.input?.[line.length]||(line.length===0?opts.initial:null);
          const unseen=!supplied&&rng()<M.escape;
          let t;
          if(supplied)t=token(strip(supplied));
          else if(unseen)t=newForm(p,rng);
          else if(!line.length||(role==='resume'&&!opts.bridge))t=draw(cdf,rng);
          else {
            let count=0;
            do {
              if(++count>20000)throw Error('Sampling limit');
              t=draw(cdf,rng);
            }while(rng()*max>=W[hist.code(t)]);
          }
          const code=hist.code(t);
          let form=supplied?{raw:supplied,pre:'',post:''}:spell(t,role,last,random(slotSeed^0x124ad9e));
          if(opts.bare&&!supplied)form={raw:t.c,pre:'',post:''};
          hist.add(t);prev=form.raw;k++;
          line.push(opts.trace?{...t,...form,code,unseen,supplied:!!supplied,role,mult:W[code]}:prev);
        }
        out.push(line);
      }
      return out;
    }
    return {run,bank,forms};
  }
  return {make,units,strip,token,final,random,memory,multipliers};
})();
if(typeof module!=='undefined')module.exports=LineModel;
