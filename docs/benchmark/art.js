// Icons and level diagram from the Atlas report.
var symbols={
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
function stamp(shown){return '<svg class="stamp" aria-hidden="true" viewBox="0 0 34 32">'+[0,1,2,3,4].map(function(i){return '<rect x="'+(i*7)+'" y="'+(23-i*5.5)+'" width="5" height="'+(8+i*5.5)+'" rx="1" fill="currentColor" opacity="'+(shown==='?'||i>=shown?'.42':'1')+'"/>';}).join('')+'</svg>';}
function drawing(shown){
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
