/* One schedule feed, stored in UTC. Every date and time on the page is worked out from it.
   Start times match the YouTube listings. SOR broadcasts from B.C., which stays on UTC-7 all year. */
const YT = 'https://www.youtube.com/watch?v=';
const FEED = [
  {id:'tHxSZfQFPOA', start:'2026-12-15T04:00Z', end:'2026-12-15T07:00Z', guest:'Victor Viggiani', title:'Canada’s growing interest in UFOs and UAP disclosure'},
  {id:'5PenP7nJyJA', start:'2026-12-16T04:00Z', end:'2026-12-16T07:00Z', guest:'David Disci', title:'Thailand’s petrified Naga snake and cryptid encounters'},
  {id:'ggQx_KcrSEw', start:'2026-12-17T04:00Z', end:'2026-12-17T07:00Z', guest:'Paul Anthony', title:'Chasing the unseen: ghosts and cryptids'},
  {id:'BpRl24wqzdc', start:'2026-12-18T04:00Z', end:'2026-12-18T07:00Z', guest:'Michael Forest', title:'Mexico’s mysterious Ojuelos de Jalisco stones'},
  {id:'96NW7jomkEc', start:'2026-12-19T04:00Z', end:'2026-12-19T07:00Z', guest:'Natalie Smearman', title:'Bigfoot, ghosts and terrifying encounters with the unknown',
   desc:'Natalie grew up in West Virginia on Appalachian ghost stories and spent more than a decade researching Bigfoot before going into the field. She joins Dave to talk about investigations in the Smoky Mountains, Land Between the Lakes and the Emmaus Asylum.'},
  {id:'', img:'fylth.jpg', start:'2026-12-19T21:00Z', end:'2026-12-19T22:00Z', guest:'Dirty Fylth and Foxx Vegas', title:'Cryptid Cartoons, drawn live'}
];
const ZONES = [['','My time zone'],['Etc/GMT+7','British Columbia'],['America/Los_Angeles','Los Angeles, Seattle'],['America/Denver','Denver'],['America/Chicago','Chicago'],['America/New_York','New York, Toronto']];
const $ = s => document.querySelector(s);
let zone = '', state = 'before';
const fmt = (d, o) => new Intl.DateTimeFormat('en-US', zone ? {...o, timeZone:zone} : o).format(new Date(d));
const time = d => fmt(d, {hour:'numeric', minute:'2-digit'});
const zname = d => zone === 'Etc/GMT+7' ? 'B.C. time' : fmt(d, {timeZoneName:'short'}).split(', ').pop();
const key = d => fmt(d, {year:'numeric', month:'numeric', day:'numeric'});
const PIC = PIC_HERE;
const img = e => PIC[e.img || `yt-${e.id}.jpg`];
const href = e => e.id ? YT + e.id : 'https://www.youtube.com/@SpacedOutRadio/streams';

/* The preview clock: 4h 12m before, 40m into, or after the last listed show. */
const opened = Date.now();
const base = {before:Date.parse(FEED[4].start) - 252*6e4, live:Date.parse(FEED[4].start) + 40*6e4, none:Date.parse(FEED[5].end) + 36e5};
const now = () => base[state] + (Date.now() - opened);

function hero(){
  if(!$('#next')) return;
  const t = now(), e = FEED.find(x => Date.parse(x.end) > t), box = $('#next');
  if(!e){
    box.className = 'now';
    box.innerHTML = `<div><p class="when">Next week’s guests aren’t posted yet<small>Dave is on air Monday to Friday at ${time(FEED[4].start)} ${zname(FEED[4].start)}</small></p>
      <h1>The lineup goes out by email first</h1><p class="desc">New bookings show up here as soon as they’re confirmed. Until then, catch up on a show you missed.</p>
      <div class="acts"><a class="btn" href="#signup">Get the weekly lineup</a><a class="link" href="#episodes">Browse recent shows</a></div></div>
      <a class="art" href="#episodes"><img src="${PIC['dave-am1150.jpg']}" alt="Dave Scott in the AM 1150 studio beside an On Air sign" style="object-position:50% 22%"></a>`;
    return;
  }
  const live = Date.parse(e.start) <= t, day = key(e.start) === key(t) ? 'Tonight' : fmt(e.start, {weekday:'long'});
  box.className = live ? 'now live' : 'now';
  box.innerHTML = `<div><p class="when">${live ? 'On air now' : `${day} at ${time(e.start)}`}<small>${live ? `Live until ${time(e.end)} ${zname(e.end)}` : `${fmt(e.start, {weekday:'long', month:'long', day:'numeric'})}, ${zname(e.start)}. <span id="count"></span>`}</small></p>
    <h1>${e.title}</h1><p class="desc">${e.desc || ''}</p>
    <div class="acts"><a class="btn" href="${href(e)}">${live ? 'Watch live on YouTube' : 'Set a reminder'}</a><a class="link" href="#radio">Listen by radio or podcast</a></div></div>
    <a class="art" href="${href(e)}"><img src="${img(e)}" alt="${e.guest}, guest on Spaced Out Radio">${live ? '<b>Live</b>' : ''}</a>`;
  count();
}
function count(){
  const c = $('#count'); if(!c) return;
  const e = FEED.find(x => Date.parse(x.end) > now()); if(!e) return;
  const m = Math.ceil((Date.parse(e.start) - now())/6e4);
  if(m <= 0) return hero();
  c.textContent = `Starts in ${Math.floor(m/60)}h ${m%60}m.`;
}
function replay(){
  const box = $('#replay'); if(!box) return;
  const e = FEED.filter(x => x.id && Date.parse(x.end) <= now()).pop();
  box.innerHTML = `<a class="replay" href="${href(e)}"><div class="art"><img src="${img(e)}" alt=""></div><div><span>Latest replay</span><h2>${e.title}</h2><p class="soft small">${e.guest}, ${fmt(e.start, {weekday:'long', month:'long', day:'numeric'})}</p></div></a>`;
}
function week(){
  const box = $('#week'); if(!box) return;
  const t = now(), next = FEED.find(x => Date.parse(x.end) > t);
  box.innerHTML = FEED.map(e => {
    const past = Date.parse(e.end) <= t, live = Date.parse(e.start) <= t && !past;
    return `<li class="${e === next ? 'on' : past ? 'past' : ''}"><a href="${href(e)}"><span class="day">${fmt(e.start, {weekday:'long'})}<i>${fmt(e.start, {month:'short', day:'numeric'})}</i></span>
      <div class="art"><img src="${img(e)}" alt="" loading="lazy"></div><div><h3>${e.guest}</h3><em>${past ? 'Watch replay' : live ? 'On air now' : `${time(e.start)} ${zname(e.start)}`}</em></div></a></li>`;
  }).join('');
  $('#usual').textContent = `${time(FEED[4].start)} ${zname(FEED[4].start)}`;
  $('#usual2').textContent = `${time(FEED[5].start)} ${zname(FEED[5].start)}`;
}
const EPS = [
  ['WZiFE_CaBO8','The UFO phenomenon: extraterrestrials and the great deception','Ryan Pelton','Dec 11','ufo'],
  ['bW26SNAYwSA','Personal encounters with UFOs','Allison Hartman','Dec 10','ufo'],
  ['kXjUlLDO5N8','The top UFO stories of 2026','Courtney Marchesani','Dec 9','ufo'],
  ['Uqt52zb1DUw','The sky is filled with UFOs','Tom King','Dec 8','ufo','episode.html'],
  ['TUXQ0c1quRo','My haunted haus: five deaths and a ghostly past','Brian Bateman','Dec 3','ghost'],
  ['TlSMFcUvRfM','Chasing monsters: Bigfoot, Dogman and creatures that shouldn’t exist','Bigfoot Michigan Rob','Dec 1','cryptid'],
  ['EEktd-THfhw','Bigfoot, Dogman and Mothman: the strangest encounters of 2026','Lon Strickler','Nov 30','cryptid'],
  ['NbM1QCBRS9c','This guy films the unexplained','Tim Seanor','Nov 27','ufo']
];
function eps(f = 'all'){
  const box = $('#eps'); if(!box) return;
  box.innerHTML = EPS.filter(e => f === 'all' || e[4] === f).map(e => `<a href="${e[5] || YT + e[0]}"><div class="art"><img src="${PIC[`yt-${e[0]}.jpg`]}" alt="" loading="lazy"></div><h3>${e[1]}</h3><p>${e[2]}, ${e[3]}</p></a>`).join('');
}
function draw(){ hero(); replay(); week(); }

const tz = $('#tz');
if(tz){ tz.innerHTML = ZONES.map(z => `<option value="${z[0]}">${z[1]}</option>`).join(''); tz.onchange = () => { zone = tz.value; draw(); }; }
document.querySelectorAll('[data-f]').forEach(b => b.onclick = () => {
  document.querySelectorAll('[data-f]').forEach(x => x.setAttribute('aria-pressed', x === b)); eps(b.dataset.f); });
document.querySelectorAll('[data-state]').forEach(b => b.onclick = () => {
  state = b.dataset.state; document.querySelectorAll('[data-state]').forEach(x => x.setAttribute('aria-pressed', x === b)); draw(); scrollTo({top:0}); });
document.querySelectorAll('form.sign').forEach(f => f.onsubmit = ev => {
  ev.preventDefault(); const d = document.createElement('p'); d.className = 'done'; d.setAttribute('role','status');
  d.textContent = 'Check your inbox and click the link to confirm. (Mockup: nothing was sent.)'; f.replaceWith(d); });
document.querySelectorAll('.menu a').forEach(a => a.onclick = () => a.closest('details').open = false);
const nb = $('#nb');
nb.onclick = () => { const on = document.body.classList.toggle('notes'); nb.setAttribute('aria-pressed', on); };
draw(); eps(); setInterval(count, 15000);
