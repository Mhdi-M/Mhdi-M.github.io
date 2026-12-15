#!/usr/bin/env python3
"""Builds the static pages of the site. Edit content here, then run: python3 build.py
(The generated .html files are plain HTML and can also be edited directly.)"""
import os, html

LINKS = {
  'email': 'S.MehdiMoosaviun1@gmail.com',
  'linkedin': 'https://www.linkedin.com/in/s-mehdi-moosaviun-5ab281223/',
  'github': 'https://github.com/itsSMehdiM',
  'github2': 'https://github.com/Mhdi-M',
  'scholar': 'https://scholar.google.com/citations?user=ntRjmLoAAAAJ&hl=en',
  'paper': 'https://www.sciencedirect.com/search?qs=Bluetooth%20low%20energy%20for%20indoor%20positioning%3A%20Challenges%2C%20algorithms%20and%20datasets',
  'packparser': 'https://github.com/Mhdi-M/pack-parser',
  'swmotion': 'https://sw-motion.cn/',
  'tonb': '',   # add TonbSoftware's website here when known, e.g. 'https://...'
  'iust': 'https://www.iust.ac.ir/en',
  'sanaz': 'https://sanazmotie.github.io/',
  'arian': 'https://www.linkedin.com/in/arian-hajizadeh/',
  'erfan': 'https://www.linkedin.com/in/erfan-riazati/',
  'lenna': 'https://github.com/Lenna-Robotics-Research-Lab/Lenna-Mobile-Robot-ONE',
}
E = html.escape
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
EXT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
DL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>'

def co(name, url):  # company name, linked when a URL is known
    return f'<a href="{url}">{E(name)}</a>' if url else E(name)

NAV = [('index.html','Home'),('about.html','About'),('research.html','Research'),('projects.html','Projects'),('experience.html','Experience'),('competitions.html','Competitions')]

def page(fname, title, desc, body, active=None, search=''):
    p = '../' if '/' in fname else ''
    slug = fname[:-5].replace('/', '-')
    nav = ''.join(f'<a href="{p}{h}"{" aria-current=page" if h==active else ""}>{t}</a>' for h,t in NAV)
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="{E(search or 'Multi-page personal portfolio website of a control and robotics engineer, with pages for research, projects, experience and robotics competitions. Dark plum and garnet hero sections with live robotics and control animations, light content sections with photo cards and galleries.')}">
<meta name="description" content="{E(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Schibsted+Grotesk:wght@500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}css/style.css">
<script>try{{var t=localStorage.getItem("theme");if(!t)t=matchMedia("(prefers-color-scheme:dark)").matches?"dark":"light";document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%238e2443'/%3E%3Ctext x='16' y='22' font-family='Arial' font-weight='700' font-size='15' fill='white' text-anchor='middle'%3EMM%3C/text%3E%3C/svg%3E">
</head>
<body data-page="{slug}">
<canvas id="bg-art" aria-hidden="true"></canvas>
<header class="top"><div class="w">
 <a class="logo" href="{p}index.html"><i>MM</i>Mehdi Moosaviun</a>
 <div class="tools">
  <nav class="nav" aria-label="Main">{nav}<a class="cta" href="#contact">Contact</a></nav>
  <button class="theme" type="button" aria-label="Switch to dark theme" title="Switch colour theme"><svg class="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.8 13.2A8.6 8.6 0 1 1 10.8 3.2a6.8 6.8 0 0 0 10 10Z"/></svg><svg class="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2v2.6M12 19.4V22M2 12h2.6M19.4 12H22M4.9 4.9l1.9 1.9M17.2 17.2l1.9 1.9M19.1 4.9l-1.9 1.9M6.8 17.2l-1.9 1.9"/></svg></button>
  <button class="menu" aria-label="Open menu" aria-expanded="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
 </div>
</div></header>
<main>
{body.replace("{P}", p)}
</main>
{footer(p)}
<dialog class="lb" aria-label="Photo viewer"><button class="x" aria-label="Close">×</button><img alt=""><p></p></dialog>
<script src="{p}js/bg-art.js"></script>
<script src="{p}js/main.js"></script>
</body>
</html>'''
    os.makedirs(os.path.dirname(fname) or '.', exist_ok=True)
    open(fname, 'w').write(doc)

def footer(p):
    L = LINKS
    return f'''<footer class="foot" id="contact"><div class="w">
 <p class="sub">Contact</p>
 <h2>Working on estimation, control or robotics? Let's talk.</h2>
 <a class="mail" href="mailto:{L['email']}">{L['email']}</a>
 <div class="btns dark" style="background:none"><a class="btn solid" href="{L['linkedin']}">LinkedIn {EXT}</a><a class="btn" href="{L['scholar']}">Google Scholar {EXT}</a><a class="btn" href="{p}assets/Mehdi-Moosaviun-CV.pdf">Download CV {DL}</a></div>
 <div class="cols">
  <div><b>Pages</b>{''.join(f'<a href="{p}{h}">{t}</a>' for h,t in NAV)}</div>
  <div><b>Featured work</b><a href="{p}projects/aeb-adas.html">ADAS and AEB</a><a href="{p}projects/pack-parser.html">Pack Parser</a><a href="{p}projects/ble-robot.html">BLE positioning robot</a><a href="{p}projects/tnbot.html">TNBot warehouse robot</a></div>
  <div><b>Profiles</b><a href="{L['linkedin']}">LinkedIn</a><a href="{L['github']}">GitHub (itsSMehdiM)</a><a href="{L['github2']}">GitHub (Mhdi-M)</a><a href="{L['scholar']}">Google Scholar</a></div>
  <div><b>Places</b><a href="{L['swmotion']}">SoftwareMotion Co.</a>{f'<a href="{L["tonb"]}">TonbSoftware</a>' if L['tonb'] else ''}<a href="{L['iust']}">IUST</a><a href="{L['paper']}">Paper on ScienceDirect</a></div>
 </div>
 <small>© <span id="yr">2026</span> S. Mehdi Moosaviun</small>
</div></footer>'''

def gal(items, P='{P}'):
    return '<div class="gal">' + ''.join(f'<button class="{c} reveal" data-d="{i*60}"><img src="{P}assets/img/{f}" alt="{E(a)}" loading="lazy"></button>' for i,(f,a,c) in enumerate(items)) + '</div>'

def _svg_alt(img):
    """Return the cover SVG's own aria-label so the card image gets a real alt text."""
    if not img or not img.endswith('.svg'):
        return None
    try:
        s = open(os.path.join('assets', 'img', img), encoding='utf-8').read()
    except OSError:
        return None
    key = 'aria-label="'
    i = s.find(key)
    if i < 0:
        return None
    j = s.find('"', i + len(key))
    return html.unescape(s[i + len(key):j]) if j > i else None

def card(href, img, meta, title, text, more='Read the case study', cat='', video=None, d=0, alt=None):
    if alt is None:
        alt = title
    media = (f'<div class="media"><video src="{{P}}assets/video/{video}" poster="{{P}}assets/img/{img}" muted loop playsinline autoplay preload="metadata"></video></div>' if video
             else f'<div class="media"><img src="{{P}}assets/img/{img}" alt="{E(alt)}" loading="lazy"></div>' if img else '')
    tag = 'a' if href else 'div'
    hr = f' href="{href}"' if href else ''
    mo = f'<span class="more">{more} {ARROW}</span>' if href else ''
    dc = f' data-cat="{cat}"' if cat else ''
    return f'<{tag} class="card reveal"{hr}{dc} data-d="{d}">{media}<div class="body"><span class="meta">{E(meta)}</span><h3>{E(title)}</h3><p>{E(text)}</p>{mo}</div></{tag}>'

L = LINKS

# ---------------- Shared blocks (used on Home and on their own pages) ----------------
PUBS = f'''<ul class="rows">
  <li class="reveal"><span class="when">2025<br><span class="tag" style="margin-top:8px">IF 11.5</span></span><div><h3 style="font-size:22px">Bluetooth Low Energy for indoor positioning: challenges, algorithms and datasets</h3>
   <div class="org" style="color:var(--mute)">M. Ghaemifar, <a href="{L['sanaz']}">S. Motie</a>, <b style="color:var(--ink)">S. M. Moosaviun</b>, Y. Nemati, S. Ebadollahi</div>
   <p><i>Automation in Construction</i>, Elsevier. A survey of BLE-based indoor positioning systems: how the technology evolved, the core challenges BLE localisation faces, and the range of algorithms and datasets proposed to solve them.</p>
   <div class="btns"><a class="btn" href="{L['paper']}">Read on ScienceDirect {EXT}</a></div></div></li>
  <li class="reveal"><span class="when">In preparation</span><div><h3 style="font-size:22px">Ultra-wideband indoor positioning systems: methods and applications</h3>
   <div class="org" style="color:var(--mute)">M. Ghaemifar, <b style="color:var(--ink)">S. M. Moosaviun</b>, <a href="{L['sanaz']}">S. Motie</a>, N. Shenavar, S. Ebadollahi</div>
   <p>Under revision, to be submitted.</p></div></li>
 </ul>'''
H = '<span style="color:var(--garnet2);font-weight:700">Head TA</span>'
courses = [('Linear Control Systems','TA',f'Spring 2024, Fall 2024 {H}, Spring 2025 {H}'),('Electrical Circuits II','TA',f'Spring 2024 {H}, Fall 2024 {H}, Spring 2025 {H}'),('Linear Algebra','TA',f'Fall 2023 {H}, Fall 2024'),('Linear Control Systems Lab','Lab assistant','Fall 2024, Spring 2025'),('Industrial Control Lab','Instructor','Fall 2024'),('Instrumentation','TA','Spring 2025'),('Industrial Networks','TA','Fall 2024'),('Signals and Systems','TA','Spring 2024'),('Logic Circuits','TA','Spring 2023')]
TEACH = f'''<section class="sec"><div class="w split" style="align-items:start;grid-template-columns:minmax(0,3fr) minmax(0,2fr)">
 <div class="reveal"><p class="sub">Teaching at IUST</p><h2 style="margin-bottom:28px">Nine courses, five semesters</h2>
  <div style="overflow-x:auto"><table class="ct"><thead><tr><th>Course</th><th>Role</th><th>Semesters</th></tr></thead><tbody>{''.join(f'<tr><td>{E(a)}</td><td>{E(b)}</td><td>{c}</td></tr>' for a,b,c in courses)}</tbody></table></div>
  <p style="font:500 14px/1.4 var(--h);color:var(--mute);margin-top:12px">{H} marks semesters where I coordinated the course's team of teaching assistants.</p></div>
 <div class="reveal" data-d="100"><p class="sub">Workshops I taught</p>
  <ul class="rows">{''.join(f'<li style="grid-template-columns:1fr;padding:18px 0"><div><h3>{E(a)}</h3><div class="org" style="color:var(--mute)">{E(b)}</div></div></li>' for a,b in [('IoT course','Under licence of IEEE, summer 2024'),('MATLAB and Simulink bootcamp','Spring 2024'),('Python and libraries bootcamp','Winter 2023'),('Using AI in control','Webinar, fall 2023')])}</ul>
  <p class="sub" style="margin-top:36px">Outside the university</p>
  <ul class="rows">{''.join(f'<li style="grid-template-columns:1fr;padding:18px 0"><div><h3>{E(a)}</h3><div class="org" style="color:var(--mute)">{E(b)}</div></div></li>' for a,b in [('Robotics teacher','Novin Zehn Robotic Academy, Tehran, summer 2024'),('Mathematics and physics teacher','Khourshid Institute, Khuzestan, 2020 to 2022'),('Volunteer tutor','Maths and physics for underprivileged students, Behbahan, 2020 to 2023')])}</ul></div>
</div></section>
<style>.ct{{width:100%;border-collapse:collapse;font:500 15px/1.45 var(--h);background:var(--paper);border-radius:16px;overflow:hidden;box-shadow:0 0 0 1px var(--line)}}.ct th{{text-align:left;color:var(--mute);font-weight:600;padding:14px 16px;background:var(--th-bg)}}.ct td{{padding:14px 16px;border-top:1px solid var(--line);vertical-align:top}}.ct td:first-child{{font-weight:700}}@media(max-width:600px){{.ct{{font-size:14px}}.ct th,.ct td{{padding:12px 10px}}}}</style>'''
events = [
 ('Sep 2026','Roobyan and FIRA robotic competition','Shiraz · Referee and technical committee','Refereeing runs and supporting teams at the 2026 Roobyan and FIRA competition, organised by the Iran FIRA Regional Chapter.',[('roobyan-1.jpg','Robots and certificates at the Roobyan competition, Shiraz','wide'),('roobyan-2.jpg','Team robots lined up for judging','tall')]),
 ('Apr 2025','FIRA RoboWorld Cup 2025','Tehran · Technical committee and referee','Member of the technical committee for the Mission Impossible League (and the Smart Home League): helping teams assemble their robots, giving technical support, and refereeing the races.',[('fira-2025-group.jpg','The FIRA RoboWorld Cup 2025 technical committee','wide'),('fira-mission-impossible.jpg','Mission Impossible League at FIRA RoboWorld Cup',''),('fira-2025-hall.jpg','FIRA 2025 team in the main hall',''),('fira-judging.jpg','Reviewing a team’s work',''),('fira-referee.jpg','Refereeing at FIRA 2025',''),('fira-team.jpg','With the league’s committee','')]),
 ('2024 – 2025','Z-Tech AI and Robotics competitions','Tehran · Technical committee','Technical committee for the 2024 and 2025 editions, held under licence of FIRA Canada.',[('ztech.jpg','The Z-Tech competition committee','full')]),
 ('Fall 2024','Tech-Olympics 2024','Tehran · Technical committee','Technical committee for the Technology Olympics robotics competitions.',[('techolympics-group.jpg','The Tech-Olympics 2024 team','wide'),('techolympics-3.jpg','Scoring a run with a fellow judge',''),('techolympics-1.jpg','At the judges’ table','')]),
]
def COMP(start, white_first=True):
    return ''.join(f"""<section class="sec{' white' if (i%2==0)==white_first else ''}" id="e{i}"><div class="w">
 <div class="head reveal"><div><p class="sub">{E(d)} · {E(w)}</p><h2>{E(t)}</h2><p class="lead">{E(x)}</p></div></div>
 {gal(g)}
</div></section>""" for i,(d,t,w,x,g) in enumerate(events))

# ---------------- Home ----------------
home = f'''
<section class="hero"><div class="w split">
 <div>
  <div style="display:flex;align-items:center;gap:14px;margin-bottom:26px"><img src="{{P}}assets/img/mehdi.jpg" alt="Portrait of Mehdi Moosaviun" width="64" height="64" style="width:64px;height:64px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 3px rgba(255,255,255,.85)"><span style="font:600 15px/1.35 var(--h);color:#e9d4dc">Algorithm and embedded software engineer<br>at <a href="{L['swmotion']}" style="color:#fff">SoftwareMotion</a></span></div>
  <h1>I turn noisy sensors into decisions machines can trust.</h1>
  <p class="lead">I'm Mehdi Moosaviun, a control and robotics engineer. I build state estimation and sensor fusion for driver-assistance systems, and before that I built robots that map Bluetooth signals indoors.</p>
  <div class="btns" style="margin-top:30px"><a class="btn solid" href="{{P}}projects.html">See my projects {ARROW}</a><a class="btn" href="{{P}}assets/Mehdi-Moosaviun-CV.pdf">Download CV {DL}</a></div>
 </div>
 <div class="stage"><canvas id="kf-live" role="img" aria-label="Live animation: noisy sensor readings and a Kalman filter estimate with its uncertainty band"></canvas>
  <div class="cap"><span><b style="background:#8ec5ff"></b>Sensor readings</span><span><b style="background:#fff"></b>Kalman estimate</span><span><b style="background:rgba(255,134,163,.5)"></b>Uncertainty</span></div></div>
</div></section>

<section class="sec white"><div class="w">
 <div class="head reveal"><div><p class="sub">Selected work</p><h2>From test tracks to lab floors</h2></div><a class="btn" href="{{P}}projects.html">All projects {ARROW}</a></div>
 <div class="grid two">
  {card('{P}projects/aeb-adas.html','aeb-test-poster.jpg','SoftwareMotion · 2025 to now','ADAS and automatic emergency braking','Kalman-filter sensor fusion and state estimation for driver assistance, validated in field tests with a soft target.',video='aeb-test.mp4')}
  {card('{P}projects/pack-parser.html','adas-test-screen.jpg','Tool · SoftwareMotion','Pack Parser','Reads ADAS camera recordings without the vendor software, syncs them with MDF4 vehicle data to within a fraction of a km/h, and measures AEB, FCW and LDW timing.',d=80)}
  {card('{P}projects/ble-robot.html','ble-robot-2.jpg','B.Sc. thesis · 2025','BLE indoor positioning robot','A LiDAR robot that drives through a building and records Bluetooth signal strength at every point it knows.',d=0)}
  {card('{P}projects/tnbot.html','tnbot-sim-gazebo.jpg','Internship · TonbSoftware · 2025','TNBot warehouse robot','Perception, navigation and control in ROS 2 for an industrial robot that moves cargo around a warehouse.',d=80)}
 </div>
</div></section>

<section class="sec" id="papers"><div class="w">
 <div class="head reveal"><div><p class="sub">Research</p><h2>Publications</h2></div><a class="btn" href="{L['scholar']}">Google Scholar {EXT}</a></div>
 {PUBS}
</div></section>

{TEACH.replace('<section class="sec">','<section class="sec white">',1)}
<section class="sec" style="padding-bottom:0"><div class="w"><div class="head reveal" style="margin-bottom:0"><div><p class="sub">Robotics competitions</p><h2>On the other side of the robotics arena</h2><p class="lead">Since 2024 I've helped run robotics competitions: writing and checking rules, helping teams get their robots working, and refereeing the runs. Click any photo to enlarge it.</p></div></div></div></section>
{COMP(0, white_first=False)}
'''
page('index.html','S. Mehdi Moosaviun · Control and robotics engineer','Mehdi Moosaviun, control and robotics engineer: ADAS sensor fusion, Kalman filtering, indoor positioning research.',home,'index.html')

# ---------------- About ----------------
skills = [('Programming','Python, C/C++, MATLAB (Simulink and Simscape), PLC, LaTeX'),('Control and estimation','PID, Kalman filtering, sensor fusion, state estimation, Smith predictor'),('Controller boards','Arduino, ESP32, STM32 (ARM), Raspberry Pi, Jetson Nano'),('Robotics','ROS, ROS 2, RViz, Gazebo, Webots, LiDAR'),('Vision and ML','YOLOv8, OpenCV, KNN, image processing'),('Tools','Altium Designer, SolidWorks, Visual Studio, ISPSoft, Git, GitHub, GitLab')]
certs = [('cert-intermediate-python','Intermediate Python','DataCamp','2024'),('cert-intro-python','Introduction to Python','DataCamp','2024'),('cert-simscape-onramp','Simscape Onramp','MathWorks','2024'),('cert-yolov8-udemy','Deep learning recognition using YOLOv8','Udemy','2024'),('cert-image-processing-python','Image processing in Python','DataCamp','2024'),('cert-foundations-git','Foundations of Git','DataCamp','2024'),('cert-github-concepts','GitHub Concepts','DataCamp','2024'),('cert-intro-numpy','Introduction to NumPy','DataCamp','2024'),('cert-understanding-ml','Understanding machine learning','DataCamp','2024'),('cert-prompt-engineering','Understanding prompt engineering','DataCamp','2024'),('cert-effective-leadership','Effective Leadership','HP LIFE','2024'),('cert-success-mindset','Success Mindset','HP LIFE','2024'),('cert-presenting-data','Presenting Data','HP LIFE','2024'),('cert-supervised-ml','Supervised machine learning: regression and classification','DeepLearning.AI','2023'),('cert-neural-networks-dl','Neural networks and deep learning','DeepLearning.AI','2023'),('cert-iot-embedded','Introduction to the Internet of Things and embedded systems','UC Irvine','2023'),('cert-matlab-onramp','MATLAB Onramp','MathWorks','2023'),('cert-intro-ai','Introduction to artificial intelligence','IBM','2023'),('cert-crash-course-python','Crash course on Python','Google','2023'),(None,'IELTS Academic: overall band 7.0 (C1)','British Council / IDP / Cambridge','2025')]
def certcard(i, x):
    slug, t, o, y = x
    d = f'data-d="{i%3*60}"'
    body = f'<div class="body"><span class="meta">{E(o)} · {y}</span><h3 style="font-size:17px">{E(t)}</h3></div>'
    if not slug:
        return f'<div class="card reveal" {d}>{body}</div>'
    return (f'<button type="button" class="card cert reveal" {d} data-lb="{{P}}assets/img/certs/{slug}.jpg" data-cap="{E(t)} · {E(o)}, {y}">'
            f'<div class="media"><img src="{{P}}assets/img/certs/{slug}.jpg" alt="Certificate: {E(t)}, {E(o)} {y}" loading="lazy" style="object-fit:contain"></div>{body}</button>')
loop = '''<svg viewBox="0 0 760 300" role="img" aria-label="Animated feedback control loop: reference, controller, plant, sensor and estimator, with signals flowing around the loop" style="width:100%;height:auto">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#d9bfca"/></marker></defs>
<g fill="none" stroke="#d9bfca" stroke-width="2" marker-end="url(#ah)">
<path id="w1" d="M30 110H112"/><path id="w2" d="M148 110H238"/><path id="w3" d="M378 110H468"/><path id="w4" d="M608 110H728"/>
<path id="w5" d="M668 110V230H608"/><path id="w6" d="M468 230H378"/><path id="w7" d="M238 230H130V128"/></g>
<g font-family="Schibsted Grotesk,sans-serif" font-weight="700" text-anchor="middle">
<circle cx="130" cy="110" r="18" fill="#1d1018" stroke="#ff86a3" stroke-width="2"/><text x="130" y="116" fill="#fff" font-size="18">Σ</text>
<rect x="238" y="80" width="140" height="60" rx="12" fill="#2a1520" stroke="#ff86a3" stroke-width="2"/><text x="308" y="107" fill="#fff" font-size="16">Controller</text><text x="308" y="126" fill="#d9bfca" font-size="12" font-weight="500">PID, MPC</text>
<rect x="468" y="80" width="140" height="60" rx="12" fill="#2a1520" stroke="#fff" stroke-width="2"/><text x="538" y="107" fill="#fff" font-size="16">Plant</text><text x="538" y="126" fill="#d9bfca" font-size="12" font-weight="500">robot, vehicle, motor</text>
<rect x="468" y="200" width="140" height="60" rx="12" fill="#2a1520" stroke="#8ec5ff" stroke-width="2"/><text x="538" y="227" fill="#fff" font-size="16">Sensors</text><text x="538" y="246" fill="#d9bfca" font-size="12" font-weight="500">LiDAR, camera, BLE</text>
<rect x="238" y="200" width="140" height="60" rx="12" fill="#2a1520" stroke="#8ec5ff" stroke-width="2"/><text x="308" y="227" fill="#fff" font-size="16">Estimator</text><text x="308" y="246" fill="#d9bfca" font-size="12" font-weight="500">Kalman filter</text>
<text x="40" y="98" fill="#d9bfca" font-size="13" font-weight="500" text-anchor="start">goal</text><text x="720" y="98" fill="#d9bfca" font-size="13" font-weight="500" text-anchor="end">output</text><text x="118" y="150" fill="#d9bfca" font-size="14">−</text></g>
<g><circle r="5" fill="#ff86a3"><animateMotion dur="1s" repeatCount="indefinite" begin="0s"><mpath href="#w1"/></animateMotion></circle>
<circle r="5" fill="#ff86a3"><animateMotion dur="1.2s" repeatCount="indefinite" begin=".3s"><mpath href="#w2"/></animateMotion></circle>
<circle r="5" fill="#fff"><animateMotion dur="1.2s" repeatCount="indefinite" begin=".6s"><mpath href="#w3"/></animateMotion></circle>
<circle r="5" fill="#fff"><animateMotion dur="1.4s" repeatCount="indefinite" begin=".2s"><mpath href="#w4"/></animateMotion></circle>
<circle r="5" fill="#8ec5ff"><animateMotion dur="1.4s" repeatCount="indefinite" begin=".9s"><mpath href="#w5"/></animateMotion></circle>
<circle r="5" fill="#8ec5ff"><animateMotion dur="1.2s" repeatCount="indefinite" begin=".4s"><mpath href="#w6"/></animateMotion></circle>
<circle r="5" fill="#8ec5ff"><animateMotion dur="1.4s" repeatCount="indefinite" begin=".7s"><mpath href="#w7"/></animateMotion></circle></g></svg>'''
about = f'''
<section class="hero"><div class="w split">
 <div><div class="crumbs"><a href="{{P}}index.html">Home</a><span>/</span><span>About</span></div>
  <h1>Engineer, researcher, teacher.</h1>
  <p class="lead">Electrical engineer specialising in control systems and robotics, working where theory has to survive real hardware: noisy sensors, drifting clocks, and robots that don't drive where you told them to.</p></div>
 <div class="stage" style="max-width:440px;justify-self:end"><img src="{{P}}assets/img/mehdi-desk.jpg" alt="Mehdi working at a competition desk" style="width:100%;aspect-ratio:4/5;object-fit:cover"></div>
</div></section>

<section class="sec white"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">My story</p><h2>From Khuzestan to ADAS engineering</h2></div>
 <div class="reveal" data-d="100" style="font-size:18px">
  <p>I grew up in Khuzestan, studied mathematics and physics at SAMPAD, Iran's school for exceptional talents, and went on to study electrical engineering at Iran University of Science and Technology (IUST) in Tehran.</p>
  <p>At IUST I specialised in control. I joined the Controls and Artificial Intelligence Lab under Dr. Saeed Ebadollahi, where I worked on robotics and computer vision for indoor positioning, managed the lab's projects, and co-authored two papers. My B.Sc. thesis was a LiDAR robot that collects Bluetooth signal data across a building.</p>
  <p>Along the way I interned on instrumentation and control at Maroon Dam Company and on the TNBot warehouse robot at TonbSoftware. Since September 2025 I've been an algorithm and embedded software engineer at <a href="{L['swmotion']}">SoftwareMotion</a>, building Kalman-filter-based sensor fusion and state estimation for ADAS.</p>
  <p>I also love teaching. I've assisted or taught nine university courses, often as head TA, and I help run robotics competitions as a judge and referee.</p>
 </div>
</div></section>

<section class="sec dark"><div class="w">
 <div class="head reveal"><div><p class="sub">How I think</p><h2>Every problem is a feedback loop</h2><p class="lead">Measure, estimate what's really happening, decide, act, and measure again. Most of my work lives in the bottom half of this loop: turning imperfect sensor data into an estimate a controller can trust.</p></div></div>
 <div class="stage reveal" style="padding:clamp(16px,3vw,36px)">{loop}</div>
</div></section>

<section class="sec"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">Education</p><h2>B.Sc. Electrical Engineering, IUST</h2>
  <p class="lead" style="margin-top:16px">Control, Iran University of Science and Technology, Tehran, 2020 to 2025. Thesis on BLE indoor positioning with a LiDAR robot, supervised by Dr. Saeed Ebadollahi.</p>
  <p style="color:var(--mute)">Languages: English (IELTS 7), Persian, Arabic.</p></div>
 <figure class="reveal" data-d="100" style="margin:0"><img src="{{P}}assets/img/graduation.jpg" alt="Graduation session at IUST" style="border-radius:20px;width:100%"><figcaption style="font:500 14px/1.4 var(--h);color:var(--mute);margin-top:10px">Graduation session at IUST.</figcaption></figure>
</div></section>

<section class="sec white"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">Diploma</p><h2>High school: mathematics and physics at SAMPAD</h2>
  <p class="lead" style="margin-top:16px">Talayehdaran High School, SAMPAD, Behbahan, 2017 to 2020. Final average 19.74 out of 20.</p></div>
 <div class="reveal" data-d="100" style="font-size:18px">
  <p>Before university I studied at Talayehdaran High School in Behbahan, a SAMPAD school (the National Organization for Development of Exceptional Talents) in the theoretical Mathematics and Physics track, from 2017 to 2020.</p>
  <p>I graduated in 2020 with a final average of 19.74 out of 20. In the national university entrance exam that year I placed in the top 0.1% in mathematics among about 155,000 candidates and the top 0.5% in English among about 100,000, which carried a full scholarship for the B.Sc.</p>
  <span class="tag">Mathematics and physics</span><span class="tag">SAMPAD</span><span class="tag">Average 19.74 / 20</span><span class="tag">Class of 2020</span>
 </div>
</div></section>

<section class="sec white"><div class="w">
 <div class="head reveal"><div><p class="sub">Toolbox</p><h2>Skills</h2></div></div>
 <div class="grid">{''.join(f'<div class="card reveal" data-d="{i%3*70}"><div class="body"><h3>{E(a)}</h3><p>{E(b)}</p></div></div>' for i,(a,b) in enumerate(skills))}</div>
 <div class="head reveal" style="margin-top:80px"><div><p class="sub">Coursework</p><h2>The technical courses that matter most</h2><p class="lead">Ten of the courses that shaped how I work, and what each one left me able to build.</p></div></div>
 <div class="split" style="align-items:start">
  <ul class="reveal" style="list-style:none;padding:0;margin:0">
    <li style="padding:13px 0;border-top:1px solid var(--line)"><b style="font:700 18px/1.3 var(--h);color:var(--ink)">Linear Control Systems</b><br><span style="color:var(--mute)">Classical control: modelling, stability, root locus, Bode and Nyquist, PID design.</span></li>
    <li style="padding:13px 0;border-top:1px solid var(--line)"><b style="font:700 18px/1.3 var(--h);color:var(--ink)">Modern Control</b><br><span style="color:var(--mute)">State space, pole placement, LQR and observers.</span></li>
    <li style="padding:13px 0;border-top:1px solid var(--line)"><b style="font:700 18px/1.3 var(--h);color:var(--ink)">Digital Control Systems</b><br><span style="color:var(--mute)">Discrete-time models, the z-domain and implementing controllers on hardware, with lab.</span></li>
    <li style="padding:13px 0;border-top:1px solid var(--line)"><b style="font:700 18px/1.3 var(--h);color:var(--ink)">Industrial Control</b><br><span style="color:var(--mute)">Process loops, PLC programming and loop tuning, with lab.</span></li>
    <li style="padding:13px 0;border-top:1px solid var(--line)"><b style="font:700 18px/1.3 var(--h);color:var(--ink)">Microcontrollers and Microprocessors</b><br><span style="color:var(--mute)">AVR and ARM architecture, peripherals and embedded C.</span></li>
    <li style="padding:13px 0;border-top:1px solid var(--line)"><b style="font:700 18px/1.3 var(--h);color:var(--ink)">Mechatronics</b><br><span style="color:var(--mute)">Sensors, actuators, motors and system integration.</span></li>
    <li style="padding:13px 0;border-top:1px solid var(--line)"><b style="font:700 18px/1.3 var(--h);color:var(--ink)">Instrumentation and Measurement</b><br><span style="color:var(--mute)">Sensors, transducers and signal conditioning, with lab.</span></li>
    <li style="padding:13px 0;border-top:1px solid var(--line)"><b style="font:700 18px/1.3 var(--h);color:var(--ink)">Signals and Systems</b><br><span style="color:var(--mute)">Fourier and Laplace, LTI systems, filtering and sampling.</span></li>
    <li style="padding:13px 0;border-top:1px solid var(--line)"><b style="font:700 18px/1.3 var(--h);color:var(--ink)">Internet of Things</b><br><span style="color:var(--mute)">ESP32, wireless links and cloud dashboards.</span></li>
    <li style="padding:13px 0;border-top:1px solid var(--line)"><b style="font:700 18px/1.3 var(--h);color:var(--ink)">Electronics II</b><br><span style="color:var(--mute)">Analogue design: amplifiers, op-amps and feedback, with lab.</span></li>
  </ul>
  <figure class="reveal" data-d="100" style="margin:0;align-self:center">
   <img src="{{P}}assets/img/courses-path.svg" alt="Animated diagram of the coursework path: control theory, modelling and simulation, embedded systems, robotics and estimation, vision and machine learning" loading="lazy" style="width:100%;border-radius:20px;display:block">
   <figcaption style="font:500 14px/1.4 var(--h);color:var(--mute);margin-top:10px">Five strands of coursework and the tools each one uses.</figcaption>
  </figure>
 </div>
 <div class="head reveal" style="margin-top:80px"><div><p class="sub">Always learning</p><h2>Certificates and training</h2></div></div>
 <div class="grid certs">{''.join(certcard(i, x) for i, x in enumerate(certs))}</div>
<style>.certs .card.cert{{border:0;padding:0;text-align:left;font:inherit;color:inherit;width:100%;cursor:zoom-in}}.certs .card.cert .media{{background:var(--doc-bg);display:grid;place-items:center}}.certs .card.cert .media img{{padding:10px;object-fit:contain}}.certs .card.cert:hover{{transform:translateY(-6px);box-shadow:0 0 0 1px var(--ring),0 30px 50px -30px rgba(80,20,40,.45)}}</style>
 <p style="color:var(--mute);font-size:15px;margin-top:16px">Click any certificate to enlarge it.</p>
</div></section>

<section class="sec"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">Giving back</p><h2>Volunteering</h2></div>
 <ul class="rows reveal" data-d="100"><li><span class="when">2023 – 2024</span><div><h3>E-Talk seminar series</h3><p>Introduced students to control systems, with the Faculty of Electrical Engineering's scientific association at IUST.</p></div></li>
 <li><span class="when">2020 – 2023</span><div><h3>Maths and physics tutoring</h3><p>Free tutoring for underprivileged students in Behbahan, with a charitable organisation.</p></div></li></ul>
</div></section>
'''
page('about.html','About · S. Mehdi Moosaviun','About Mehdi Moosaviun: education, skills, certificates and story.',about,'about.html')

# ---------------- Research ----------------
research = f'''
<section class="hero"><div class="w split">
 <div><div class="crumbs"><a href="{{P}}index.html">Home</a><span>/</span><span>Research</span></div>
  <h1>Finding things indoors, where GPS can't.</h1>
  <p class="lead">At the Controls and Artificial Intelligence Lab at IUST, I worked on indoor positioning with Bluetooth Low Energy: building a robot to collect the data, and surveying the field to understand what works.</p>
  <div class="btns" style="margin-top:28px"><a class="btn solid" href="{L['scholar']}">Google Scholar {EXT}</a><a class="btn" href="#papers">Publications {ARROW}</a></div></div>
 <div class="stage"><canvas id="lidar" role="img" aria-label="Animation: a robot drives through a floor plan, its LiDAR rays hit the walls, Bluetooth beacons pulse, and it leaves a trail coloured by signal strength"></canvas>
  <div class="cap"><span><b style="background:#8ec5ff"></b>BLE beacons</span><span><b style="background:#ff86a3"></b>LiDAR hits</span><span><b style="background:linear-gradient(90deg,#4fb3ff,#ff5a5a)"></b>Signal strength, weak to strong</span></div></div>
</div></section>

<section class="sec white"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">B.Sc. thesis · 2025</p><h2>Indoor positioning data collection of BLE using a LiDAR-based robot</h2>
  <div class="btns" style="margin-top:26px"><a class="btn solid" href="{{P}}projects/ble-robot.html">Full case study {ARROW}</a></div></div>
 <div class="reveal" data-d="100" style="font-size:18px">
  <p>Bluetooth Low Energy beacons are cheap and easy to install, but their signal strength (RSSI) is noisy, and collecting enough labelled data by hand is slow. I built a mobile robot that does it automatically: it drives through a building, knows where it is from its LiDAR, and records the RSSI of fixed BLE beacons at every point.</p>
  <p>The work covered the robot platform, BLE beacons, ESP32 receivers and a Jetson Nano, simulation to optimise beacon placement, and real-world deployment. The data trained a KNN model for localisation, and a Kalman filter fusing motion and LiDAR data made the estimate more accurate and stable.</p>
  <span class="tag">ROS</span><span class="tag">LiDAR</span><span class="tag">ESP32</span><span class="tag">Jetson Nano</span><span class="tag">KNN</span><span class="tag">Kalman filter</span>
 </div>
</div>
<div class="w" style="margin-top:48px">{gal([('ble-robot-2.jpg','The thesis robot with its LiDAR','wide'),('ble-robot-1.jpg','Top view of the robot',''),('ble-robot-parts.jpg','Building the robot: electronics on the bench',''),('thesis-talk.jpg','Presenting the thesis',''),('thesis-defense.jpg','Thesis defense','')])}</div>
</section>

<section class="sec" id="papers"><div class="w">
 <div class="head reveal"><div><p class="sub">Publications</p><h2>Papers</h2></div></div>
 {PUBS}
</div></section>

<section class="sec dark"><div class="w">
 <div class="head reveal"><div><p class="sub">Interests</p><h2>What I want to work on next</h2></div></div>
 <div class="grid">{''.join(f'<div class="card reveal" data-d="{i*70}"><div class="body"><h3>{a}</h3><p>{b}</p></div></div>' for i,(a,b) in enumerate([('State estimation','Kalman filtering and sensor fusion for vehicles and robots, where every estimate needs an honest uncertainty.'),('Robotics','Localisation, navigation and control for mobile robots, from simulation in Gazebo to real hardware.'),('Learning and vision','Computer vision and machine learning that make perception more robust, combined with model-based control.')]))}</div>
</div></section>
'''
page('research.html','Research · S. Mehdi Moosaviun','Research on BLE indoor positioning, publications and interests.',research,'research.html')

# ---------------- Projects ----------------
P = [
 ('projects/aeb-adas.html','aeb-test-poster.jpg','2025 – now · SoftwareMotion','ADAS and automatic emergency braking','Kalman-filter sensor fusion and state estimation for driver assistance, validated in field tests.','control software','aeb-test.mp4'),
 ('projects/pack-parser.html','adas-test-screen.jpg','2025 – now · SoftwareMotion','Pack Parser','Reads ADAS camera recordings without the vendor software, syncs them with MDF4 vehicle data, and measures AEB, FCW and LDW timing.','software',None),
 ('projects/ble-robot.html','ble-robot-2.jpg','2025 · B.Sc. thesis','BLE indoor positioning robot','A LiDAR robot that collects Bluetooth signal data across a building, with KNN and Kalman filtering.','robotics control',None),
 ('projects/tnbot.html','tnbot-sim-gazebo.jpg','2025 · TonbSoftware','TNBot warehouse robot','ROS 2 perception, navigation and control for an industrial warehouse robot.','robotics',None),
 ('projects/self-balancing-robot.html','self-balancing-robot.svg','Apr – Jun 2024','Self-balancing robot with PID control','Modelling and simulation, PID controller design and a custom PCB for a two-wheeled balancing robot.','control embedded',None),
 (None,'dc-motor-hil.svg','May 2024','DC motor control with hardware in the loop','Speed control of a DC motor with Simulink Desktop Real-Time and an Arduino.','control embedded',None),
 ('projects/aerial-vehicle-detection.html','aerial-vehicle-detection.svg','Apr 2024','Aerial vehicle detection and tracking','Object detection and tracking to identify aerial vehicles, built on YOLOv8.','vision',None),
 ('projects/accident-alert-gps.html','accident-alert-gps.svg','Nov 2023 – Feb 2024','Accident alert and live GPS tracking','An IoT system with ESP32, SIM800L and MPU6050 on ThingsBoard that monitors drivers and sends accident alerts.','embedded',None),
 (L['github']+'/Industrial-Control-Simulink','industrial-controller.svg','Dec 2023 – Jan 2024','Industrial controller simulation','PID tuning and a Smith predictor for a process with dead time, in MATLAB and Simulink.','control',None),
 (L['github']+'/Modern-Control-Simulation','modern-control-paper.svg','2023 – 2024','Modern control: paper simulation','Analysing a research paper on advanced control techniques and reproducing it in MATLAB.','control',None),
 (L['github']+'/Modern-Control-TransferFunction','transfer-function.svg','2023 – 2024','Transfer function analysis','Modelling a transfer function, designing a control strategy and simulating it in MATLAB.','control',None),
 (L['github']+'/Signal-processing','signal-processing.svg','2023','Signal processing for communication','Six MATLAB assignments on signal processing for communication systems.','software',None),
 (None,'stm32-signal-generator.svg','Jun – Jul 2023','Signal generator on STM32','Selectable waveforms, controlled from an LCD menu or serial commands.','embedded',None),
 (None,'hill-cipher.svg','Jun 2023','Hill cipher in Python','Linear-algebra-based encryption and decryption with NumPy.','software',None),
 ('projects/colour-sorting-robot.html','colour-sorting-robot.svg','Mar 2023','Colour-sorting robot','An Arduino robot with a camera that detects coloured circles and adjusts its path to sort them.','robotics vision embedded',None),
]
def pcard(x, i):
    href, img, meta, t, d, cat, vid = x
    if href and href.startswith('projects/'): href = '{P}' + href; more = 'Read the case study'
    elif href: more = 'Code on GitHub'
    else: more = ''
    if not img and not vid:
        n = ['#8e2443','#4b1a33','#6a2140','#3a1428'][i % 4]
        cov = f'<div class="media" style="display:grid;place-items:center;background:radial-gradient(circle at 30% 20%,#b0305a,{n})"><span style="font:800 15px/1.2 var(--h);color:rgba(255,255,255,.9);padding:0 20px;text-align:center">{E(cat.split()[0].capitalize())}</span></div>'
        c = card(href, None, meta, t, d, more, cat, d=i % 3 * 60)
        return c.replace('<div class="body">', cov + '<div class="body">', 1)
    return card(href, img, meta, t, d, more, cat, video=vid, alt=_svg_alt(img) or t, d=i % 3 * 60)
cats = [('all','All'),('robotics','Robotics'),('control','Control'),('embedded','Embedded'),('vision','Vision'),('software','Software')]
projects = f'''
<section class="hero"><div class="w split">
 <div><div class="crumbs"><a href="{{P}}index.html">Home</a><span>/</span><span>Projects</span></div>
  <h1>Projects, from PCBs to vehicles.</h1>
  <p class="lead">Fifteen projects across control, robotics, embedded systems and vision. Eight of them have full case studies.</p></div>
 <div class="stage"><canvas id="pid" role="img" aria-label="Animation: step responses of a control loop becoming smoother as a PID controller is tuned"></canvas></div>
</div></section>
<section class="sec"><div class="w">
 <div class="filters" role="group" aria-label="Filter projects" style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:32px">{''.join(f'<button data-f="{k}" aria-pressed="{str(k=="all").lower()}">{v}</button>' for k,v in cats)}</div>
 <div class="grid">{''.join(pcard(x,i) for i,x in enumerate(P))}</div>
</div></section>
<style>.filters button{{min-height:44px;padding:0 18px;border-radius:999px;border:1.5px solid var(--line);background:var(--paper);font:700 15px/1 var(--h);color:var(--ink);cursor:pointer;transition:background .2s,color .2s,border-color .2s}}.filters button:hover{{border-color:var(--garnet2)}}.filters button[aria-pressed=true]{{background:var(--garnet);border-color:var(--garnet);color:#fff}}</style>
'''
page('projects.html','Projects · S. Mehdi Moosaviun','Control, robotics, embedded and vision projects by Mehdi Moosaviun.',projects,'projects.html')

# ---------------- Case studies ----------------
def case(fname, crumb, title, lead, facts, body, extra=''):
    fx = ''.join(f'<div><span style="display:block;font:600 13px/1.3 var(--h);color:var(--mute-d)">{E(a)}</span><b style="font:700 16px/1.35 var(--h)">{b}</b></div>' for a,b in facts)
    doc = f'''
<section class="hero"><div class="w">
 <div class="crumbs"><a href="{{P}}index.html">Home</a><span>/</span><a href="{{P}}projects.html">Projects</a><span>/</span><span>{E(crumb)}</span></div>
 <h1 style="max-width:14em">{E(title)}</h1>
 <p class="lead">{lead}</p>
 <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:20px;margin-top:40px;padding-top:28px;border-top:1px solid var(--line-d)">{fx}</div>
</div></section>
{body}
<section class="sec white"><div class="w" style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap"><a class="btn" href="{{P}}projects.html">All projects</a>{extra}</div></section>'''
    page(fname, f'{title} · S. Mehdi Moosaviun', lead, doc, 'projects.html')

case('projects/aeb-adas.html','ADAS and AEB','ADAS sensor fusion and automatic emergency braking',
 'At SoftwareMotion I develop algorithms for advanced driver-assistance systems, focusing on Kalman-filter-based sensor fusion and state estimation.',
 [('Company',co('SoftwareMotion Co.',L['swmotion'])),('Role','Algorithm and embedded software engineer'),('When','September 2025 to now'),('Focus','Kalman filtering, sensor fusion, C++')],
 f'''<section class="sec white"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">The problem</p><h2>A car has to know what's ahead, even when every sensor is a little wrong</h2></div>
 <div class="reveal" data-d="100" style="font-size:18px"><p>Driver-assistance functions like automatic emergency braking (AEB) decide in fractions of a second whether to brake. Cameras and other sensors each see the road imperfectly: detections jitter, drop out, and arrive at different times. My work is the estimation layer in between: fusing those measurements with Kalman filters into a stable estimate of where objects are and how they move, so the decision logic can trust it.</p>
 <p>Our team validated an AEB function on a test vehicle at an automotive field-test complex, using a soft target car, as shown in the video below.</p>
 <span class="tag">Kalman filter</span><span class="tag">Sensor fusion</span><span class="tag">State estimation</span><span class="tag">C++</span><span class="tag">ADAS</span></div>
</div></section>
<section class="sec"><div class="w"><div class="head reveal"><div><p class="sub">The functions</p><h2>FCW, AEB and LDW: what each one decides</h2><p class="lead">The three functions share the same inputs: the fused object list, the lane model and the vehicle signals. They differ in the decision they make and in what a test has to measure.</p></div></div>
<div class="grid">{''.join(f'<div class="card reveal" data-d="{i*70}"><div class="body"><span class="meta">{a}</span><h3>{b}</h3><p>{c}</p></div></div>' for i,(a,b,c) in enumerate([('FCW','Forward collision warning','Warns the driver when a collision with the vehicle ahead becomes likely because the time to collision is falling below a threshold. A test measures the lead time between the warning and the driver braking, and the time to collision and gap at the moment of the warning.'),('AEB','Automatic emergency braking','Brakes by itself when the driver does not react in time. A test measures the brake onset delay, the deceleration reached, the time to collision and gap at the start of braking, and whether the car stopped short of the target.'),('LDW','Lane departure warning','Warns when the car is about to cross a lane marking without indicating. A test measures the time and the lateral distance between the warning and the crossing of the line.')]))}</div></div></section>
<section class="sec white"><div class="w"><div class="head reveal"><div><p class="sub">The procedure</p><h2>From a test drive to a verdict</h2><p class="lead">Every run follows the same five steps. The numbers are only comparable because the order never changes.</p></div></div>
<ul class="rows reveal" data-d="100">{''.join(f'<li><span class="when">{a}</span><div><h3>{b}</h3><p>{c}</p></div></li>' for a,b,c in [('1 · Scenario','Define the test','Which function is under test, at which speed, against which target, and what the pass criteria are: thresholds on time to collision, gap and deceleration.'),('2 · Record','Log the run','Each run produces two recordings: what the camera and the perception stack saw (.pack: detections, lanes, ego motion and the AEB and FCW flags) and the vehicle measurements in an ASAM MDF4 file (speed, brake, steering, yaw and accelerations).'),('3 · Synchronise','Put both recordings on one clock','The camera and the vehicle bus each have their own clock. The two are aligned before any number is computed: first by their wall-clock start, then by matching the speed in both recordings and confirming with the moments the car stops and moves off.'),('4 · Extract','Measure the event window','The AEB, FCW and LDW windows are cut out and measured: FCW lead time, brake onset delay, deceleration, time to collision, minimum gap, lane distance and LDW timing.'),('5 · Verdict','Judge and report','Each run is checked against the criteria, the runs are compared side by side, and the results go out as a report with the frames behind every number.')])}</ul></div></section>
<section class="sec dark"><div class="w"><div class="head reveal"><div><p class="sub">Field test</p><h2>AEB test with a soft target</h2></div></div>
 <div class="stage reveal"><video src="{{P}}assets/video/aeb-test.mp4" poster="{{P}}assets/img/aeb-test-poster.jpg" controls muted playsinline preload="metadata" style="width:100%"></video></div>
 <div style="margin-top:28px">{gal([('aeb-test-truck.jpg','Test vehicle and soft target on the test road','wide'),('adas-test-screen.jpg','Reviewing a test drive','tall'),('adas-detection.jpg','Camera perception output during a drive','full')])}</div></div></section>
<section class="sec"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">My work</p><h2>The estimation layer, and the tool that checks it</h2></div>
 <div class="reveal" data-d="100" style="font-size:18px">
  <p>I work on the layer between the sensors and the decision: Kalman-filter-based sensor fusion and state estimation in C++, turning noisy, late and sometimes missing detections into a stable estimate of where objects are and how they move, so that FCW and AEB logic can trust it.</p>
  <p>Our team validated an AEB function on a test vehicle at an automotive field-test complex with a soft target. Seeing how much of a test drive is spent reviewing recordings led me to build Pack Parser, a desktop tool that reads the camera and perception recordings without the vendor software, syncs them with the MDF4 vehicle data and computes the AEB, FCW and LDW metrics against the criteria.</p>
  <div class="btns" style="margin-top:20px"><a class="btn solid" href="{{P}}projects/pack-parser.html">Pack Parser case study {ARROW}</a></div>
  <span class="tag" style="margin-top:20px">Kalman filter</span><span class="tag">AEB</span><span class="tag">FCW</span><span class="tag">LDW</span><span class="tag">Test validation</span>
 </div>
</div></section>''',
 f'<a class="btn solid" href="{{P}}projects/pack-parser.html">Next: Pack Parser {ARROW}</a>')

case('projects/pack-parser.html','Pack Parser','Pack Parser: an ADAS test recording review tool',
 'A Windows desktop application for ADAS test engineers. It reads camera and perception recordings (.pack) without the vendor software, syncs them with ASAM MDF4 vehicle measurements, and turns a test drive into numbers: AEB, FCW and LDW timing, events and reports.',
 [('Built at',co('SoftwareMotion Co.',L['swmotion'])),('Platform','Windows desktop, Python'),('Formats','.pack recordings, ASAM MDF4 (.mf4)'),('Code',f'<a href="{L["packparser"]}" style="color:#fff">GitHub: Mhdi-M/pack-parser</a>')],
 f"""<section class="sec white"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">Why it exists</p><h2>Reviewing a test drive shouldn't depend on a closed tool</h2></div>
 <div class="reveal" data-d="100" style="font-size:18px"><p>After every ADAS test drive, engineers need to see what the camera and perception stack saw at the exact moment the car warned or braked, next to what the vehicle was actually doing. The camera data sits in .pack files from the Matrix Client, and the vehicle signals in ASAM MDF4 files, each with its own clock.</p>
 <p>Pack Parser reads the .pack files on its own, with no Matrix Client and no proprietary SDK: I recovered the protobuf definitions from the client binaries, so every frame decodes into named fields such as 2D and 3D bounding boxes, lanes, ego motion and AEB/FCW flags. Adding an MF4 measurement brings a browser for about 5,000 signals, the AEB, FCW and LDW decision windows, and event export.</p>
 <div class="btns" style="margin-top:20px"><a class="btn solid" href="{L['packparser']}">View on GitHub {EXT}</a></div>
 <span class="tag" style="margin-top:20px">Python</span><span class="tag">Protobuf</span><span class="tag">ASAM MDF4</span><span class="tag">asammdf</span><span class="tag">NumPy</span><span class="tag">MCP</span></div>
</div></section>
<section class="sec dark"><div class="w"><div class="head reveal"><div><p class="sub">Measured, not assumed</p><h2>Synchronisation that works for every file pair</h2><p class="lead">The pack file name and the MF4 header each carry a wall-clock start, which gives a first guess within about one second. Pack Parser then finds the exact offset by matching the vehicle speed in both recordings at 10 ms resolution, and confirms it with the moments the car stops and moves off. A pack and an MF4 from different runs are reported as a mismatch instead of being forced together.</p></div></div>
<div class="grid">{''.join(f'<div class="card reveal" data-d="{i*70}"><div class="body"><h3 style="font-size:clamp(30px,3.4vw,40px);font-weight:800">{a}</h3><p>{b}</p></div></div>' for i,(a,b) in enumerate([('0.19–0.41 km/h','Speed residual after syncing the five reference recordings, with a single clear optimum'),('0.064 km/h','Median difference between the on-screen speed and the MF4, over 4,885 synchronised frames'),('±0.5 s','Stop and start moments must line up in both recordings to confirm the offset')]))}</div></div></section>
<section class="sec"><div class="w"><div class="head reveal"><div><p class="sub">What it does</p><h2>From raw recording to a verdict</h2></div></div>
<div class="grid two">{''.join(f'<div class="card reveal" data-d="{i%2*70}"><div class="body"><span class="meta">{a}</span><h3>{b}</h3><p>{c}</p></div></div>' for i,(a,b,c) in enumerate([('Review','Camera with perception overlay','The camera view with boxes, lanes and projections drawn at the right scale, plus object, bird’s-eye, 3D and odometry views, all on one timeline.'),('Analyse','AEB, FCW and LDW metrics','FCW lead time, brake onset delay, deceleration, time to collision, minimum gap, lane distance and LDW timing, with a verdict against optional criteria.'),('Compare','Runs side by side','Compare several runs with speed traces and cameras aligned at the AEB decision, or get one row per run in a batch dashboard with CSV and HTML export.'),('Automate','Events, exports and agents','Extract every AEB, FCW and LDW event as images with CSV and JSON, save analysis bundles, and drive the whole app through a documented API with 71 methods, also over MCP.')]))}</div></div></section>
<section class="sec white"><div class="w"><div class="head reveal"><div><p class="sub">Screens</p><h2>The tool on screen</h2><p class="lead">Click any screen to enlarge it.</p></div></div>
{gal([('pack-parser/pack-main.jpg','Analysis view: the camera with perception overlays beside the vehicle signals and the timeline','wide'),('pack-parser/pack-graphs.jpg','Signal and sync: vehicle signals aligned with the camera',''),('pack-parser/pack-tests.jpg','Pass/fail panel with the test cases, results and details',''),('pack-parser/pack-setup.jpg','Pack Parser setup: signal and sync, labels and export',''),('pack-parser/pack-multicam.jpg','Multi-view: the same moment shown in a 2x2 grid of views',''),('pack-parser/pack-view.jpg','Reviewing a single frame with lane and object overlays','')])}</div></section>""",
 f'<a class="btn solid" href="{{P}}projects/ble-robot.html">Next: BLE positioning robot {ARROW}</a>')

case('projects/ble-robot.html','BLE positioning robot','A robot that maps Bluetooth signals indoors',
 'My B.Sc. thesis at IUST: a LiDAR-equipped mobile robot that automatically collects labelled Bluetooth Low Energy signal data for indoor positioning.',
 [('Where','Controls and AI Lab, IUST'),('Supervisor','Dr. Saeed Ebadollahi'),('Year','2025'),('Hardware','LiDAR, ESP32, Jetson Nano')],
 f'''<section class="sec white"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">The idea</p><h2>Let the robot collect the dataset</h2></div>
 <div class="reveal" data-d="100" style="font-size:18px"><p>Fingerprint-based indoor positioning needs a map of signal strength: at many known points in a building, what RSSI does each beacon give? Collecting that by hand means standing at hundreds of marked spots. Instead, the robot drives through the building, localises itself with its LiDAR, and records the RSSI of every fixed BLE beacon as it goes, producing a labelled dataset automatically.</p></div>
</div>
<div class="w" style="margin-top:48px">{gal([('ble-robot-2.jpg','The finished robot with its LiDAR on top','wide'),('ble-tag.jpg','The BLE tag I built for the positioning experiments',''),('ble-robot-parts.jpg','Electronics and wiring on the bench',''),('ble-robot-1.jpg','Top view of the platform',''),('thesis-talk.jpg','Presenting the thesis',''),('thesis-defense.jpg','Thesis defense','')])}</div></section>
<section class="sec white"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">Platform and references</p><h2>The robot underneath, and who built it</h2>
  <p class="lead" style="margin-top:16px">The platform is a two-layer differential-drive robot. Its reference design is the open-source Lenna Mobile Robot ONE from Lenna Robotics Research Lab.</p></div>
 <div class="reveal" data-d="100" style="font-size:18px">
  <p>The robot has two controllers. A high-level computer, an NVIDIA Jetson Nano running ROS with a LiDAR, handles localisation and navigation. A low-level microcontroller board drives the motors and reads the sensors. The two talk over UART. That architecture, the mechanics and the low-level board were designed and published by <a href="{L['arian']}">Arian Hajizadeh</a> and <a href="{L['erfan']}">Erfan Riazati</a> as <a href="{L['lenna']}">Lenna Mobile Robot ONE</a>; I used it as the reference for the robot side of the thesis.</p>
  <p>My contribution is everything on the BLE side: the BLE tag and receiver nodes, the collection procedure that moves the robot through the building and samples the RSSI of every fixed beacon, the labelled dataset, the beacon-placement simulation, and the KNN and Kalman localisation built on that data.</p>
 </div>
</div></section>
<section class="sec"><div class="w"><div class="head reveal"><div><p class="sub">How it was built</p><h2>Four parts of the system</h2></div></div>
<div class="grid two">{''.join(f'<div class="card reveal" data-d="{i%2*70}"><div class="body"><span class="meta">{a}</span><h3>{b}</h3><p>{c}</p></div></div>' for i,(a,b,c) in enumerate([('Hardware','Robot platform','A mobile robot carrying a LiDAR, ESP32 BLE receivers and a Jetson Nano as the onboard computer.'),('Simulation','Beacon placement','Simulation to choose where to place the BLE beacons for the best coverage before deploying them.'),('Learning','KNN localisation','The collected RSSI fingerprints trained a K-nearest-neighbours model to estimate position.'),('Estimation','Kalman filter','A Kalman filter fused the robot motion and LiDAR data to make the position estimate more accurate and stable.')]))}</div></div></section>
<section class="sec white"><div class="w"><div class="head reveal"><div><p class="sub">References</p><h2>The platform and its authors</h2></div></div>
<ul class="rows reveal">
 <li><span class="when">Platform</span><div><h3><a href="{L['lenna']}">Lenna Mobile Robot ONE</a></h3><p>Open-source ROS-based mobile robot with a two-layer hierarchical control architecture, by Lenna Robotics Research Lab. The repository also cites the paper: Riazati, Hajizadeh and Esmaeilzadeh, “Design and Implementation of a Modular ROS-Based Mobile Robot with Hierarchical Control”, ICEE 2025, doi:10.1109/ICEE67339.2025.11213761.</p></div></li>
 <li><span class="when">People</span><div><h3><a href="{L['arian']}">Arian Hajizadeh</a> and <a href="{L['erfan']}">Erfan Riazati</a></h3><p>Co-founders of Lenna Robotics Research Lab and authors of the Lenna Mobile Robot platform.</p></div></li>
</ul></div></section>''',
 f'<a class="btn solid" href="{{P}}projects/tnbot.html">Next: TNBot {ARROW}</a>')

case('projects/tnbot.html','TNBot','TNBot: an industrial warehouse robot',
 'During my internship at TonbSoftware, I worked on TNBot, an industrial robot that moves cargo around warehouses, using ROS 2 for perception, navigation and control.',
 [('Company',co('TonbSoftware Co.',L['tonb'])),('Role','Robotics engineer intern'),('When','July to September 2025'),('Stack','ROS 2, Gazebo, RViz')],
 f'''<section class="sec white"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">The work</p><h2>Simulate first, then drive the real robot</h2></div>
 <div class="reveal" data-d="100" style="font-size:18px"><p>Warehouse robots need to find their way between shelves and people without fixed tracks on the floor. On TNBot I worked across the ROS 2 stack for perception, navigation and control, testing behaviour in simulation in Gazebo and inspecting maps and plans in RViz before running on hardware.</p>
 <span class="tag">ROS 2</span><span class="tag">Navigation</span><span class="tag">Perception</span><span class="tag">Gazebo</span><span class="tag">RViz</span></div>
</div>
<div class="w" style="margin-top:48px">{gal([('tnbot-sim-gazebo.jpg','Simulated warehouse in Gazebo','wide'),('tnbot-sim-rviz.jpg','Map and costmap in RViz','')])}</div></section>''',
 f'<a class="btn solid" href="{{P}}projects/aeb-adas.html">Next: ADAS and AEB {ARROW}</a>')

case('projects/self-balancing-robot.html','Self-balancing robot','Self-balancing robot with PID control',
 'A two-wheeled balancing robot: modelled in Simulink, held upright by a PID loop on an ESP32 and an MPU6050, and built as a working prototype on a custom board.',
 [('When','April to June 2024'),('Role','Design, simulation, PCB, firmware'),('Hardware','ESP32, MPU6050, two DC motors'),('Tools','Simulink Multibody, PID, custom PCB')],
 f'''<section class="sec white"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">The idea</p><h2>An inverted pendulum is only stable when it is controlled</h2></div>
 <div class="reveal" data-d="100" style="font-size:18px">
  <p>A two-wheeled balancing robot is an inverted pendulum: the further it tilts, the faster it falls. The controller has to measure the tilt many times a second and drive the wheels toward the fall to keep the body upright.</p>
  <p>I took the project from mechanics to a working prototype: the mechanical design, a model of the robot in MATLAB Simulink's Multibody module, PID controller design, a custom PCB for the electronics, and the firmware that runs the loop on an ESP32 reading an MPU6050. The prototype balanced and recovered from disturbances, which validated the PID design.</p>
  <span class="tag">ESP32</span><span class="tag">MPU6050</span><span class="tag">PID</span><span class="tag">Simulink Multibody</span><span class="tag">PCB design</span></div>
</div>
<div class="w" style="margin-top:48px">{gal([('projects/self-balancing-1.jpg','The assembled balancing robot: ESP32, MPU6050 and motor driver','wide'),('projects/self-balancing-2.jpg','The robot on the bench during testing','')])}</div></section>''',
 f'<a class="btn solid" href="{{P}}projects.html">All projects {ARROW}</a>')

case('projects/aerial-vehicle-detection.html','Aerial detection','Object detection and tracking for aerial vehicle identification',
 'A YOLOv8 model trained for 100 epochs and deployed in a real-time video pipeline with OpenCV and ByteTrack to detect and follow aerial vehicles.',
 [('When','April 2024'),('Model','YOLOv8l, 100 epochs'),('Dataset','COCO8'),('Tracking','ByteTrack, OpenCV')],
 f'''<section class="sec white"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">The idea</p><h2>Detect it in a frame, then follow it frame by frame</h2></div>
 <div class="reveal" data-d="100" style="font-size:18px">
  <p>I trained a YOLOv8l model on the COCO8 dataset for 100 epochs on Google Colab and read the training from the loss and metric curves: box, classification and DFL losses, precision, recall and mAP.</p>
  <p>For tracking, the trained model was deployed in a real-time video pipeline written in VS Code. Each frame is processed, the detections are handed to ByteTrack (bytetrack.yaml) and the aerial objects are followed frame by frame, with boxes and identifiers drawn over the video.</p>
  <span class="tag">YOLOv8</span><span class="tag">OpenCV</span><span class="tag">ByteTrack</span><span class="tag">Google Colab</span><span class="tag">Python</span></div>
</div>
<div class="w" style="margin-top:48px">{gal([('projects/aerial-1.jpg','Training and prediction in the YOLOv8 notebook','wide'),('projects/aerial-2.jpg','Training curves over 100 epochs: losses, precision, recall and mAP','')])}</div></section>''',
 f'<a class="btn solid" href="{{P}}projects.html">All projects {ARROW}</a>')

case('projects/accident-alert-gps.html','Accident alert','Accident alert system with live GPS tracking',
 'An IoT device for fleet safety: it reads acceleration, detects a crash, and sends an SMS with coordinates while streaming the data to ThingsBoard.',
 [('When','November 2023 to February 2024'),('Hardware','ESP32, SIM800L, MPU6050'),('Platform','ThingsBoard IoT'),('Alert','SMS with GPS coordinates')],
 f'''<section class="sec white"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">The idea</p><h2>A crash is a shape in the acceleration data</h2></div>
 <div class="reveal" data-d="100" style="font-size:18px">
  <p>The device sits in a vehicle and watches the accelerometer. Sudden deceleration or abnormal acceleration outside the normal driving envelope is taken as an accident: the ESP32 then sends an SMS with the GPS coordinates to a preset number and pushes the same data to ThingsBoard, where the vehicle can be followed live.</p>
  <p>It runs from a battery pack so it keeps working in transit, and the location can also be requested by message. The aim was a cheap, scalable way to watch driver safety and vehicle location remotely in logistics fleets.</p>
  <span class="tag">ESP32</span><span class="tag">SIM800L</span><span class="tag">MPU6050</span><span class="tag">ThingsBoard</span><span class="tag">GPS</span><span class="tag">IoT</span></div>
</div>
<div class="w" style="margin-top:48px">{gal([('projects/accident-alert-1.jpg','ESP32, SIM800L and MPU6050 wired on the breadboard while testing the alert firmware','wide'),('projects/accident-alert-2.jpg','The battery-powered prototype','')])}</div></section>''',
 f'<a class="btn solid" href="{{P}}projects.html">All projects {ARROW}</a>')

case('projects/colour-sorting-robot.html','Colour sorting robot','Colour sorting robot using Arduino and a camera',
 'An Arduino robot with a camera that detects coloured circles and steers each one onto the path for its colour.',
 [('When','March to April 2023'),('Hardware','Arduino, camera, servo motors'),('Method','Colour detection, path adjustment'),('Bench','Wooden frame, chute and collector')],
 f'''<section class="sec white"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">The idea</p><h2>See the colour, then change the path</h2></div>
 <div class="reveal" data-d="100" style="font-size:18px">
  <p>A camera module on an Arduino watches the objects in front of the robot. When it recognises a colour, the robot adjusts its path with a servo-driven mechanism so the object ends up in the bin for that colour instead of continuing straight.</p>
  <p>The project combined embedded vision with real-time motion control: the colour decision and the path change happen while the objects keep moving, which is what makes it a sorting machine rather than a classifier.</p>
  <span class="tag">Arduino</span><span class="tag">Camera</span><span class="tag">Servo</span><span class="tag">Computer vision</span><span class="tag">Embedded</span></div>
</div>
<div class="w" style="margin-top:48px">{gal([('projects/colour-sorting-1.jpg','The sorting rig: servo-driven discs and chute on a wooden frame','wide'),('projects/colour-sorting-2.jpg','Coloured balls collected at the end of the chute','')])}</div></section>''',
 f'<a class="btn solid" href="{{P}}projects.html">All projects {ARROW}</a>')

# ---------------- Experience ----------------
jobs = [('Sep 2025 – now','Algorithm and embedded software engineer',co('SoftwareMotion Co.',L['swmotion'])+', Suzhou, China (hybrid)','ADAS algorithms for autonomous vehicles, focusing on Kalman-filter-based sensor fusion and state estimation. Built Pack Parser, a test recording review tool.','projects/aeb-adas.html'),
 ('Apr 2023 – now','Research assistant','<a href="'+L['iust']+'">Controls and Artificial Intelligence Lab, IUST</a>','Robotics and computer vision for real-time BLE data collection, under Dr. Saeed Ebadollahi. Lab and project manager for the research assistants. Two papers.','research.html'),
 ('Jul – Sep 2025','Robotics engineer intern',co('TonbSoftware Co.',L['tonb'])+', Tehran','TNBot, an industrial warehouse robot, using ROS 2 for perception, navigation and control.','projects/tnbot.html'),
 ('Feb 2023 – Jul 2025','Teaching assistant, lab assistant and instructor','<a href="'+L['iust']+'">Iran University of Science and Technology</a>','Nine courses over five semesters, often as head TA. See the table below.',None),
 ('Summer 2024','Robotics teacher','Novin Zehn Robotic Academy, Tehran','Taught robotics to young students.',None),
 ('Jun – Sep 2023','Industrial robotics and instrumentation intern','Maroon Dam Company','Hands-on work with the instrumentation and control systems of a dam.',None),
 ('2020 – 2022','Mathematics and physics teacher','Khourshid Institute, Khuzestan','Taught high-school mathematics and physics.',None)]
jobpic = {'Algorithm and embedded software engineer': ('swm-team.jpg','With the SoftwareMotion team.')}
def jrow(d, t, o, x, lk):
    pic = jobpic.get(t)
    fig = (f'<figure style="margin:18px 0 0"><img src="{{P}}assets/img/{pic[0]}" alt="{E(pic[1])}" loading="lazy" style="border-radius:14px;max-width:460px;width:100%">'
           f'<figcaption style="font:500 14px/1.4 var(--h);color:var(--mute);margin-top:8px">{E(pic[1])}</figcaption></figure>') if pic else ''
    more = f'<a href="{{P}}{lk}" style="font:700 15px/1 var(--h)">Read more</a>' if lk else ''
    return f'<li class="reveal"><span class="when">{E(d)}</span><div><h3>{E(t)}</h3><div class="org">{o}</div><p>{E(x)}</p>{more}{fig}</div></li>'
experience = f'''
<section class="hero"><div class="w">
 <div class="crumbs"><a href="{{P}}index.html">Home</a><span>/</span><span>Experience</span></div>
 <h1 style="max-width:12em">Industry, research and the classroom.</h1>
 <p class="lead">Three years in a university control lab, internships in industrial robotics, and now ADAS software. Teaching has run through all of it.</p>
</div></section>
<section class="sec white"><div class="w">
 <div class="head reveal"><div><p class="sub">Work</p><h2>Experience</h2></div><a class="btn" href="{{P}}assets/Mehdi-Moosaviun-CV.pdf">Download CV {DL}</a></div>
 <ul class="rows">{''.join(jrow(*j) for j in jobs)}</ul>
</div></section>
{TEACH}
'''
page('experience.html','Experience · S. Mehdi Moosaviun','Work, research and teaching experience of Mehdi Moosaviun.',experience,'experience.html')

# ---------------- Competitions ----------------
comp = f'''
<section class="hero"><div class="w">
 <div class="crumbs"><a href="{{P}}index.html">Home</a><span>/</span><span>Competitions</span></div>
 <h1 style="max-width:12em">On the other side of the robotics arena.</h1>
 <p class="lead">Since 2024 I've helped run robotics competitions: writing and checking rules, helping teams get their robots working, and refereeing the runs. Click any photo to enlarge it.</p>
 <div class="btns" style="margin-top:28px">{''.join(f'<a class="btn" href="#e{i}">{E(e[1].split(" robotic")[0].split(" AI")[0])}</a>' for i,e in enumerate(events))}</div>
</div></section>
{COMP(0)}
'''
page('competitions.html','Competitions · S. Mehdi Moosaviun','Robotics competitions Mehdi Moosaviun judged and refereed: FIRA, Z-Tech, Tech-Olympics, Roobyan.',comp,'competitions.html')
print('built')
