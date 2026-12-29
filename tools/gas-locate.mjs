// All lookups use the approved time grid embedded in the offline player.
export function position(playback,t) {
  const i=Math.max(0,playback.findLastIndex(p=>p.start<=t+.0005))
  const p=playback[i]
  const part=Math.max(0,p.sections.findLastIndex(a=>a<=t+.0005))
  const shot=Math.max(0,p.shots.findLastIndex(b=>b.start<=t+.0005))
  const r=p.shots[shot]
  const line=Math.max(0,r.cues.findLastIndex(c=>r.start+c[0]<=t+.0005))
  return {i,part,shot,line}
}
// Keep the lookup grammar local and non-persistent. A paper cue, a player
// clock or a copied SRT interval should all open the same original line.
export function locate(playback,q,lines) {
  const shot=/^(\d{1,3})\s*\/\s*(\d{1,3})\s*\/\s*(\d{1,3})$/.exec(q)
  if(shot) return lines.filter(x=>Number(playback[x.i].number)===+shot[1]&&x.j+1===+shot[2]&&x.k+1===+shot[3])
  const stamp=q.split(/\s*-->\s*/,1)[0]
  const parsed=/^(?:(?:第\s*|ep)?(\d{1,3})(?:\s*集\s*|\s+))?(\d+):(?:(\d\d):)?(\d\d?)(?:[.,](\d{1,3}))?$/.exec(stamp)
  if(!parsed) return /^[\d:.,\s]+$/.test(stamp)&&stamp.includes(':')?[]:null
  const [,episode,top,minutes,seconds,millis='']=parsed
  if(+seconds>=60 || (minutes && (+minutes>=60 || seconds.length!==2)))return []
  const scope=episode?playback.find(p=>Number(p.number)===+episode):null
  if(episode&&!scope)return []
  const offset=(minutes ? +top*3600 + +minutes*60 : +top*60) + (+seconds) + Number(millis.padEnd(3,'0'))/1000
  const target=(scope?.start||0)+offset
  if(target>=(scope?.end??playback.at(-1).end)-.0005)return []
  const {i,shot:j,line:k}=position(playback,target)
  return lines.filter(x=>x.i===i&&x.j===j&&x.k===k)
}
const words=(s)=>s.normalize('NFKC').toLowerCase().replace(/[\p{P}\s]/gu,'')
// A single written measurement can be searched just as it appears in a figure.
// Use literal readings only. In particular, "35" must not find "135", and a
// negative sign, a decimal point or an SI prefix must not disappear in cleanup.
const digits='零一二三四五六七八九'
const measure=new Map([
  ['°c',['摄氏度','度']],['°',['度']],['k',['开尔文']],['g',['克']],
  ['kg',['千克','公斤']],['ml',['毫升']],['l',['升']],['mol',['摩尔']],
  ['s',['秒']],['j',['焦耳','焦']],['zj',['仄焦耳','仄焦']],
  ['kj',['千焦耳','千焦']],['kcal',['大卡','千卡']],['w',['瓦特','瓦']],
  ['kw',['千瓦']],['pa',['帕斯卡','帕']],['kpa',['千帕']],
])
function integer(n) {
  if(n===0)return digits[0]
  let out='', gap=false
  for(let p=3;p>=0;p--){
    const d=Math.floor(n/10**p)%10
    if(!d){if(out)gap=true;continue}
    if(gap)out+='零'
    if(!(d===1&&p===1&&!out))out+=digits[d]
    out+=['','十','百','千'][p]
    gap=false
  }
  return out
}
function quantity(q) {
  const bits=/^([+正负−-]?)(\d{1,4})(?:\.(\d{1,8}))?([a-z°%\p{Script=Han}]*)(?:\/(kg|mol|k|s))?$/u.exec(
    q.normalize('NFKC').toLowerCase().replace(/\s/g,''))
  if(!bits)return null
  const [,sign,whole,fraction='',unit,by]=bits
  if(by&&!measure.has(unit))return null
  const percent=unit==='%'
  const options=measure.get(unit)??(percent||!unit ? [''] : [unit])
  if(!percent && unit && !measure.has(unit) && !/^\p{Script=Han}+$/u.test(unit))return null
  const prefix=(sign?('+正'.includes(sign)?'正':'负'):'')+(percent?'百分之':'')
  const main=integer(Number(whole))
  const body=prefix+main+(fraction?'点'+Array.from(fraction,d=>digits[d]).join(''):'')
  const choices=[body,body.replace(/二(?=百|千)|^二$/g,'两')]
  if(main==='二'&&!fraction)choices.push(prefix+'两')
  // Ordinal "二" and quantity "两" are both commonplace in the voice track.
  if(unit&&!percent&&main==='零'&&fraction==='5')choices.push(prefix+'半')
  const readings=[]
  for(const value of new Set(choices)){
    for(const u of options){
      if(!by)readings.push(value+u)
      else for(const denom of measure.get(by)){
        readings.push('每'+denom+value+u,value+u+'每'+denom)
      }
    }
  }
  return {readings,unit,sign}
}
function spokenAt(phrase,previous,limit,{readings,unit,sign}) {
  for(const reading of readings){
    for(let at=phrase.indexOf(reading);at>=0&&at<limit;at=phrase.indexOf(reading,at+1)){
      const before=at?phrase[at-1]:previous
      if(!sign&&/[零一二两三四五六七八九十百千万亿点负]/.test(before))continue
      const tail=phrase.slice(at+reading.length)
      if((!unit||unit==='%')&&/^(?:[零一二两三四五六七八九十百万亿点]|千(?![克焦卡帕瓦米]))/.test(tail))continue
      return true
    }
  }
  return false
}

export function matchWords(q, lines) {
  const term=words(q)
  if(!term)return []
  const number=quantity(q)
  const reach=number?Math.max(...number.readings.map(s=>s.length))+2:term.length
  const spoken=lines.map(x=>words(x.text))
  const captions=lines.filter((x,n)=>{
    if(!number&&words(x.title).includes(term))return true
    // Also match a phrase spanning two or more captions within one episode.
    const first=spoken[n]
    if(!first)return false
    let phrase=first
    for(let k=n+1;k<lines.length && lines[k].i===x.i && phrase.length<first.length+reach-1;k++)
      phrase+=spoken[k]
    if(number) {
      const previous=lines[n-1]?.i===x.i?spoken[n-1].slice(-1):''
      return spokenAt(phrase,previous,first.length,number)
    }
    const at=phrase.indexOf(term)
    return at>=0 && at<first.length
  })
  if(!number||captions.length)return captions
  return lines.filter(x=>{
    const title=words(x.title)
    return !x.k && spokenAt(title,'',title.length,number)
  })
}
