import sys
out=sys.argv[1]
YT='https://www.youtube.com/watch?v='
PL='https://www.youtube.com/playlist?list='
PAT='https://www.patreon.com/c/SOR_Space_Travelers_Club'
def head(title,desc):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<link rel="icon" href="assets/logo.png">
<style>CSS_HERE</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''
def top(h=''):
    links=f'<a href="{h}#schedule">Schedule</a><a href="{h}#episodes">Episodes</a><a href="{h}#start">Start here</a><a href="{h}#radio">Radio stations</a><a href="{h}#club">Join the club</a>'
    return f'''<header class="top"><div class="wrap">
  <a class="logo" href="index.html"><img src="assets/logo.png" alt="Spaced Out Radio, home" width="90" height="62"></a>
  <nav aria-label="Main">{links}</nav>
  <a class="mail" href="{h}#signup">Get the weekly email</a>
  <a class="btn" href="https://www.youtube.com/@SpacedOutRadio/streams">Watch on YouTube</a>
  <details class="menu"><summary>Menu</summary><div>{links}<a href="{h}#signup">Get the weekly email</a></div></details>
</div></header>
'''
def sign(i,t='Get next week’s guests by email'):
    return f'''<h2>{t}</h2>
      <form class="sign"><label class="vh" for="e{i}">Email address</label><input type="email" id="e{i}" placeholder="you@example.com" autocomplete="email" required><button class="btn dark">Sign me up</button>
      <label class="ok" for="c{i}"><input type="checkbox" id="c{i}" required><span>Yes, email me the weekly lineup and best case notes. Unsubscribe any time.</span></label></form>'''
FOOT=f'''<footer><div class="wrap"><div class="cols">
  <div><img class="word" src="assets/wordmark.png" alt="Spaced Out Radio, we own the night"><p class="soft small">Live conversations about UFOs, cryptids and the paranormal, hosted from British Columbia since 2014.</p></div>
  <div><h3>The show</h3><a href="https://spacedoutradio.com/hosts/">Hosts</a><a href="https://spacedoutradio.com/the-news-wire/">The News Wire</a><a href="https://spacedoutradio.com/sor-fan-zone/">Fan Zone</a><a href="https://spacedoutradio.com/bumblefoot/">Theme music by Bumblefoot</a><a href="https://spacedoutradio.com/fylth/">Dirty Fylth’s cartoons</a></div>
  <div><h3>Work with us</h3><a href="index.html#radio">Carry the show</a><a href="https://spacedoutradio.com/advertise-with-us/">Advertise</a><a href="https://spacedoutradio.com/contact/">Contact and guest bookings</a><a href="https://spaced-out-radio.myspreadshop.com/">Shop</a></div>
  <div><h3>Follow</h3><a href="https://www.youtube.com/@SpacedOutRadio">YouTube</a><a href="https://www.facebook.com/spacedoutradioshow">Facebook</a><a href="https://www.instagram.com/spacedoutradioshow/">Instagram</a><a href="https://twitter.com/SpacedOutRadio">X / Twitter</a></div>
</div><p class="legal">Spaced Out Radio™, Spaced Out Radio with Dave Scott™, Spaced Out Weekends™ and We Own The Night!™, copyright © 2014–2026 Bigfoot Broadcasting Ltd. All rights reserved.</p></div></footer>
'''
def rev(states):
    s='''<span>Preview</span><div role="group" aria-label="Preview state"><button data-state="before" aria-pressed="true">Before show</button><button data-state="live" aria-pressed="false">On air</button><button data-state="none" aria-pressed="false">No guests posted</button></div>''' if states else '<a href="index.html">Back to homepage</a>'
    ep='<a href="episode.html">See an episode page</a>' if states else ''
    return f'''<aside class="rev" aria-label="Mockup controls, not part of the site"><b>Design mockup</b>{s}<button id="nb" class="push" aria-pressed="false">Design notes</button>{ep}</aside>
<script>
JS_HERE</script>
</body></html>
'''
def note(t): return f'<p class="note">{t}</p>'

def path(img,alt,h,p,items,link,label):
    li=''.join(f'<li><a href="{u}">{t}<b>{l}</b></a></li>' for t,l,u in items)
    return f'<article class="path"><a class="art" href="{items[0][2]}"><img src="assets/{img}" alt="{alt}"></a><div><h3>{h}</h3><p>{p}</p><ul>{li}</ul><a class="link" href="{link}">{label}</a></div></article>'
paths=path('yt-Uqt52zb1DUw.jpg','Tom King, guest on Spaced Out Radio','UFO and UAP investigations','Pilots, researchers and witnesses describe what they saw, and what they managed to record.',
 [('Tom King, who filmed the Phoenix Lights','3 hr','episode.html'),('Jim Goodall on Bob Lazar and Area 51','7 min',YT+'6JnyC0qGFFY')],PL+'PL7aW0vaOftyAt5fhpL7M9fh91gPoL0dTr','All 627 UFO videos')
paths+=path('yt-EEktd-THfhw.jpg','Lon Strickler, guest on Spaced Out Radio','Cryptid encounters','Bigfoot, Dogman, Mothman and the people who say they ran into them.',
 [('Lon Strickler’s strangest encounters of 2026','3 hr',YT+'EEktd-THfhw'),('The Patterson-Gimlin film: evidence or hoax?','9 min',YT+'Thgi8UkIaL0')],PL+'PL7aW0vaOftyD6lA46BOk9-AwECg70zt_d','All 663 cryptid videos')
paths+=path('yt-wCfW1sjq-k4.jpg','Dave Scott and Tim James in the B.C. forest','Secrets of the Forest','Dave Scott and Tim James take their gear to the Flight 21 crash site in B.C.’s Cariboo.',
 [('Episode 5: Is something watching us?','2 hr',YT+'wCfW1sjq-k4'),('Voices in the middle of the B.C. forest','Short','https://www.youtube.com/shorts/6jJtlp2m4jg')],PL+'PL7aW0vaOftyBKvfDvZS21XJbG3ckTjf7G','The whole field series')

ST=[('sauga.webp','Sauga 960 AM','Mississauga, Ontario','Weeknights, 10 PM to 1 AM Eastern','https://sauga960am.ca/timetable/event/spaced-out-radio/'),
('am1150.jpg','AM 1150','Kelowna, British Columbia','',''),('bull.jpeg','1340 AM The Bull','Apache Junction, Arizona','',''),('kzfx.webp','KZFX 93.7 FM','Ridgecrest, California','',''),
('kzax.webp','KZAX 94.9 FM','Bellingham, Washington','',''),('uprn.webp','UPRN 107.7 FM','New Orleans, Louisiana','',''),('wqvz.jpg','WQVZ 1700 AM','East Alabama and West Central Georgia','',''),('x94.png','Channel X94','Vernal, Utah','','')]
stations=''.join(f'<li><span><img src="assets/{i}" alt="" loading="lazy"></span><h3>{n}</h3><p>{m}<br>'+(f'<a href="{u}">{a}</a>' if a else 'Check with the station for airtimes')+'</p></li>' for i,n,m,a,u in ST)
APPS=[('Apple Podcasts','https://podcasts.apple.com/us/podcast/spaced-out-radio/id1151217170'),('Spotify','https://open.spotify.com/show/1vIG2KYEaLLQcWmT5yIAWi'),('iHeart','https://www.iheart.com/podcast/966-spaced-out-radio-28262454/'),('Castbox','https://castbox.fm/channel/id377587')]
apps=''.join(f'<a href="{u}">{n}</a>' for n,u in APPS)
SH=[('shop1.jpeg','We Were Left in Another Dimension tee','from $16.83'),('shop3.jpeg','UAP Fatigue tee','from $17.52'),('shop2.jpeg','Spaced Out Weekend mug','$14.99'),('shop4.jpeg','Spaced Out Weekend camp cup','$20.99')]
shop=''.join(f'<a href="https://spaced-out-radio.myspreadshop.com/"><img src="assets/{i}" alt="" loading="lazy">{n}<b>{p}</b></a>' for i,n,p in SH)

index=head('Spaced Out Radio: live UFO, cryptid and paranormal talk','Dave Scott talks with witnesses, investigators and experiencers live every weeknight.')+top()+f'''<main id="main">
<section class="next" aria-label="Next show"><div class="wrap">
  {note('<b>Next show, latest replay, email signup.</b> These are the three things the strategy asks the homepage to lead with, so they share the first screen. There is one main button, and it changes with the schedule: set a reminder, watch live, or get the lineup. Today the page opens on a static “weeknights” banner, and on a phone the next guest is about 5,300 pixels down.')}
  <div id="next" class="now"></div>
  <div class="under"><div id="replay"></div><div class="mint" id="signup">{sign(1)}</div></div>
</div></section>

<section class="band" id="schedule"><div class="wrap">
  {note('<b>One schedule feed.</b> Times are stored once in UTC and shown in the visitor’s own zone. This matters now: B.C. stayed on UTC-7 when the U.S. fell back, so the live site’s “9 pm PT, 12 am ET” is an hour late for most of the U.S. Switch the menu to New York to check. Past nights turn into replays automatically.')}
  <div class="head"><h2>This week on the show</h2><label class="tz" for="tz">Show times for <select id="tz"></select></label></div>
  <ul class="week" id="week"></ul>
  <div class="regular"><p><b>Spaced Out Radio with Dave Scott</b><br><span class="soft">Monday to Friday, <span id="usual"></span></span></p><p><b>Cryptid Cartoons with Dirty Fylth</b><br><span class="soft">Saturday, <span id="usual2"></span></span></p></div>
</div></section>

<section class="band light" id="start"><div class="wrap">
  {note('<b>A Start Here path.</b> The strategy names three pillars: UAP investigations, cryptid encounters and field reports. Each gets one full episode and one short clip, so a new visitor can sample SOR in under ten minutes. Match these to the YouTube homepage shelves.')}
  <div class="head"><div><h2>New here? Pick a rabbit hole</h2><p class="soft">Start with a full conversation, or a clip if you only have a few minutes.</p></div></div>
  <div class="paths">{paths}</div>
</div></section>

<section class="band" id="episodes"><div class="wrap">
  {note('<b>Replays by subject.</b> Today’s replay grid shows the six newest videos, with no way to filter. Here each card names the guest and topic in plain words. The Tom King card opens the sample episode page.')}
  <div class="head"><h2>Shows you may have missed</h2><div class="chips" role="group" aria-label="Filter by subject"><button data-f="all" aria-pressed="true">All</button><button data-f="ufo" aria-pressed="false">UFOs</button><button data-f="cryptid" aria-pressed="false">Cryptids</button><button data-f="ghost" aria-pressed="false">Hauntings</button></div></div>
  <div class="eps" id="eps"></div>
</div></section>

<section class="band host"><div class="wrap">
  <div class="txt">
    {note('<b>The promise, in one place.</b> This uses the strategy’s editorial promise and the site’s own host bios. The artwork is SOR’s current background image, which the live site hides behind a dark overlay. Element 115 and UFO Maxx are left out: the channel description lists them as weekly, but the newest episodes we found are over a year old.')}
    <h2>Dave Scott asks what they saw, then where to look next</h2>
    <p>Dave has more than 20 years in radio, a journalist’s habit of asking the next question, and encounters of his own. He started Spaced Out Radio in 2014 to put witnesses, investigators and experiencers on the air.</p>
    <div class="crew"><div><img src="assets/fylth-work.jpg" alt="" style="object-position:50% 70%"><p><b class="vh">Dirty Fylth</b><h3>Dirty Fylth</h3>Draws a new cryptid cartoon live every Saturday with Foxx Vegas.</p></div>
    <div><img src="assets/lee.jpg" alt="Lee Strauss"><p><h3>Lee Strauss</h3>Films the night sky and founded a UFO field team in Washington State.</p></div></div>
  </div>
  <img class="dave" src="assets/dave.webp" alt="Dave Scott, host of Spaced Out Radio" width="800" height="804">
</div></section>

<section class="band light" id="radio"><div class="wrap">
  {note('<b>A station directory that can grow.</b> AM 1150 Kelowna is added; it is announced on the homepage but missing from the directory. Only Sauga 960’s airtime could be confirmed, from its own published schedule. The other seven need a carriage check. On the live page, three logos (1340 AM, WQVZ, X94) link to a different station’s site, and the Stitcher and Google Podcasts links go to services that have closed.')}
  <div class="head"><div><h2>Hear it on the radio</h2><p class="soft">Eight stations in Canada and the United States carry the show.</p></div></div>
  <ul class="stations">{stations}</ul>
  <div class="apps"><div><h3>Or take it with you</h3><p>Every weeknight show is also a podcast.</p><div class="row">{apps}</div></div>
  <div><h3>Run a station?</h3><p>Get a sample show, program clock and delivery details, and run a 30-day trial.</p><a class="btn dark" href="https://spacedoutradio.com/contact/">Ask for the station kit</a></div></div>
</div></section>

<section class="band club" id="club"><div class="wrap">
  <img class="owl" src="assets/logo.png" alt="">
  <div>{note('<b>Membership gets its own offer.</b> The three benefits are the strategy’s proposals, not current Patreon perks. Pick what the team can deliver every month before this goes live. The $5 price comes from the on-screen ticker in a March 2026 broadcast; confirm it.')}
  <h2>Join the Space Travelers Club</h2>
  <ul><li><b>Monthly aftershow</b>Stay on with Dave and a guest once the broadcast ends.</li><li><b>Early event access</b>First chance at events such as Cari-BOO-Con.</li><li><b>Case-notes briefing</b>What we’re following up on, and what we still don’t know.</li></ul>
  <div class="acts"><a class="btn" href="{PAT}">Join on Patreon from $5 a month</a></div></div>
</div></section>

<section class="band"><div class="wrap">
  {note('<b>Shop and events move down.</b> They still earn a place, but no longer compete with the next show at the top. Advertise, Contact, Fan Zone, News Wire, Bumblefoot and Fylth move to the footer, which cuts the main menu from 11 items to 5.')}
  <div class="more"><div><h2>From the shop</h2><div class="shop">{shop}</div></div>
  <div><h2>Meet us in person</h2><div class="event"><img src="assets/cariboocon.jpg" alt="Cari-BOO-Con 2027 poster"><div><h3>Cari-BOO-Con 2027</h3><p class="soft">September 10 to 12, 2027</p><a class="link" href="#signup">Email me event news</a></div></div></div></div>
</div></section>
</main>
'''+FOOT+rev(True)

ep=head('The sky is filled with UFOs: Tom King on Spaced Out Radio','Phoenix Lights witness Tom King joins Dave Scott to talk about 30 years of filming the Arizona sky.')+top('index.html')+f'''<main id="main"><div class="wrap">
<p class="crumb"><a href="index.html#episodes">Episodes</a></p>
{note('<b>One sourced page per priority episode.</b> The strategy asks for a searchable page with a summary, sources, key timestamps and ways to watch or listen. It is also where the weekly email and YouTube descriptions should link.')}
<div class="ep"><div>
  <a class="art" href="{YT}Uqt52zb1DUw"><img src="assets/yt-Uqt52zb1DUw.jpg" alt="Tom King, UFOs in the Sky"><b>3 hr 3 min</b></a>
  <h1>The sky is filled with UFOs, with Tom King</h1>
  <p class="soft">Broadcast Tuesday, December 8, 2026</p>
  <p style="margin-top:16px;font-size:18px">Tom King filmed some of the most widely seen footage of the Phoenix Lights. He has been watching the Arizona sky since 1995, and now does it with 4K cameras, all-sky monitoring and radiation sensors. He tells Dave what he saw in 1997 and what his equipment has picked up since.</p>
  <div class="acts"><a class="btn" href="{YT}Uqt52zb1DUw">Watch the full show</a><a class="link" href="{APPS[1][1]}">Listen on Spotify</a><a class="link" href="{APPS[0][1]}">Listen on Apple Podcasts</a></div>
</div>
<div class="side"><div><h2>Jump to a topic</h2>
  {note('Timecodes are left blank because no transcript was available to check them against. The producer fills them in within 24 hours of broadcast.')}
  <ul class="times"><li><b>--:--</b><span>March 13, 1997: what Tom saw</span></li><li><b>--:--</b><span>Filming the lights</span></li><li><b>--:--</b><span>Inside his home UFO lab</span></li><li><b>--:--</b><span>Sorting aircraft from anomalies</span></li><li><b>--:--</b><span>Listener questions</span></li></ul></div>
  <div class="mint">{sign(2,'Get the next case by email')}</div></div>
</div></div>
<section class="band light"><div class="wrap">
  {note('<b>Claims and records side by side.</b> The strategy says to separate what a witness says from what records corroborate. This turns that rule into a layout the team can reuse. This draft text needs editorial sign-off, and the show itself should be checked for exact claims.')}
  <h2>The case so far: the Phoenix Lights</h2>
  <div class="proof"><div><h3>What Tom says</h3><ul><li>He saw the lights himself on March 13, 1997.</li><li>He recorded them on video, and the footage has been widely shared.</li><li>He has kept recording unusual activity over Arizona since.</li></ul></div>
  <div><h3>What’s on record</h3><ul><li>Many people across Arizona reported lights that night.</li><li>In July 1997 the military said the lights were flares dropped by A-10 aircraft on a training exercise.</li><li>The aircraft were linked to the Maryland Air National Guard.</li></ul></div>
  <div><h3>What’s still disputed</h3><ul><li>Many witnesses said the lights didn’t look like flares.</li><li>Accounts describe two separate events that evening, and the flares are usually tied to the later one.</li></ul></div></div>
  <div class="src"><div><h3>Sources</h3><ol><li><a href="https://www.deseret.com/1997/7/26/19325702/flares-not-ufos-caused-light-show-military-says">Flares, not UFOs, caused light show, military says</a>, Deseret News, July 26, 1997</li><li><a href="https://www.phoenixnewtimes.com/news/the-phoenix-lights-are-no-mystery-6661825">The 1997 “Phoenix Lights” are no mystery</a>, Phoenix New Times</li><li><a href="{YT}Uqt52zb1DUw">Episode description and guest biography</a>, Spaced Out Radio</li></ol></div>
  <div><h3>Were you there?</h3><p style="margin:10px 0 16px">Tell us what you saw, or send a correction. We ask before sharing anything that identifies you.</p><a class="btn dark" href="https://spacedoutradio.com/contact/">Send a report</a></div></div>
</div></section>
<section class="band"><div class="wrap"><div class="head"><h2>More UFO cases</h2><a class="link" href="index.html#episodes">All episodes</a></div><div class="eps">
'''+''.join(f'<a href="{YT}{i}"><div class="art"><img src="assets/yt-{i}.jpg" alt="" loading="lazy"></div><h3>{t}</h3><p>{g}</p></a>' for i,t,g in [('tHxSZfQFPOA','Canada’s growing interest in UFOs','Victor Viggiani, Dec 14'),('kXjUlLDO5N8','The top UFO stories of 2026','Courtney Marchesani, Dec 9'),('NbM1QCBRS9c','This guy films the unexplained','Tim Seanor, Nov 27'),('6JnyC0qGFFY','Jim Goodall on Bob Lazar and Area 51','Clip, 7 min')])+'''</div></div></section>
</main>
'''+FOOT+rev(False)
# fix crew markup: headings sit outside paragraphs
index=index.replace('<p><b class="vh">Dirty Fylth</b><h3>Dirty Fylth</h3>Draws','<p><h3>Dirty Fylth</h3>Draws')
import re
index=re.sub(r'<p><h3>(.*?)</h3>(.*?)</p>',r'<section><h3>\1</h3>\2</section>',index)
import os
D=os.path.dirname(os.path.abspath(__file__))
css=open(D+'/site.css',encoding='utf-8').read();js=open(D+'/site.js',encoding='utf-8').read()
index,ep=[x.replace('CSS_HERE',css).replace('JS_HERE',js) for x in (index,ep)]
import base64,json,mimetypes
def uri(n):
    t={'webp':'image/webp','woff2':'font/woff2'}.get(n.rsplit('.',1)[1]) or mimetypes.guess_type(n)[0]
    return f"data:{t};base64,"+base64.b64encode(open(D+'/assets/'+n,'rb').read()).decode()
dyn=sorted(set([f'yt-{i}.jpg' for i in re.findall(r"(?:id:|\n  \[)'([\w-]{11})'",js)]+['fylth.jpg','dave-am1150.jpg']))
for name,h in (('index',index),('episode',ep)):
    h=h.replace('PIC_HERE',json.dumps({n:uri(n) for n in dyn}) if name=='index' else '{}')
    h=re.sub(r'assets/([\w.-]+)',lambda m:uri(m[1]),h)
    open(f'{out}/{name}.html','w',encoding='utf-8').write(h)
print(dyn)
