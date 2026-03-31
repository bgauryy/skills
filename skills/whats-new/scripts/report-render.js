const DATA = __REPORT_DATA__;

const $ = (s,p) => (p||document).querySelectorAll(s);
const h = (tag, attr, ...ch) => {
  const el = document.createElement(tag);
  if (attr) for (const [k,v] of Object.entries(attr))
    k==='className'?el.className=v:k==='html'?el.innerHTML=v:el.setAttribute(k,v);
  for (const c of ch.flat()) c!=null&&el.appendChild(typeof c==='string'?document.createTextNode(c):c);
  return el;
};
const esc = s => { const d=document.createElement('div');d.textContent=s;return d.innerHTML };
const ln = (t,u) => u?h('a',{href:u,target:'_blank',rel:'noopener'},t):t;
const cleanRefs = refs => (refs||[]).filter(r => r && r.url);

const tagMap = {BREAKING:'tg-b',SEC:'tg-s',FR:'tg-f'};
const heroMap = {BREAKING:'h-b',SEC:'h-s',FR:'h-f'};
const heatBar = v => v>=80?'heat-100':v>=60?'heat-80':v>=40?'heat-60':v>=20?'heat-40':'heat-20';
const heatPill = v => v>=80?'hp-hot':v>=50?'hp-warm':'hp-mild';
const heatLabel = v => v>=80?'HOT':v>=50?'WARM':'';
const sortLabels = {heat:'Heat',date:'Date',name:'Name A-Z'};

function formatCount(n, noun) {
  return n===1 ? '1 '+noun : n+' '+noun+'s';
}

function domainLabel(id) {
  if (id === 'all') return 'All domains';
  return DATA.sections.find(sec => sec.id === id)?.name || id;
}

function tagLabel(tag) {
  if (tag === 'all') return 'All tags';
  if (tag === 'SEC') return 'Security';
  if (tag === 'FR') return 'Features';
  return tag;
}

function subjPills(arr) {
  return (arr||[]).map(s => h('span',{className:'subj'},s));
}

function refLinks(refs) {
  const items = cleanRefs(refs);
  if (!items.length) return null;
  return h('div',{className:'refs'},
    ...items.map(ref => h('a',{
      className:'ref-link',
      href:ref.url,
      target:'_blank',
      rel:'noopener'
    },ref.label || 'Reference'))
  );
}

function card(item) {
  const bar = h('div',{className:'heat-bar '+heatBar(item.heat||0)});
  const body = h('div',{className:'cd-body'});
  const top = h('div',{className:'cd-top'},
    h('span',{className:'tg '+(tagMap[item.tag]||'tg-f')},item.tag),
    ...subjPills(item.subjects),
    h('span',{className:'cd-src'},ln(item.source,item.sourceUrl)),
    h('span',{className:'cd-dt'},item.date)
  );
  const title = h('h3',null,ln(item.title,item.link));
  if(item.stars) title.appendChild(h('span',{className:'stars'},item.stars));
  body.appendChild(top);
  body.appendChild(title);
  if(item.summary) body.appendChild(h('p',null,item.summary));
  if(item.whyInteresting) body.appendChild(h('p',{className:'cd-why'},item.whyInteresting));
  const refs = refLinks(item.references);
  if(refs) body.appendChild(refs);
  const el = h('div',{className:'cd','data-tag':item.tag,'data-heat':item.heat||0,'data-date':item.date||'','data-date-iso':item.dateISO||''},bar,body);
  return el;
}

function hero(item) {
  const cls = 'hero '+(heroMap[item.tag]||'h-f');
  const hl = heatLabel(item.heat||0);
  const el = h('div',{className:cls,'data-tag':item.tag,'data-heat':item.heat||0,'data-date':item.date||'','data-date-iso':item.dateISO||''},
    hl ? h('span',{className:'heat-pill '+heatPill(item.heat||0)},hl) : null,
    h('div',{className:'cd-top'},
      h('span',{className:'tg '+(tagMap[item.tag]||'tg-f')},item.tag),
      ...subjPills(item.subjects),
      h('span',{className:'cd-src'},ln(item.source,item.sourceUrl)),
      h('span',{className:'cd-dt'},item.date)
    ),
    h('h3',null,ln(item.title,item.link)),
    h('p',null,item.summary),
    item.whyInteresting ? h('p',{className:'cd-why'},item.whyInteresting) : null,
    refLinks(item.references)
  );
  return el;
}

function section(sec) {
  const el = h('div',{className:'sec','data-domain':sec.id});
  el.appendChild(h('div',{className:'sec-hd'},
    h('span',{className:'si '+sec.iconClass},sec.icon),
    h('h2',null,sec.name),
    h('span',{
      className:'bdg',
      'data-badge':'',
      'data-total':String(sec.items.length||0),
      'data-quiet':sec.quiet?'true':'false'
    },sec.quiet?'quiet':sec.items.length+' items')
  ));
  if(sec.quiet){el.appendChild(h('div',{className:'quiet'},sec.quietMsg||'Nothing notable.'));return el}
  const cds = h('div',{className:'cds'});
  sec.items.forEach(i => cds.appendChild(card(i)));
  el.appendChild(cds);
  return el;
}

function render() {
  const root = document.getElementById('root');
  const allItems = DATA.sections.flatMap(s=>s.items||[]);
  const total = allItems.length;
  const brkCount = allItems.filter(i=>i.tag==='BREAKING').length;
  const secCount = allItems.filter(i=>i.tag==='SEC').length;
  const frCount = allItems.filter(i=>i.tag==='FR').length;

  root.appendChild(h('header',{className:'hd'},
    h('h1',null,"What's New"),
    h('div',{className:'sub'},DATA.window)
  ));

  if(DATA.tldr) root.appendChild(h('div',{className:'tldr',html:'<b>TLDR</b> &mdash; '+esc(DATA.tldr)}));

  root.appendChild(h('div',{className:'stats'},
    h('div',{className:'stat'},h('span',{className:'stat-n purple'},String(total)),h('span',{className:'stat-l'},'items')),
    h('div',{className:'stat'},h('span',{className:'stat-n red'},String(brkCount)),h('span',{className:'stat-l'},'breaking')),
    h('div',{className:'stat'},h('span',{className:'stat-n orange'},String(secCount)),h('span',{className:'stat-l'},'security')),
    h('div',{className:'stat'},h('span',{className:'stat-n blue'},String(frCount)),h('span',{className:'stat-l'},'features')),
    h('div',{className:'stat'},h('span',{className:'stat-n green'},String(DATA.sourcesChecked?.length||0)),h('span',{className:'stat-l'},'sources'))
  ));

  const filters = h('div',{className:'filters'});

  const dRow = h('div',{className:'frow'});
  dRow.appendChild(h('span',{className:'frow-label'},'Domain'));
  const dAll = h('button',{className:'fb on','data-fd':'all'},'All',h('span',{className:'ct'},'('+total+')'));
  dRow.appendChild(dAll);
  DATA.sections.forEach(sec => {
    const n = sec.items?sec.items.length:0;
    dRow.appendChild(h('button',{className:'fb','data-fd':sec.id},sec.name,h('span',{className:'ct'},'('+n+')')));
  });
  filters.appendChild(dRow);

  const tRow = h('div',{className:'frow'});
  tRow.appendChild(h('span',{className:'frow-label'},'Tags'));
  tRow.appendChild(h('button',{className:'fb on','data-ft':'all'},'All'));
  if(brkCount) tRow.appendChild(h('button',{className:'fb fb-brk','data-ft':'BREAKING'},'BREAKING',h('span',{className:'ct'},'('+brkCount+')')));
  if(secCount) tRow.appendChild(h('button',{className:'fb fb-sec','data-ft':'SEC'},'SEC',h('span',{className:'ct'},'('+secCount+')')));
  if(frCount) tRow.appendChild(h('button',{className:'fb fb-fr','data-ft':'FR'},'FR',h('span',{className:'ct'},'('+frCount+')')));
  filters.appendChild(tRow);

  const sRow = h('div',{className:'frow'});
  sRow.appendChild(h('span',{className:'frow-label'},'Sort'));
  sRow.appendChild(h('button',{className:'fb on','data-fs':'heat'},'Heat \u2193'));
  sRow.appendChild(h('button',{className:'fb','data-fs':'date'},'Date \u2193'));
  sRow.appendChild(h('button',{className:'fb','data-fs':'name'},'Name A\u2013Z'));
  filters.appendChild(sRow);

  root.appendChild(filters);

  const resultsBar = h('div',{className:'results-bar'});
  const resultsCopy = h('div',{className:'results-copy'});
  const activePills = h('div',{className:'active-pills'});
  const clearBtn = h('button',{className:'clear-btn',type:'button',hidden:true},'Clear filters');
  resultsBar.appendChild(resultsCopy);
  resultsBar.appendChild(activePills);
  resultsBar.appendChild(clearBtn);
  root.appendChild(resultsBar);

  const heroShell = h('section',{className:'hero-shell'},
    h('div',{className:'hero-shell-hd'},
      h('span',{className:'eyebrow'},'Top signals'),
      h('h2',null,'Start here'),
      h('p',null,'The highest-signal updates across all domains, ranked for quick scanning.')
    )
  );
  const heroBox = h('div',{className:'heroes'});
  DATA.topItems.forEach(i => heroBox.appendChild(hero(i)));
  heroShell.appendChild(heroBox);
  root.appendChild(heroShell);

  DATA.sections.forEach(s => root.appendChild(section(s)));

  const emptyEl = h('div',{className:'empty-state',hidden:true},
    h('h3',null,'No items match the current filters'),
    h('p',null,'Try clearing one or more filters to bring results back.'),
    h('button',{className:'clear-btn empty-clear',type:'button'},'Clear filters')
  );
  root.appendChild(emptyEl);

  if(DATA.watchlist?.length){
    const ul = h('ul');
    DATA.watchlist.forEach(w => ul.appendChild(h('li',{html:'<strong>'+esc(w.title)+'</strong> &mdash; '+esc(w.summary)})));
    root.appendChild(h('div',{className:'wl'},h('h2',null,'Watchlist'),ul));
  }

  if(DATA.sourcesChecked?.length){
    const panel = h('div',{className:'src-panel'});
    const toggle = h('button',{className:'src-toggle'},
      h('span',null,'Sources Checked ('+DATA.sourcesChecked.length+')'),
      h('span',{className:'arr'},'\u25BC')
    );
    toggle.onclick = () => panel.classList.toggle('open');
    panel.appendChild(toggle);
    const body = h('div',{className:'src-body'});
    const grid = h('div',{className:'src-grid'});
    [...DATA.sourcesChecked].sort((a,b)=>(b.found||0)-(a.found||0)).forEach(s => {
      grid.appendChild(h('div',{className:'src-item'},
        h('span',{className:'src-dot '+(s.found>0?'hit':'miss')}),
        h('div',{className:'src-main'},
          h('a',{href:s.url,target:'_blank',rel:'noopener'},s.name),
          h('div',{className:'src-meta'},
            [s.domain, s.layer, s.status].filter(Boolean).join(' · '),
            s.notes ? ' · '+s.notes : ''
          )
        ),
        h('span',{className:'src-n'},s.found>0?s.found+' items':'no items')
      ));
    });
    body.appendChild(grid);
    panel.appendChild(body);
    root.appendChild(panel);
  }

  root.appendChild(h('footer',{className:'ft'},
    h('span',null,'Generated '+DATA.generated),
    h('span',null,'whats-new skill')
  ));

  let activeDomain = 'all', activeTag = 'all', activeSort = 'heat';

  function syncStateButtons() {
    $('[data-fd]').forEach(b => b.classList.toggle('on', b.dataset.fd === activeDomain));
    $('[data-ft]').forEach(b => b.classList.toggle('on', b.dataset.ft === activeTag));
    $('[data-fs]').forEach(b => b.classList.toggle('on', b.dataset.fs === activeSort));
  }

  function resetFilters() {
    activeDomain = 'all';
    activeTag = 'all';
    activeSort = 'heat';
    syncStateButtons();
    applyFilters();
  }

  function sortContainer(container) {
    const items = Array.from(container.children);
    items.sort((a, b) => {
      if (activeSort === 'heat') return (parseInt(b.dataset.heat)||0) - (parseInt(a.dataset.heat)||0);
      if (activeSort === 'date') return (b.dataset.dateIso||'').localeCompare(a.dataset.dateIso||'');
      if (activeSort === 'name') return (a.querySelector('h3')?.textContent||'').localeCompare(b.querySelector('h3')?.textContent||'');
      return 0;
    });
    items.forEach(c => container.appendChild(c));
  }

  function applyFilters() {
    $('.cd').forEach(c => {
      const domainOk = activeDomain==='all' || c.closest('.sec')?.dataset.domain===activeDomain;
      const tagOk = activeTag==='all' || c.dataset.tag===activeTag;
      c.hidden = !(domainOk && tagOk);
    });
    $('.sec').forEach(s => {
      const badge = s.querySelector('[data-badge]');
      const visible = s.querySelectorAll('.cd:not([hidden])').length;
      const totalItems = parseInt(badge?.dataset.total||'0',10);
      if (activeDomain!=='all' && s.dataset.domain!==activeDomain) { s.hidden=true; return; }
      s.hidden = false;
      if (!s.querySelector('.quiet') && visible===0) s.hidden = true;
      if (badge && badge.dataset.quiet !== 'true') {
        badge.textContent = visible===totalItems ? formatCount(totalItems,'item') : visible+' of '+totalItems+' visible';
      }
    });
    $('.hero',heroBox).forEach(el => {
      if (activeDomain!=='all') { el.hidden=true; return; }
      el.hidden = activeTag!=='all' && el.dataset.tag!==activeTag;
    });
    const visibleCards = document.querySelectorAll('.cd:not([hidden])').length;
    const visibleHeroes = heroBox.querySelectorAll('.hero:not([hidden])').length;
    const hasVisibleHeroes = visibleHeroes > 0;
    heroBox.hidden = !hasVisibleHeroes;
    heroShell.hidden = !hasVisibleHeroes;
    const wl = document.querySelector('.wl');
    if (wl) wl.hidden = activeDomain!=='all';
    $('.cds').forEach(sortContainer);
    sortContainer(heroBox);
    const hasActiveFilters = activeDomain!=='all' || activeTag!=='all' || activeSort!=='heat';
    const filtersSummary = [
      activeDomain==='all' ? null : domainLabel(activeDomain),
      activeTag==='all' ? null : tagLabel(activeTag),
      activeSort==='heat' ? null : sortLabels[activeSort]
    ].filter(Boolean);
    resultsCopy.textContent = 'Showing '+formatCount(visibleCards,'item')
      +(activeDomain==='all' && activeTag==='all' ? ' across all domains' : '')
      +'. Sorted by '+sortLabels[activeSort]+'.';
    activePills.replaceChildren(
      h('span',{className:'active-pill active-pill-count'},formatCount(visibleCards,'item')),
      ...filtersSummary.map(label => h('span',{className:'active-pill'},label))
    );
    clearBtn.hidden = !hasActiveFilters;
    emptyEl.hidden = visibleCards>0 || visibleHeroes>0;
  }

  dRow.addEventListener('click', e => {
    const btn = e.target.closest('[data-fd]');
    if(!btn) return;
    activeDomain = btn.dataset.fd;
    syncStateButtons();
    applyFilters();
  });

  tRow.addEventListener('click', e => {
    const btn = e.target.closest('[data-ft]');
    if(!btn) return;
    activeTag = btn.dataset.ft;
    syncStateButtons();
    applyFilters();
  });

  sRow.addEventListener('click', e => {
    const btn = e.target.closest('[data-fs]');
    if(!btn) return;
    activeSort = btn.dataset.fs;
    syncStateButtons();
    applyFilters();
  });

  clearBtn.addEventListener('click', resetFilters);
  emptyEl.querySelector('.empty-clear')?.addEventListener('click', resetFilters);
  applyFilters();
}

try { render(); } catch(e) {
  const root = document.getElementById('root');
  if(root) root.innerHTML = '<div style="padding:3rem;color:#ef4444;font-family:monospace">'
    +'<h2 style="margin-bottom:1rem">Report render failed</h2>'
    +'<pre style="white-space:pre-wrap;word-break:break-word">'+String(e.stack||e.message||e)+'</pre></div>';
  console.error(e);
}
