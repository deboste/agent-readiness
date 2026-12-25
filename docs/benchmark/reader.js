// Reader from Atlas Agent Readiness 0.26.0, with the shared catalogue loaded separately.

(function(){
var D=JSON.parse(document.getElementById('data').textContent);
D.render_version="0.26.0";
D.model=atlasCatalogue.model;
D.guides=atlasCatalogue.guides;
D.t=Object.assign({},atlasCatalogue.t,{"next_verify_note": "Unverified checks earn no points. Confirm any outstanding prerequisites before counting this level."});
D.criteria=D.criteria.map(c=>Object.assign({},atlasCatalogue.fields[c.id],c));
var app=document.getElementById('app');
if(!D){app.textContent='No data.';return;}
function searchText(s){return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');}
function cap(x){x=String(x||'');return x.charAt(0).toUpperCase()+x.slice(1);}
var t=D.t,d=D.d,S=D.model.statuses,L=D.level,FR=d.lang==='fr',kind=D.report_kind,printing=location.hash==='#print';
// French typography: a no-break space before % : ; ? !
function e(s){s=String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});return FR?s.replace(/ ([%:;?!])/g,' $1'):s;}
function pct(x){return x==null?(FR?'n. d.':'n/a'):Math.round(x*100)+(FR?' %':'%');}
function code(s){return e(s).replace(/`([^`]+)`/g,'<code>$1</code>');}
function fmt(s,o){return String(s).replace(/\{(\w+)\}/g,function(_,k){return o[k];});}
function mark(s){return '<span class="m '+s+'" aria-hidden="true"></span>';}
function stat(s,x){
  var label=mark(s)+e(S[s]);
  return '<span class="st">'+(x?'<span class="state">'+label+'</span><span class="share">'+e(x)+'</span>':label)+'</span>';
}
function bar(x,on,thr){return '<span class="bar'+(on?' on':'')+(thr?' thr':'')+'" style="--v:'+(x==null?0:Math.round(x*100))+'%"></span>';}
var CHV='<span class="chv" aria-hidden="true"></span>';
var pn={},title={};D.pillars.forEach(function(p){pn[p.id]=p.name;});D.criteria.forEach(function(c){title[c.id]=c.title;});
var HI=d.history||[],h=[];
function sec(id,label){return '<section id="'+id+'" aria-labelledby="'+id+'-h"><h2 id="'+id+'-h">'+e(label)+'</h2>';}
function jump(attr,value,label){
  return '<button type="button" class="jump" data-'+attr+'="'+e(value)+'">'+e(label)+'</button>';
}
function criterionLinks(ids){
  var list=ids.split(', ');
  return list.map(function(id){
    return kind==='summary'||!title[id]?'<code>'+e(id)+'</code>':jump('criterion',id,list.length>1?title[id]:tr('Voir le détail','View details'));
  }).join(' ');
}
function tag(label){return '<span class="tag">'+e(label)+'</span>';}
function act(a){
  var role=a.role&&a.role!=='extra'?'<p class="muted">'+e(t[a.role])+'</p>':'';
  return '<li><div class="ab">'+role+'<h3>'+e(a.title)+'</h3><p>'+code(a.tip||D.tips[a.id]||a.hint)+'</p><p class="id">'+criterionLinks(a.id)+' '+tag(pn[a.pillar]||a.pillar)+'</p></div>'+
         '<div class="aa"><b>'+e(cap(t['mode_'+(a.work||a.mode)]))+'</b></div></li>';
}
var step=D.path[0],nx=d.next,brief=kind==='summary',shown=L.state==='unknown'?'?':L.achieved;
function tr(fr,en){return FR?fr:en;}
var symbols={
  questions:'M21 11a8 8 0 0 1-8 8H8l-5 3 1.3-6A8.5 8.5 0 1 1 21 11ZM9.5 8.5a2.5 2.5 0 1 1 3.8 2.1c-.9.5-1.3 1-1.3 1.9M12 15.5h.01',
  receipts:'M5 3h10l4 4v14H5zM14 3v5h5M9 14l2 2 4-5',
  print:'M6 8V3h12v5M6 17H3V9h18v8h-3M6 14h12v7H6zM17 11.5h1',
  moon:'M21 13A9 9 0 1 1 11 3a7 7 0 0 0 10 10Z',sun:'M17 12a5 5 0 1 1-10 0 5 5 0 0 1 10 0ZM12 1v2m0 18v2M1 12h2m18 0h2M4 4l1.5 1.5m13 13L20 20M20 4l-1.5 1.5m-13 13L4 20',
  arrow:'M4 12h16m-7-7 7 7-7 7',close:'M5 5l14 14M19 5 5 19',
  chev:'m9 5 7 7-7 7',down:'m5 9 7 7 7-7',up:'M12 20V4m-7 7 7-7 7 7',
  risk:'M12 2 3 6v5c0 6 6 10 9 11 3-1 9-5 9-11V6Z M12 7v5m0 4h.01',
  autonomy:'M14 2 4 14h7l-1 8 10-12h-7z',
  info:'M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0ZM12 11v6m0-10h.01',
  branch:'M6 3v12m3 3a3 3 0 1 1-6 0 3 3 0 0 1 6 0ZM20 6a3 3 0 1 1-6 0 3 3 0 0 1 6 0ZM17 9c0 5-11 0-11 6',
  search:'M18 10.5a7.5 7.5 0 1 1-15 0 7.5 7.5 0 0 1 15 0ZM16 16l5 5',
  scale:'M3 19V9h5v10zm7 0V5h5v14zm7 0V2h5v17z',more:'M3 6h18M3 12h18M3 18h18',
  repo:'M5 19V5q0-2 2-2h12v14H7a2 2 0 0 0 0 4h12v-4M9 7h6'};
function svg(id){return '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="'+symbols[id]+'"/></svg>';}
function tool(id,label,i){return '<button type="button" class="tool" id="'+id+'" title="'+e(label)+'" aria-label="'+e(label)+'">'+svg(i)+'</button>';}
function stamp(){return '<svg class="stamp" aria-hidden="true" viewBox="0 0 34 32">'+[0,1,2,3,4].map(function(i){return '<rect x="'+(i*7)+'" y="'+(23-i*5.5)+'" width="5" height="'+(8+i*5.5)+'" rx="1" fill="currentColor" opacity="'+(shown==='?'||i>=shown?'.42':'1')+'"/>';}).join('')+'</svg>';}
function stampDate(iso){return /^\d{4}-\d{2}-\d{2}/.test(iso||'')?new Date(iso.slice(0,10)+'T12:00Z').toLocaleDateString(d.lang,{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'}):'';}
function drawing(){
  var art='<svg class="steps" viewBox="0 0 500 314" aria-hidden="true"><defs><pattern id="hatch" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(32)"><path d="M0 0V5" stroke="currentColor" stroke-width="1.2"/></pattern><pattern id="dots" width="10" height="10" patternUnits="userSpaceOnUse"><circle r=".78" cx="3" cy="3" fill="currentColor"/></pattern></defs><rect x="2" y="2" width="496" height="310" fill="url(#dots)" opacity=".26"/>';
  art+='<g class="guides"><path d="M6 233 458 7M3 188 230 301M19 141 337 300M156 302 492 134M293 9 497 111M103 35V253M406 18V245"/><path class="cross" d="M98 67h10m-5-5v10M401 193h10m-5-5v10M58 177h10m-5-5v10M463 107h10m-5-5v10"/></g>';
  for(var i=4;i>=0;i--){
    var dx=54+i*57,dy=215-i*45,ht=24+i*17,on=shown!=='?'&&i<shown;
    art+='<g class="block '+(on?'built':'planned')+'" transform="translate('+dx+' '+dy+')"><path class="front" d="M0 0l108 54v'+ht+'L0 '+ht+'Z"/><path class="side" d="M108 54l57-28.5v'+ht+'l-57 28.5Z"/><path class="top" d="M0 0l57-28.5 108 54-57 28.5Z"/>';
    if(!on)art+='<path class="hatching" d="M0 0l108 54v'+ht+'L0 '+ht+'Z"/>';
    art+='<text x="0" y="0" text-anchor="middle" transform="matrix(1 -.5 0 1 136 58)">'+(i+1)+'</text></g>';
  }
  return art+'</svg>';
}
var nextTitle=tr('Plan d’action','Action plan'),overview=tr('Synthèse','Overview'),detailsLabel=tr('Détails de l’évaluation','Assessment details');
var brand='<a class="brand" href="https://github.com/deboste/agent-readiness" target="_blank" rel="noopener noreferrer">'+stamp()+'Atlas Agent Readiness</a>';
h.push('<header><div class="mast">'+brand+'<span class="sep">/</span><h1>'+svg('repo')+e(D.repo.name)+'</h1><div class="utilities">'+(D.repo.branch?'<span class="branch">'+svg('branch')+e(D.repo.branch)+'</span>':'')+'<span class="date">'+e(stampDate(D.generated))+'</span>'+tool('info',detailsLabel,'info')+tool('theme',tr('Changer de thème','Switch theme'),'moon')+tool('print',t.print_long,'print')+'</div></div></header><nav aria-label="'+e(t.on_page)+'"></nav>');
var pages=[['overview',overview],['next',nextTitle],['criteria',tr('Critères','Criteria')],['since',tr('Évolution','History')],['method',t.method]];
function statLink(id,label){return '<a class="text-link" href="#'+id+'">'+e(label)+svg('arrow')+'</a>';}
document.documentElement.style.setProperty('--thr',Math.round(D.threshold*100)+'%');
var stage=tr('Niveau','Level')+' '+shown+' '+t.of5;
h.push('<article id="overview" class="page"><div class="hero"><div class="verdict"><div class="eyebrow level">'+e(stage)+'</div><h2>'+e(L.name)+'</h2><p class="summary">'+e(d.summary||d.verdict)+'</p>');
if(d.provisional)h.push('<p class="note">'+e(d.provisional)+'</p>');
h.push('<div class="hero-links"><button id="levels" class="text-link">'+tr('Comprendre les niveaux','How levels work')+svg('arrow')+'</button>'+statLink('pillars',tr('Voir le profil','View profile'))+'</div></div><div class="drawing">'+drawing()+'</div></div>');
h.push('<div id="level-content" class="sheet-content"><h2>'+e(t.all_levels)+'</h2><ol class="ladder">');
D.levels.forEach(function(l){var state=l.reached?t.lv_reached:t.lv_not;if(l.provisional)state+=', '+t.lv_provisional;
 h.push('<li class="'+(l.reached?'on':'')+'"><strong>'+l.level+'</strong><div><h3>'+e(l.name)+'</h3><p>'+e(cap(state))+' · '+e(fmt(t.n_criteria,{k:l.criteria}))+'</p>'+bar(l.rate,l.reached,true)+'<p>'+e((d.sources||{})[l.level])+'</p></div><b>'+pct(l.rate)+'</b></li>');});
var gapNotes='<ul class="gap-notes">'+d.gap_notes.map(function(text){return '<li>'+e(text)+'</li>';}).join('')+'</ul>';
h.push('</ol><p>'+e(d.threshold_note)+'</p>'+gapNotes+'</div>');
function reading(a){
 var valid=!brief&&!!title[a.id],risk=a.reason==='risk'||a.id===d.risk_id;
 var text=a.impact||(a.id===d.risk_id?d.risk:a.tip||D.tips[a.id]||a.hint);
 // Keep long procedures intact in the plan. Use the actual question here, never a clipped instruction.
 if(!a.impact&&valid&&text&&text.length>160){
  var row=D.criteria.find(function(c){return c.id===a.id;});
  if(row.question)text=row.question;
 }
 var body='<span class="signal '+(risk?'risk':'')+'">'+svg(risk?'risk':'autonomy')+'</span><span class="text"><strong>'+e(a.impact&&t[a.reason]?t[a.reason]:a.title)+'</strong><span>'+code(text)+'</span></span>';
 return valid?'<button class="reading jump" data-criterion="'+e(a.id)+'">'+body+svg('chev')+'</button>':'<div class="reading">'+body+'</div>';
}
var checks=d.check_lines||[],actions=nx&&nx.actions||[];
var topLevel=shown===5&&D.levels.find(function(l){return l.level===5&&l.rate!=null;});
var hasPlan=nx||d.choices.length||d.priorities.length||d.rest.length;
var planLink='<a class="primary" href="#next">'+tr('Voir le plan d’action','View action plan')+svg('arrow')+'</a>';
function highlights(){
 // Keep the assessor's priorities first. Fill free slots from the existing plan without assigning new priorities.
 var list=d.priorities.slice(0,2),seen=new Set(list.map(function(a){return a.id;}));
 function add(a){
  if(!a||list.length===2||a.counted===false)return;
  var ids=a.id.split(', ');
  if(ids.some(function(id){return seen.has(id);}))return;
  ids.forEach(function(id){seen.add(id);});
  list.push(a);
 }
 if(d.risk_id)add((D.actions||[]).find(function(a){return a.id===d.risk_id;}));
 actions.forEach(add);
 if(topLevel)(D.actions||[]).filter(function(a){return a.level===5;}).forEach(add);
 d.rest.forEach(function(group){group.actions.forEach(add);});
 return list;
}
var leaders=highlights();
h.push('<div class="decision"><div class="attention"><h2>'+tr('Avant de déléguer','Before delegating')+'</h2>');
(D.warnings||[]).forEach(function(line){h.push('<p class="note">'+e(line)+'</p>');});
if(d.risk&&!leaders.some(function(a){return d.risk_id?a.id===d.risk_id:a.reason==='risk';}))h.push('<p class="note">'+e(d.risk)+'</p>');
if(leaders.length)h.push(leaders.map(reading).join(''));
else h.push('<p class="lead">'+e(d.proof||d.rate_line)+'</p><p>'+checks.map(e).join('<br>')+'</p>');
h.push('</div><div class="goal">');
if(step&&step.rate!=null){
 var missing=String(step.missing_points).replace('.',FR?',':'.')+' '+(step.missing_points<=1?t.pts1:t.pts);
 h.push('<h2>'+tr('Prochain niveau','Next level')+'</h2><div class="target"><h3>'+e(step.level)+' · '+e(step.name)+'</h3><b>'+pct(step.rate)+'</b></div>'+bar(step.rate,true,true));
 h.push('<div class="scale"><span>'+e(step.missing_points?(FR?'Il manque '+missing:missing+' needed'):(FR?'Seuil atteint':'Threshold met'))+'</span><span>'+e(t.threshold_label)+' '+pct(D.threshold)+'</span></div>');
 var required=actions.filter(function(a){return a.role==='required';});
 if(!brief&&d.gate&&required.length&&!(step.pending||[]).length&&step.required&&step.required.length===required.length&&required.every(function(a){return step.required.indexOf(a.id)!==-1&&title[a.id];})){
  h.push('<div class="required"><strong>'+e(t.required)+'</strong>'+required.map(function(a){return '<button class="jump" data-criterion="'+e(a.id)+'">'+e(a.title)+svg('chev')+'</button>';}).join('')+'</div>');
 }else if(d.gate)h.push('<p class="gate">'+e(d.gate)+'</p>');
 if(nx)h.push(planLink);
 else if(!brief)h.push(jump('level',step.level,tr('Voir les écarts','See gaps')));
}else if(topLevel){
 var points=Number(topLevel.points).toLocaleString(d.lang,{maximumFractionDigits:2});
 h.push('<h2>'+tr('Consolider le niveau 5','Maintain level 5')+'</h2><div class="target"><h3>'+tr('Critères du niveau 5','Level 5 criteria')+'</h3><b>'+pct(topLevel.rate)+'</b></div>'+bar(topLevel.rate,true,true));
 h.push('<div class="scale"><span>'+e(points+' / '+topLevel.max+' '+t.pts)+'</span><span>'+e(t.threshold_label)+' '+pct(D.threshold)+'</span></div>');
 h.push(hasPlan?planLink:statLink('method',t.method));
}else{
 h.push('<h2>'+e(t.levels)+'</h2>'+gapNotes);
 h.push(hasPlan?planLink:statLink('method',t.method));
}
h.push('</div></div>');
var keys=['pass','partial','fail','unknown','na'].filter(function(k){return D.pillars.some(function(p){return p.counts[k];});});
var axes={env:tr('Environnement','Environment'),loop:tr('Boucle locale','Local loop'),tests:'Tests',
 quality:tr('Qualité','Quality'),sec:tr('Sécurité','Security'),ci:'CI/CD',ctx:tr('Contexte','Context'),
 obs:tr('Observabilité','Observability'),gov:tr('Revue','Review'),tasks:tr('Tâches','Tasks'),product:tr('Production','Production')};
function radar(pillars){
  var rows=Object.keys(axes).map(function(id){return pillars.find(function(p){return p.id===id;})||{id:id,rate:null};});
  function point(i,r){var a=i*2*Math.PI/rows.length;return [+(r*Math.sin(a)).toFixed(2),+(-r*Math.cos(a)).toFixed(2)];}
  function ring(radius){return rows.map(function(p,i){return point(i,radius).join(',');}).join(' ');}
  function unverified(p){return p.counts&&p.counts.unknown&&p.counts.unknown===p.criteria-p.counts.na;}
  var dots=rows.map(function(p,i){return p.rate==null||unverified(p)?null:point(i,150*p.rate);});
  var plot='<svg class="radar" viewBox="-255 -215 510 430" aria-hidden="true">';
  [1,.75,.5,.25].forEach(function(n){plot+='<polygon class="mesh" points="'+ring(150*n)+'"/>';});
  rows.forEach(function(p,i){plot+='<path class="spoke" d="M0 0L'+point(i,150).join(' ')+'"/>';});
  if(dots.every(Boolean)){
    plot+='<polygon class="shape" points="'+dots.join(' ')+'"/>';
  }else{
    dots.forEach(function(dot,i){
      var next=dots[(i+1)%dots.length];
      if(dot&&next)plot+='<path class="shape" d="M'+dot.join(' ')+'L'+next.join(' ')+'"/>';
    });
  }
  rows.forEach(function(p,i){
    var dot=dots[i],label=point(i,184);
    var x=label[0],y=label[1];
    // Keep multi-word labels clear of the lower diagonal grid lines.
    if(y>90&&Math.abs(x)>110){x=Math.sign(x)*173;y+=9;}
    if(y<0&&Math.abs(x)>140)x=Math.sign(x)*187;
    plot+='<g data-spoke="'+e(p.id)+'">';
    if(dot)plot+='<circle cx="'+dot[0]+'" cy="'+dot[1]+'" r="5"/>';
    plot+='<text x="'+x+'" y="'+(y-3)+'">'+e(axes[p.id])+'</text><text class="value" x="'+x+'" y="'+(y+17)+'">'+(unverified(p)?'?':pct(p.rate))+'</text></g>';
  });
  return plot+'</svg>';
}
function rank(p){
  var count=p.criteria-p.counts.na;
  var onlyUnknown=count&&count===p.counts.unknown;
  var denominator=count+' '+tr(count===1?'applicable':'applicables','applicable')+' · '+p.counts.unknown+' '+tr('à vérifier','unverified');
  var line='<span>'+e(p.name)+'<br><small>'+e(denominator)+'</small></span>'+bar(onlyUnknown?null:p.rate,true,false)+'<b>'+(onlyUnknown?'?':pct(p.rate))+'</b>';
  return brief?'<div class="rank">'+line+'</div>':'<button class="rank jump" data-pillar="'+e(p.id)+'">'+line+svg('chev')+'</button>';
}
var ranked=D.pillars.slice().sort(function(a,b){return (b.rate==null?-1:b.rate)-(a.rate==null?-1:a.rate);});
h.push(sec('pillars',tr('Profil du dépôt','Repository profile'))+'<p class="caption">'+e(d.rate_line)+'</p>');
h.push('<div class="profile">'+radar(D.pillars)+'<div class="ranks">'+ranked.map(rank).join('')+'</div></div>');
h.push('<details class="distribution"><summary>'+CHV+tr('Répartition des critères par statut','Criteria by status')+'</summary>');
h.push('<div class="legend">'+keys.map(function(k){return stat(k);}).join('')+'</div><div class="traits">');
D.pillars.forEach(function(p){var line='<span class="label">'+e(p.name)+'</span><span class="segments" aria-hidden="true">'+keys.map(function(k){return p.counts[k]?'<i class="'+k+'" style="--n:'+p.counts[k]+'"></i>':'';}).join('')+'</span><b>'+pct(p.rate)+'</b><span class="numbers">'+keys.map(function(k){return '<span title="'+e(S[k])+'">'+mark(k)+'<span class="sr">'+e(S[k])+': </span>'+(p.counts[k]||0)+'</span>';}).join('')+'</span>';
 h.push(brief?'<div class="trait">'+line+'</div>':'<button class="trait jump" data-pillar="'+e(p.id)+'">'+line+svg('chev')+'</button>');});
h.push('</div></details></section>');
if(D.components&&D.components.length){
 var states=['pass','partial','fail','unknown','na'];
 var labels=tr(['Validés','Partiels','Échecs','À vérifier','Sans objet'],['Passed','Partial','Failed','Unverified','N/A']);
 var coverage=new Map();
 h.push('<section id="components" aria-labelledby="components-h"><h2 id="components-h">'+tr('Composants','Components')+' <span class="tag">'+D.components.length+'</span></h2>');
 h.push('<p class="caption">'+tr('Le niveau s’applique à l’ensemble de l’application.','The level applies to the whole application.')+'</p>');
 h.push('<div class="part-grid part-head" aria-hidden="true"><span>'+tr('Composant','Component')+'</span>'+states.map(function(s,i){
  return '<span>'+mark(s)+labels[i]+'</span>';
 }).join('')+'</div>');
 var printRows=[];
 var printIndex=h.push('')-1;
 D.components.forEach(function(part){
  var rows=Object.keys(part.findings);
  var counts={pass:0,partial:0,fail:0,unknown:0,na:0};
  rows.forEach(function(key){counts[part.findings[key].status]++;});
  var cells=rows.length?states.map(function(s){return '<td>'+counts[s]+'</td>';}).join(''):'<td colspan="5">'+tr('Non évalué','Not assessed')+'</td>';
  printRows.push('<tr><th scope="row">'+e(part.role)+' <code>'+e(part.id)+'</code></th>'+cells+'</tr>');
  var gaps=new Map();
  (part.gaps||[]).forEach(function(gap){
   gaps.set(gap.id,gap.coverage);
   if(!coverage.has(gap.id))coverage.set(gap.id,{kind:gap.coverage,parts:[]});
   coverage.get(gap.id).parts.push(part.id);
  });
  var path=part.path===part.id?'':part.path;
  h.push('<details class="part"><summary class="part-grid"><span class="part-name"><strong>'+e(part.role)+'</strong> <code>'+e(part.id)+'</code></span>');
  if(rows.length){
   states.forEach(function(s,i){
    h.push('<span class="part-value'+(counts[s]?'':' zero')+'">'+mark(s)+'<span class="sr">'+labels[i]+' </span>'+counts[s]+'</span>');
   });
  }else h.push('<span class="part-empty">'+tr('Non évalué','Not assessed')+'</span>');
  h.push(CHV+'</summary><div class="part-content"><p>'+e(part.reason)+'</p>');
  if(path||part.app!=='.')h.push('<p class="part-path">'+(part.app!=='.'?'Application <code>'+e(part.app)+'</code> ':'')+(path?tr('Dossier','Directory')+' <code>'+e(path)+'</code>':'')+'</p>');
  var order=['fail','partial','unknown','pass','na'];
  function priority(key){return gaps.has(key)?-1:order.indexOf(part.findings[key].status);}
  rows.sort(function(a,b){return priority(a)-priority(b);}).forEach(function(key){
   var item=part.findings[key];
   h.push('<details class="part-check"><summary>'+CHV+'<span>'+e(title[key]||key)+'</span>'+stat(item.status)+'</summary><div>');
   if(gaps.has(key))h.push('<strong>'+tr(gaps.get(key)==='surface'?'Verdict de l’application à revoir':'Limite du parcours testé',gaps.get(key)==='surface'?'Review the application verdict':'Workflow coverage gap')+'</strong>');
   h.push('<p>'+code(item.rationale)+'</p>');
   if(item.evidence)h.push('<p class="part-source">'+tr('Preuve','Evidence')+e(t.colon)+' '+code(item.evidence)+'</p>');
   h.push('</div></details>');
  });
  h.push('</div></details>');
 });
 h[printIndex]='<table class="part-print"><thead><tr><th scope="col">'+tr('Composant','Component')+'</th>'+labels.map(function(label){
  return '<th scope="col">'+label+'</th>';
 }).join('')+'</tr></thead><tbody>'+printRows.join('')+'</tbody></table>';
 coverage.forEach(function(group,key){
  var names=group.parts.map(function(id){return '<code>'+e(id)+'</code>';});
  var last=names.pop();
  var list=names.length?names.join(', ')+tr(' et ',' and ')+last:last;
  var message=group.kind==='surface'?tr('Revoir le verdict de l’application pour ','Review the application verdict for '):tr('Le test de l’application ne suffit pas à valider ','The tested workflow does not establish coverage for ');
  h.push('<div class="part-gap">'+svg('info')+'<p><strong>'+e(title[key]||key)+'</strong> '+message+list+'.</p></div>');
 });
 h.push('</section>');
}
if((D.questions&&D.questions.length)||D.delivery_rows){
 h.push('<div class="review-list">');
 if(D.questions&&D.questions.length){
  h.push('<details class="review"><summary>'+svg('questions')+tr('Questions avant de déléguer','Before you delegate')+CHV+'</summary>');
  D.questions.forEach(function(group){
   h.push('<div class="review-row"><strong>'+e(group[0])+'</strong><div>');
   group[1].forEach(function(row){
    h.push('<div class="review-answer"><span>'+e(row[0])+'</span>'+stat(row[1])+'</div>');
   });
   h.push('</div></div>');
  });
  h.push('</details>');
 }
 if(D.delivery_rows){
  var proof=D.delivery_rows;
  h.push('<details class="review"><summary>'+svg('receipts')+tr('Détail des preuves','Evidence details')+CHV+'</summary>');
  if(proof.operations.length){
   h.push('<dl class="review-ops">');
   proof.operations.forEach(function(row){h.push('<div><dt>'+e(row[0])+'</dt><dd>'+e(cap(row[1]))+'</dd></div>');});
   h.push('</dl><p class="part-source">'+tr('Ces constats ne donnent aucun droit.','Observations grant no permissions.')+'</p>');
  }
  if(proof.records.length){
   var headings=tr(['Preuve','Résultat','Application','Date','Révision'],['Evidence','Result','Application','Date','Revision']);
   h.push('<div class="review-record head" aria-hidden="true">'+headings.map(function(label){return '<span>'+label+'</span>';}).join('')+'</div>');
   proof.records.forEach(function(row){
    var fields=[e(row[1]),e(cap(row[2])),e(row[0]==='.'?D.repo.name:row[0]),'<time>'+e(row[3])+'</time>','<code>'+e(row[4])+'</code>'];
    h.push('<div class="review-record">'+fields.map(function(value,i){
     return '<span><span class="sr">'+headings[i]+e(t.colon)+' </span>'+(i?value:'<strong>'+value+'</strong>')+'</span>';
    }).join('')+'</div>');
   });
  }
  proof.comparisons.forEach(function(line){h.push('<p class="review-change">'+e(line)+'</p>');});
  h.push('</details>');
 }
 h.push('</div>');
}
if(leaders.length&&checks.length){h.push('<section class="proof"><h2>'+e(d.proof)+'</h2><dl class="checks">');
 checks.forEach(function(s){
   var pair=s.split(/\s*:\s*/),what=pair.shift();
   if(pair.length)h.push('<div><dt>'+e(what)+'</dt><dd>'+e(cap(pair.join(': ')))+'</dd></div>');
 });
 h.push('</dl>');
 checks.forEach(function(s){if(!s.includes(':'))h.push('<p class="footnote">'+e(s)+'</p>');});
 h.push('</section>');
}
if(D.apps.length>1){
  h.push(sec('apps',t.apps)+'<div class="app-compare">');
  D.apps.forEach(function(a){
    var stack=[a.kind].concat(a.frameworks||[],a.languages||[]).filter(Boolean).join(' · ');
    var level=a.level==null?t.not_scored:t.level+' '+(a.state==='unknown'?'?':a.level)+' · '+a.level_name;
    h.push('<div class="app-score"><div><strong>'+e(a.path)+'</strong><small>'+e(stack)+'</small></div><span>'+e(level)+'</span>'+
      (a.level==null?'':bar(a.rate,true,false)+'<b>'+pct(a.rate)+'</b>')+'</div>');
  });
  h.push('</div></section>');
}

h.push('</article>');
var canSimulate=hasPlan&&!printing&&D.simulation&&D.simulation.length;
var simulateLabel=tr('Simuler des corrections','Simulate fixes');
if(hasPlan)h.push('<article class="page" id="next"><div class="plan-title"><h2>'+nextTitle+'</h2>'+
  (canSimulate?'<button id="simulate" class="text-link" aria-haspopup="dialog">'+svg('scale')+simulateLabel+'</button>':'')+'</div>');
if(nx){
  h.push('<div id="steps">');
  h.push('<div class="progression">');
  D.levels.forEach(function(l){
    h.push('<div class="'+(l.level===nx.level?'goal-step':'')+'"><small>'+e(t.level)+' '+e(l.level)+'</small><b>'+pct(l.rate)+'</b>'+bar(l.rate,l.reached,true)+
      '<small class="level-name">'+e(l.name)+' · '+e(l.reached?t.lv_reached:t.lv_not)+(l.provisional?', '+e(t.lv_provisional):'')+'</small></div>');
  });
  h.push('</div><p class="caption">'+e(d.threshold_note)+'</p>');
  if(step.check_ci_first){
    var first=FR?'Vérifier la CI en priorité':'Check CI first';
    h.push('<p class="context note">'+(kind==='summary'?'<b>'+first+'</b>':jump('criterion','ci-on-push',first+' →'))+
      (FR?' Les 20 dernières intégrations peuvent suffire à confirmer les contrôles requis.':' The last 20 merged changes may show that the required checks passed.')+'</p>');
  }
  h.push('<div class="plan-lead"><h3>'+tr('Niveau ', 'Level ')+nx.level+' · '+e(nx.name)+'</h3>'+(!brief&&step?jump('level',step.level,tr('Voir les écarts','View gaps')+' →'):'')+'</div>');
  if(!nx.actions.length||step.reachable===false)h.push('<p class="lead">'+e(nx.intro)+'</p>');
  else h.push('<details class="assumption"><summary>'+CHV+tr('Scénario proposé : ', 'Suggested path: ')+nx.actions.length+(nx.actions.length===1?' action':' actions')+'</summary>'+
    (nx.actions.some(function(a){return a.role==='threshold';})?'<p>'+e(t.options)+'</p>':'')+'<p>'+e(t.plan_limit)+'</p></details>');
  if(nx.actions.length)h.push('<ol class="acts">'+nx.actions.map(act).join('')+'</ol>');
  function remaining(heading,rows,note,anchor){
    return '<div class="remaining"'+(anchor?' id="to-verify"':'')+'><h3>'+e(heading)+'</h3><p>'+e(note)+'</p><ul>'+rows.map(function(v){
      var label=brief||!title[v.id]?e(v.title):jump('criterion',v.id,v.title);
      return '<li>'+label+(v.needs?tag(cap(v.needs)):'')+'</li>';
    }).join('')+'</ul></div>';
  }
  if(nx.verify.length)h.push(remaining(nx.verify_title,nx.verify,t.next_verify_note,true));
  if(nx.still&&nx.still.length&&nx.actions.length)h.push(remaining(nx.still_title,nx.still,nx.still_note));
  h.push('</div>');
}

if(d.choices.length){
  h.push(sec('choices',t.choices),'<p class="lead">'+e(t.hypothesis)+'</p>');
  d.choices.forEach(function(a){
    var result='<span class="outcome"><b>'+e(a.outcome)+'</b>'+a.changes.map(function(change){return '<small>'+e(change)+'</small>';}).join('')+'</span>';
    var items=a.items.map(function(item){return '<li>'+code(item)+'</li>';}).join('');
    h.push('<details class="scenario"'+(printing?' open':'')+'><summary>'+CHV+'<span class="scenario-name">'+e(a.name)+'</span>'+result+'</summary><ol>'+items+'</ol></details>');
  });
  h.push('</section>');
}
if(d.priorities.length){
  h.push(sec('priorities',t.priorities),'<p class="lead">'+e(t.priorities_note)+'</p><ul class="acts plain">');
  d.priorities.forEach(function(a){
    var label=kind==='summary'?e(a.title):jump('criterion',a.id,a.title);
    h.push('<li><div class="ab"><h3>'+label+'</h3><p>'+code(a.impact)+'</p><p class="recommendation"><strong>'+e(a.work==='investigate'?t.read_first:t.fix)+'</strong>'+code(a.hint)+'</p></div><div class="aa"><b>'+e(t[a.reason])+'</b>'+e(t['mode_'+a.work])+'</div></li>');
  });
  h.push('</ul><p class="verify">'+e(t.ask)+'</p></section>');
}else if(nx)h.push('<p class="verify">'+e(t.ask)+'</p>');
if(kind!=='summary'&&d.rest.length){
  var standalone=!nx&&!d.priorities.length&&!d.choices.length;
  var featured=new Set(leaders.map(function(a){return a.id;}));
  function highlighted(group){return group.actions.some(function(a){return featured.has(a.id);});}
  var hasFeatured=d.rest.some(highlighted);
  h.push(standalone?sec('plan',tr('Actions par niveau','Actions by level')):sec('plan',t.rest_plan)+'<p class="lead">'+e(t.rest_intro)+'</p>');
  d.rest.forEach(function(g,i){
    var open=printing||(!nx&&(hasFeatured?highlighted(g):i===0));
    h.push('<details class="grp"'+(open?' open':'')+'><summary>'+CHV+'<span>'+e(g.title)+'</span><span class="cnt">'+e(g.count)+'</span></summary><ul class="acts plain">'+g.actions.map(act).join('')+'</ul></details>');});
  if(!nx&&!d.priorities.length)h.push('<p class="verify">'+e(t.ask)+'</p>');
  h.push('</section>');
}

if(hasPlan)h.push('</article>');
function trend(H,W){
  var Ht=190,l=48,r=54,tp=16,b=28,n=H.length;
  function x(i){return l+(W-l-r)*i/(n-1);}
  function y(v){return tp+(Ht-tp-b)*(1-v);}
  var s='<svg viewBox="0 0 '+W+' '+Ht+'" role="img" aria-label="'+e(t.trend_title)+'">';
  [0,.5,1].forEach(function(g){s+='<line class="g" x1="'+l+'" x2="'+(W-r)+'" y1="'+y(g)+'" y2="'+y(g)+'"/><text class="ax" x="'+(l-8)+'" y="'+(y(g)+4)+'" text-anchor="end">'+pct(g)+'</text>';});
  s+='<line class="ch hide" y1="'+tp+'" y2="'+(Ht-b)+'"/><polyline class="ln" points="'+H.map(function(p,i){return x(i).toFixed(1)+','+y(p.rate).toFixed(1);}).join(' ')+'"/>';
  H.forEach(function(p,i){s+='<circle class="pt" tabindex="0" aria-label="'+e((p.generated||'').slice(0,10)+', '+pct(p.rate))+'" cx="'+x(i).toFixed(1)+'" cy="'+y(p.rate).toFixed(1)+'" r="'+(i===n-1?5:4)+'"/>';});
  s+='<text class="lab" x="'+(x(n-1)+10)+'" y="'+(y(H[n-1].rate)+4)+'">'+pct(H[n-1].rate)+'</text>';
  s+='<text class="ax" x="'+l+'" y="'+(Ht-8)+'">'+e((H[0].generated||'').slice(0,10))+'</text><text class="ax" x="'+(W-r)+'" y="'+(Ht-8)+'" text-anchor="end">'+e((H[n-1].generated||'').slice(0,10))+'</text>';
  return s+'</svg>';
}
var sc=d.since;
if(sc||HI.length>1){
  h.push('<article class="page" id="since"><h2>'+e(sc?sc.title:t.trend)+'</h2>');
  if(sc){
    h.push('<p>'+e(sc.line)+'</p>');
    [sc.rules_changed,sc.assessor_changed].forEach(function(w){if(w)h.push('<p class="note">'+e(w)+'</p>');});
    var ids=function(a){return a.length?'<ul>'+a.map(function(i){return '<li>'+(title[i]?jump('criterion',i,title[i]):e(i))+'</li>';}).join('')+'</ul>':'<p class="muted">'+e(t.none_list)+'</p>';};
    h.push('<div class="cols"><div><h3>'+e(t.improved)+'</h3>'+ids(sc.improved)+'</div><div><h3>'+e(t.regressed)+'</h3>'+ids(sc.regressed)+'</div>');
    if(sc.pillars.length)h.push('<div><h3>'+e(t.pillar_moves)+'</h3><ul>'+sc.pillars.map(function(p){return '<li>'+e(p)+'</li>';}).join('')+'</ul></div>');
    h.push('</div>');
  }
  if(HI.length>1){
    h.push('<figure class="trend"><figcaption>'+e(t.trend_title)+'</figcaption><div class="tr-wrap">'+trend(HI,640)+
      '<div class="tip hide" role="status"></div></div></figure><details class="vals"'+(printing?' open':'')+'><summary>'+CHV+e(t.values)+'</summary><div class="tw"><table><thead><tr><th>'+e(t.date)+'</th><th>'+e(t.commit)+'</th><th class="num">'+e(t.level)+'</th><th class="num">'+e(t.rate_short)+'</th><th class="num">'+e(t.version)+'</th></tr></thead><tbody>');
    HI.slice(-10).forEach(function(x){h.push('<tr><td>'+e((x.generated||'').slice(0,10))+'</td><td>'+(x.commit?'<code>'+e(x.commit.slice(0,10))+'</code>':'')+'</td><td class="num">'+e(x.level==null?'?':x.level)+'</td><td class="num">'+pct(x.rate)+'</td><td class="num">'+e(x.skill_version||'')+(x.who?'<br>'+e(x.who):'')+'</td></tr>');});
    h.push('</tbody></table></div></details>');
  }
  h.push('</article>');
}

if(kind!=='summary'){
  var n={},gaps=0;D.criteria.forEach(function(c){n[c.status]=(n[c.status]||0)+1;if(c.pending||c.status==='fail'||c.status==='partial'||c.status==='unknown')gaps++;});
  h.push('<article id="criteria" class="page"><h2>'+e(t.detail)+'</h2>'+'<div class="filters"><div class="seg" role="group" aria-label="'+e(t.status)+'"><button type="button" data-s="">'+e(t.all)+'<small>'+D.criteria.length+'</small></button><button type="button" data-s="gaps">'+e(t.gaps)+'<small>'+gaps+'</small></button>');
  ['fail','partial','pass','unknown','na'].forEach(function(s){if(n[s])h.push('<button type="button" data-s="'+s+'">'+e(S[s])+'<small>'+n[s]+'</small></button>');});
  h.push('</div><div class="row"><span class="sel"><select class="ctl" id="fp" aria-label="'+e(t.pillar)+'"><option value="">'+e(t.all_pillars)+'</option>'+D.pillars.map(function(p){return '<option value="'+e(p.id)+'">'+e(p.name)+'</option>';}).join('')+'</select></span>');
  h.push('<span class="sel"><select class="ctl" id="fl" aria-label="'+e(t.level)+'"><option value="">'+e(t.all_levels)+'</option>'+[1,2,3,4,5].map(function(l){return '<option value="'+l+'">'+e(t.level)+' '+l+'</option>';}).join('')+'</select></span>');
  h.push('<input class="ctl srch" id="fq" type="search" autocomplete="off" spellcheck="false" placeholder="'+e(t.search)+'" aria-label="'+e(t.search)+'"></div></div>');
  h.push('<p class="count"><button type="button" class="linkbtn hide" id="scope">'+(FR?'Critères pris en compte ×':'Scored criteria only ×')+'</button><span id="cnt" aria-live="polite"></span><button type="button" class="linkbtn hide" id="reset">'+e(t.reset)+'</button></p>');
  h.push('<div class="empty hide" id="empty"><p>'+e(t.empty)+'</p><button type="button" class="btn" id="reset2">'+e(t.reset)+'</button></div><div id="list">');
  function card(c){
    var share=c.denominator>1?fmt(t.apps_passing,{a:c.numerator,b:c.denominator}):'';
    var ap=Object.keys(c.apps||{}),guide=D.guides&&D.guides[c.id];
    function evidence(x){
      if(!x.evidence)return '';
      var source=d.proof_labels&&d.proof_labels[x.proof];
      return '<div class="proof-line"><strong>'+e(t.evidence)+(source?' · '+e(source):'')+'</strong><p>'+code(x.evidence)+'</p></div>';
    }
    var facts=evidence(c),action='',advice='';
    if(D.criterion_notes&&Object.prototype.hasOwnProperty.call(D.criterion_notes,c.id))facts+='<p class="footnote">'+e(D.criterion_notes[c.id])+'</p>';
    if(ap.length)facts+='<ul class="breakdown">'+ap.map(function(path){
      var a=c.apps[path];
      return '<li><div class="app-head"><code>'+e(path)+'</code>'+stat(a.status)+'</div>'+
        (a.rationale?'<p>'+code(a.rationale)+'</p>':'')+evidence(a)+'</li>';
    }).join('')+'</ul>';
    if(c.status==='fail'||c.status==='partial'){
      var work=c.work||c.fix.mode;
      advice=D.tips[c.id]||c.fix.hint;
      action='<strong>'+e(work==='investigate'?t.read_first:t.fix)+'</strong><p>'+code(advice)+'</p>'+
        (work==='investigate'?'':'<span class="owner">'+e(cap(t['mode_'+work]))+'</span>');
    }else if(c.status==='unknown'){
      action='<strong>'+e(t.needs)+'</strong><p>'+e(cap(t['access_'+(c.needs==='team'?'interview':c.needs)]||c.needs))+'</p>';
    }
    var b='<div class="case-grid">'+(facts?'<div class="facts">'+facts+'</div>':'')+
      (action?'<div class="remedy">'+action+'</div>':'')+'</div>';
    if(c.weight===0.5)b+='<p class="minimum">'+(FR?'Ce critère vaut un point au maximum.':'This criterion is worth up to one point.')+'</p>';
    if(c.minimum)b+='<p class="minimum">'+e(t.level)+' '+c.level+' · '+e(t['min_'+c.minimum])+'</p>';
    b+='<details class="study"'+(printing?' open':'')+'><summary>'+CHV+e(guide?t.guide:tr('Détail du critère','Criterion details'))+'</summary>';
    b+='<div class="manual"><p class="q">'+code(c.question)+'</p>'+(c.why?'<p class="reason">'+code(c.why)+'</p>':'');
    if(guide){
      if(guide.verify)b+='<div class="procedure"><strong>'+e(t.verify_example)+'</strong><p>'+code(guide.verify)+'</p></div>';
      b+='<dl class="examples">';
      ['pass','partial','fail','na'].forEach(function(k){
        if(guide[k])b+='<div><dt>'+stat(k)+'</dt><dd>'+code(guide[k])+'</dd></div>';
      });
      b+='</dl>';
    }
    b+='<p class="id"><code>'+e(c.id)+'</code></p></div></details>';
    var line=c.rationale||(!share?ap.map(function(p){return p+' · '+S[c.apps[p].status].toLowerCase();}).join(' / '):'');
    var finding=(line||c.overridden)?'<span class="r">'+code(line)+(c.overridden?' ('+e(t.overridden)+')':'')+'</span>':'';
    var query=[c.title,c.id,c.rationale,c.question,c.evidence,advice,ap.map(function(p){return [p,c.apps[p].rationale,c.apps[p].evidence].join(' ');}).join(' ')];
    return '<details class="c" data-pending="'+!!c.pending+'" data-counted="'+c.counted+'" data-id="'+e(c.id)+'" data-s="'+c.status+'" data-p="'+e(c.pillar)+'" data-l="'+c.level+'" data-q="'+e(searchText(query.join(' ')))+'"'+(printing?' open':'')+'><summary>'+CHV+stat(c.status,share)+
      '<span class="t">'+e(c.title)+'</span>'+finding+'<span class="cm">'+e(t.level)+' '+c.level+'</span></summary><div class="body">'+b+'</div></details>';
  }
  D.pillars.forEach(function(p){
    var rows=D.criteria.filter(function(c){return c.pillar===p.id&&c.counted;});
    if(rows.length)h.push('<div data-group><h3 class="grp-h">'+e(p.name)+'<small>'+pct(p.rate)+'</small></h3>'+rows.map(card).join('')+'</div>');
  });
  var extra=D.criteria.filter(function(c){return !c.counted;});
  if(extra.length)h.push('<div data-group><h3 class="grp-h">'+e(t.extensions)+'<small>'+pct(D.totals.extra_rate)+'</small></h3>'+extra.map(card).join('')+'</div>');
  h.push('</div></article>');
}
function record(rows){
  return '<dl class="record">'+rows.map(function(row){return '<div><dt>'+e(row[0])+'</dt><dd>'+e(row[1])+'</dd></div>';}).join('')+'</dl>';
}
var metadata=d.metadata.slice();
if(D.skill_version!==D.render_version)metadata.push([tr('Version du skill lors de l’audit','Skill version used for the assessment'),D.skill_version]);
h.push('<article id="method" class="page"><h2>'+e(t.method)+'</h2>'+record(d.method)+
  '<section id="metadata"><h2>'+detailsLabel+'</h2>'+record(metadata)+gapNotes+
  (nx&&nx.close?'<p class="note">'+e(nx.close)+'</p>':'')+'</section></article><footer>'+
  '<span><a href="https://github.com/deboste/agent-readiness" target="_blank" rel="noopener noreferrer">Atlas Agent Readiness</a> '+e(D.render_version)+'</span> '+
  '<span><a href="https://sdlc.atlases.dev/en/foundations/" target="_blank" rel="noopener noreferrer">Atlas AI SDLC</a> (CC BY 4.0)</span></footer>');
app.innerHTML=h.join('');
if(!brief){
  var spokes=app.querySelectorAll('[data-spoke]');
  app.querySelectorAll('.rank').forEach(function(row){
    function highlight(){spokes.forEach(function(g){g.classList.toggle('lit',g.dataset.spoke===row.dataset.pillar&&row.matches(':hover,:focus-visible'));});}
    ['pointerenter','pointerleave','focus','blur'].forEach(function(ev){row.addEventListener(ev,highlight);});
  });
}
var navEl=app.querySelector('nav');
var available=pages.filter(function(p){return document.getElementById(p[0]);});
function link(pair){return '<a href="#'+pair[0]+'">'+e(pair[1])+(pair[0]==='criteria'?'<span>'+D.criteria.length+'</span>':'')+'</a>';}
navEl.innerHTML='<div class="rail">'+available.map(link).join('')+'<button class="tool" id="menu" aria-label="'+e(t.on_page)+'">'+svg('more')+'</button></div>';
var drawer=document.createElement('dialog');drawer.setAttribute('aria-labelledby','sheet-title');document.body.appendChild(drawer);
var opener;
document.querySelector('.drawing').onclick=function(){document.getElementById('levels').click();};
function sheet(button,name,content){
 var heading=button.dataset.criterion?tag(name):e(name);
 opener=button;drawer.innerHTML='<div class="sheet-head"><b id="sheet-title">'+heading+'</b>'+tool('close',tr('Fermer','Close'),'close')+'</div><div class="inside">'+content+'</div>';
 drawer.querySelector('#close').onclick=function(){drawer.close();};
 drawer.showModal();drawer.scrollTop=0;document.documentElement.classList.add('locked');
}
drawer.addEventListener('click',function(ev){if(ev.target===drawer&&ev.clientX<drawer.getBoundingClientRect().left)drawer.close();if(ev.target.closest('a'))drawer.close();});
drawer.addEventListener('close',function(){document.documentElement.classList.remove('locked');drawer.innerHTML='';if(opener&&opener.isConnected)opener.focus({preventScroll:true});});
document.getElementById('menu').onclick=function(){sheet(this,t.on_page,'<div class="mobile-nav">'+available.map(link).join('')+'</div>');};
document.getElementById('levels').onclick=function(){sheet(this,t.levels,document.getElementById('level-content').innerHTML);};
document.getElementById('info').onclick=function(){sheet(this,detailsLabel,document.getElementById('metadata').innerHTML);};
document.getElementById('print').onclick=function(){window.print();};
var theme=document.getElementById('theme'),scheme=window.matchMedia('(prefers-color-scheme: dark)');
function getDark(){var mode=document.documentElement.dataset.mode;return mode?mode==='dark':scheme.matches;}
function themeIcon(){theme.innerHTML=svg(getDark()?'sun':'moon');theme.setAttribute('aria-pressed',String(getDark()));}
theme.onclick=function(){document.documentElement.dataset.mode=getDark()?'light':'dark';themeIcon();};themeIcon();scheme.addEventListener('change',themeIcon);
var selection=new Set();
function simulate(){
  var level=tr('Niveau ','Level '),suggested=step&&step.minimal_set||[];
  var order=D.levels.filter(function(l){return !l.reached;}).concat(D.levels.filter(function(l){return l.reached;}));
  var groups=order.map(function(l){
    var gaps=D.actions.filter(function(a){return a.counted&&a.level===l.level;});
    if(!gaps.length&&!l.pending.length)return '';
    var rows=gaps.map(function(a){
      var prerequisite=l.pending.includes(a.id)?'<small>'+tr('Prérequis · preuve manquante','Required · evidence needed')+'</small>':
        l.required.includes(a.id)?'<small>'+e(t.required)+'</small>':'';
      return '<label><input type="checkbox" value="'+e(a.id)+'"><span>'+e(a.title)+prerequisite+'</span></label>';
    });
    l.pending.forEach(function(id){
      if(gaps.some(function(a){return a.id===id;}))return;
      rows.push('<div class="sim-pending"><span>'+e(title[id]||id)+'<small>'+tr('Prérequis · preuve manquante','Required · evidence needed')+'</small></span></div>');
    });
    return '<h3>'+level+l.level+'<span data-rate="'+l.level+'"></span></h3>'+rows.join('');
  });
  sheet(this,simulateLabel,'<div class="sim"><div class="sim-head"><output aria-live="polite" aria-atomic="true"></output>'+
    '<div class="sim-tools">'+(suggested.length?'<button class="text-link" id="suggest">'+tr('Cocher le plan proposé','Select suggested fixes')+'</button>':'')+
    '<button class="text-link" id="clear-sim">'+tr('Tout décocher','Clear all')+'</button></div></div>'+
    '<div class="sim-list"><p class="sim-intro">'+tr('Cochez les critères que vous pensez pouvoir valider. Les preuves manquantes restent à fournir. Le rapport d’origine ne change pas.',
    'Select the checks you expect to pass. Missing evidence still counts against the level. Your audit stays unchanged.')+'</p>'+groups.join('')+'</div></div>');
  var panel=drawer.querySelector('.sim'),boxes=panel.querySelectorAll('input');
  function update(){
    selection=new Set(Array.from(boxes).filter(function(box){return box.checked;}).map(function(box){return box.value;}));
    var achieved=0,next=null,score=0,total=0;
    D.levels.forEach(function(l){
      if(l.empty)return;
      var earned=0;
      D.simulation.forEach(function(c){if(c.level===l.level)earned+=selection.has(c.id)?c.fixed:c.points;});
      score+=earned;total+=l.max;
      var rate=l.max?earned/l.max:null;
      var missing=new Set(l.pending.concat(l.required.filter(function(id){return !selection.has(id);})));
      var displayed=rate===null?null:Math.round(rate*10000)/10000;
      if(!next){
        if(!missing.size&&rate!==null&&rate+1e-9>=D.threshold)achieved=l.level;
        else next={level:l.level,rate:displayed,missing:missing.size};
      }
      var label=panel.querySelector('[data-rate="'+l.level+'"]');
      if(label)label.textContent=pct(displayed);
    });
    var unknown=!achieved&&D.levels[0].pending.length&&(!D.levels[0].blocked||selection.has('tests-unit'));
    var projected=unknown?'?':achieved;
    var count=selection.size===1?t.n_action1:fmt(t.n_actions,{k:selection.size});
    var line=next?level+next.level+' · '+pct(next.rate)+' / '+pct(D.threshold):
      tr('Score global ','Overall score ')+pct(D.totals.rate)+' → '+pct(total?Math.round(score/total*10000)/10000:null);
    var remaining=next&&next.missing?e(tr('Prérequis à valider : ','Prerequisites left: ')+next.missing):'';
    if(next&&!next.missing&&nx&&next.level===nx.level&&nx.verify.length&&step.reachable===false){
      var n=nx.verify.length;
      remaining='<a href="#to-verify">'+n+tr(n===1?' critère à vérifier':' critères à vérifier',n===1?' check to verify':' checks to verify')+' →</a>';
    }
    panel.querySelector('output').innerHTML='<span class="scale"><strong>'+tr('Niveau projeté','Projected level')+' '+shown+' → '+projected+'</strong>'+e(count)+'</span>'+
      '<span class="result"><span>'+e(line)+'</span><span>'+remaining+'</span></span>';
  }
  function select(ids){
    boxes.forEach(function(box){box.checked=ids.includes(box.value);});
    update();
  }
  panel.onchange=update;
  if(suggested.length)panel.querySelector('#suggest').onclick=function(){select(suggested);};
  panel.querySelector('#clear-sim').onclick=function(){select([]);};
  select(Array.from(selection));
}
if(canSimulate)document.getElementById('simulate').onclick=simulate;
var statusPicker;
if(!brief){
 var slot=document.createElement('span');slot.className='mobile-filter sel';
 statusPicker=document.createElement('select');statusPicker.className='ctl';statusPicker.setAttribute('aria-label',t.status);
 document.querySelectorAll('.seg button').forEach(function(b){statusPicker.add(new Option(b.firstChild.nodeValue+' ('+b.querySelector('small').textContent+')',b.dataset.s));});
 statusPicker.onchange=function(){st=this.value;apply();};slot.appendChild(statusPicker);document.querySelector('.row').appendChild(slot);
}
function page(id,focus){
 var target=document.getElementById(id)||document.getElementById('overview'),pane=target.closest('.page')||document.getElementById('overview');
 document.querySelectorAll('.page').forEach(function(x){x.classList.toggle('current',x===pane);});
 navEl.querySelectorAll('a').forEach(function(a){if(a.hash==='#'+pane.id)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});
 if(focus){pane.setAttribute('tabindex','-1');pane.focus({preventScroll:true});}
 if(target===pane||!target.closest('.page'))window.scrollTo(0,0);else target.scrollIntoView({block:'start'});
}
function route(){page(location.hash.slice(1),true);}
window.addEventListener('hashchange',route);
app.addEventListener('click',function(ev){var a=ev.target.closest('a[href^="#"]');if(a&&a.hash===location.hash){ev.preventDefault();route();}});
page(location.hash.slice(1),false);
(function(){
  var fig=document.querySelector('.trend');if(!fig)return;
  var svg=fig.querySelector('svg'),tip=fig.querySelector('.tip'),ch=fig.querySelector('.ch'),pts=[].slice.call(fig.querySelectorAll('.pt')),wrap=fig.querySelector('.tr-wrap');
  // Keep labels at reading size on narrow screens. Only the plot width changes.
  var width=640;
  function fitTrend(){
    if(!wrap.clientWidth)return;
    var size=Math.min(640,wrap.clientWidth);
    if(size===width)return;
    width=size;hide();
    svg.outerHTML=trend(HI,width);
    svg=wrap.querySelector('svg');ch=svg.querySelector('.ch');pts=Array.from(svg.querySelectorAll('.pt'));
  }
  if(window.ResizeObserver)new ResizeObserver(fitTrend).observe(wrap);
  function show(i){
    var p=HI[i],c=pts[i],k=svg.getBoundingClientRect().width/width,cx=+c.getAttribute('cx');
    ch.setAttribute('x1',cx);ch.setAttribute('x2',cx);ch.classList.remove('hide');
    tip.textContent='';var b=document.createElement('b');b.textContent=pct(p.rate)+', '+t.level.toLowerCase()+' '+(p.level==null?'?':p.level);tip.appendChild(b);
    tip.appendChild(document.createTextNode([(p.generated||'').slice(0,10),p.commit?p.commit.slice(0,10):'',p.skill_version?t.version.toLowerCase()+' '+p.skill_version:'',p.who].filter(Boolean).join(', ')));
    tip.classList.remove('hide');
    var left=cx*k+12;if(left+tip.offsetWidth>wrap.clientWidth+wrap.scrollLeft)left=cx*k-12-tip.offsetWidth;
    tip.style.setProperty('--x',Math.max(0,left)+'px');
  }
  function hide(){tip.classList.add('hide');ch.classList.add('hide');}
  wrap.addEventListener('pointermove',function(ev){
    var r=svg.getBoundingClientRect(),px=(ev.clientX-r.left)*width/r.width,best=0,q=1e9;
    pts.forEach(function(c,i){var v=Math.abs(+c.getAttribute('cx')-px);if(v<q){q=v;best=i;}});show(best);});
  wrap.addEventListener('pointerleave',hide);
  wrap.addEventListener('focusin',function(ev){var i=pts.indexOf(ev.target);if(i>=0)show(i);});
  wrap.addEventListener('focusout',hide);
})();

var st=kind==='gaps'?'gaps':'',cnt=document.getElementById('cnt');
var countedOnly=false,scope=document.getElementById('scope');
var fp=document.getElementById('fp'),fl=document.getElementById('fl'),fq=document.getElementById('fq');
function apply(){
  if(!cnt)return;
  statusPicker.value=st;
  var p=fp.value,l=fl.value,q=searchText(fq.value.trim()),k=0;
  document.querySelectorAll('.seg button').forEach(function(x){x.setAttribute('aria-pressed',x.dataset.s===st?'true':'false');});
  document.querySelectorAll('details.c').forEach(function(el){
    var s=el.dataset.s,ok=(st===''||s===st||(st==='gaps'&&(el.dataset.pending==='true'||s==='fail'||s==='partial'||s==='unknown')))&&(!p||el.dataset.p===p)&&(!l||el.dataset.l===l)&&(!q||el.dataset.q.indexOf(q)>-1);
    if(countedOnly&&el.dataset.counted!=='true')ok=false;
    el.classList.toggle('hide',!ok);if(ok)k++;
  });
  document.querySelectorAll('[data-group]').forEach(function(g){g.classList.toggle('hide',!g.querySelector('details.c:not(.hide)'));});
  cnt.textContent=k===0?'':fmt(k===1?t.shown1:t.shown,{k:k,n:D.criteria.length});
  scope.classList.toggle('hide',!countedOnly);
  var filtered=countedOnly||st!==(kind==='gaps'?'gaps':'')||p||l||q;
  document.getElementById('reset').classList.toggle('hide',!filtered||k===0);
  document.getElementById('empty').classList.toggle('hide',k>0);
}
if(scope)scope.addEventListener('click',function(){countedOnly=false;apply();fl.focus();});
function reset(){countedOnly=false;st=kind==='gaps'?'gaps':'';fp.value='';fl.value='';fq.value='';apply();}
document.querySelectorAll('.seg button').forEach(function(b){b.addEventListener('click',function(){st=b.dataset.s;apply();});});
[fp,fl,fq].forEach(function(el){if(el)el.addEventListener('input',apply);});
if(fq)fq.addEventListener('keydown',function(ev){if(ev.key==='Escape'){fq.value='';apply();}});
['reset','reset2'].forEach(function(id){var b=document.getElementById(id);if(b)b.addEventListener('click',reset);});
if(cnt)app.addEventListener('click',function(event){
  var btn=event.target.closest('button.jump');if(!btn)return;
  if(btn.dataset.criterion){
    var target=Array.from(app.querySelectorAll('details.c')).find(function(row){return row.dataset.id===btn.dataset.criterion;});
    if(!target)return;
    var finding=target.querySelector('summary .r');
    var frame='<div class="app-head">'+target.querySelector('.st').outerHTML+target.querySelector('.cm').outerHTML+'</div><h2>'+e(title[target.dataset.id])+'</h2>'+(finding?finding.outerHTML:'')+target.querySelector('.body').outerHTML;
    sheet(btn,pn[target.dataset.p]||t.detail,frame);return;
  }
  fp.value=btn.dataset.pillar||'';fl.value=btn.dataset.level||'';fq.value='';st=fl.value?'gaps':'';
  countedOnly=!!(fl.value||fp.value)&&extra.length>0;
  apply();location.hash='criteria';page('criteria',true);
});
var folded,saved;
window.addEventListener('beforeprint',function(){
  if(folded)return;
  if(cnt){saved=[fp.value,fl.value,fq.value,st,countedOnly];reset();}
  folded=Array.from(app.querySelectorAll('details:not([open])'));folded.forEach(function(x){x.open=true;});
});
window.addEventListener('afterprint',function(){if(folded)folded.forEach(function(x){x.open=false;});folded=null;if(saved){fp.value=saved[0];fl.value=saved[1];fq.value=saved[2];st=saved[3];countedOnly=saved[4];apply();saved=null;}});
apply();
})();
