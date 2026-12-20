from pathlib import Path
root = Path('/mnt/data/aliaawad-portfolio-personal')
html_path = root / 'index.html'
css_path = root / 'style.css'
h = html_path.read_text()
c = css_path.read_text()

def replace(old, new, label):
    global h
    if old not in h:
        print('WARNING: HTML fragment not found:', label)
    else:
        h = h.replace(old, new)

# Simpler wordmark and restrained link styling.
replace('''<a class="wordmark" href="#home" aria-label="Alia Awad home"><span class="wordmark-mark">A</span><span>alia awad<span class="wordmark-period">.</span></span></a>''', '''<a class="wordmark" href="#home" aria-label="Alia Awad home">alia awad<span class="wordmark-period">.</span></a>''', 'header wordmark')
replace('''<a class="wordmark footer-wordmark" href="#home"><span class="wordmark-mark">A</span><span>alia awad<span class="wordmark-period">.</span></span></a>''', '''<a class="wordmark footer-wordmark" href="#home">alia awad<span class="wordmark-period">.</span></a>''', 'footer wordmark')
repls = [
('''<a class="nav-contact" href="#contact">Contact <span aria-hidden="true">↗</span></a>''', '''<a class="nav-contact" href="#contact">Contact</a>''', 'nav arrow'),
('''<a class="text-link" href="https://github.com/AliaAwad" target="_blank" rel="noopener noreferrer">GitHub profile <span aria-hidden="true">↗</span></a>''', '''<a class="text-link" href="#contact">Get in touch</a>''', 'hero CTA'),
('''<a class="button button-primary" href="#projects">Explore my projects <span aria-hidden="true">↓</span></a>''', '''<a class="button button-primary" href="#projects">Explore my projects</a>''', 'hero down arrow'),
('''<a class="text-link" href="https://github.com/AliaAwad/aws-cloud-resume" target="_blank" rel="noopener noreferrer">View on GitHub <span aria-hidden="true">↗</span></a>''', '', 'cloud resume repository link'),
('''<a class="text-link" href="https://github.com/AliaAwad/Lost-and-Found-Class-Project" target="_blank" rel="noopener noreferrer">View source code <span aria-hidden="true">↗</span></a>''', '', 'FindIt repository link'),
('''<a class="button button-primary" href="https://dj91a3gk7mwtg.cloudfront.net/" target="_blank" rel="noopener noreferrer">Open live project <span aria-hidden="true">↗</span></a>''', '''<a class="button button-primary" href="https://dj91a3gk7mwtg.cloudfront.net/" target="_blank" rel="noopener noreferrer">Visit the live project</a>''', 'FindIt live link'),
('''<a class="button button-light" href="mailto:aliaawad123@icloud.com">Email me <span aria-hidden="true">↗</span></a>''', '''<a class="button button-light" href="mailto:aliaawad123@icloud.com">Email me</a>''', 'email arrow'),
('''<a class="contact-link" href="https://www.linkedin.com/in/alia-awad-86b127398/" target="_blank" rel="noopener noreferrer">LinkedIn <span aria-hidden="true">↗</span></a>''', '''<a class="contact-link" href="https://www.linkedin.com/in/alia-awad-86b127398/" target="_blank" rel="noopener noreferrer">LinkedIn</a>''', 'linkedin arrow'),
('''<a class="contact-link" href="https://github.com/AliaAwad" target="_blank" rel="noopener noreferrer">GitHub <span aria-hidden="true">↗</span></a>''', '''<a class="contact-link" href="https://github.com/AliaAwad" target="_blank" rel="noopener noreferrer">GitHub</a>''', 'github arrow'),
('''<a class="contact-link" href="tel:+447481927511">07481 927511 <span aria-hidden="true">↗</span></a>''', '''<a class="contact-link" href="tel:+447481927511">07481 927511</a>''', 'phone arrow'),
('''<a class="back-top" href="#home">Back to top ↑</a>''', '''<a class="back-top" href="#home">Back to top</a>''', 'footer arrow'),
('''<h1>Building, learning and connecting the dots in <span>cloud technology.</span></h1>
          <p class="hero-intro">I'm Alia. After completing AWS re/Start, I've been developing my cloud knowledge through hands-on projects, experimenting with web technologies and learning how the pieces fit together.</p>''', '''<h1>I like figuring out how things work — and then <span>building them.</span></h1>
          <p class="hero-intro">I'm Alia. I started with a simple website and got curious about everything happening behind the screen. Since then, I've been learning Python, web development and AWS, and putting that learning into projects I can test, break, fix and improve.</p>''', 'hero copy'),
('''<div class="panel-caption"><span class="caption-kicker">CURRENT FOCUS</span><h2>From concepts<br>to practical work.</h2><p>Exploring cloud services, building websites and getting hands-on with the details.</p></div>''', '''<div class="panel-caption"><span class="caption-kicker">WHAT I ENJOY</span><h2>Making the pieces<br>work together.</h2><p>Building things, solving problems and understanding what happens behind the scenes.</p></div>''', 'hero panel copy'),
('''<h2>Curiosity is where <span>the work begins.</span></h2>''', '''<h2>I like understanding <span>how things work.</span></h2>''', 'about heading'),
('''<p class="large-copy">I recently completed the AWS re/Start programme, building a foundation in cloud computing and working with a range of AWS services.</p>
          <p>I learn best by getting hands-on: building, testing, troubleshooting and understanding why something works. I enjoy seeing how individual services connect to form a complete solution, and then finding ways to make that solution clearer and more reliable.</p>
          <p>I'm continuing to develop my technical skills through personal and practical projects, and looking for opportunities to keep learning while contributing to real technology work.</p>''', '''<p class="large-copy">I didn't start out knowing much about cloud computing. I started by building a simple website, then found myself wanting to understand everything that made it work.</p>
          <p>That curiosity led me from web development and Python into AWS. I recently completed the AWS re/Start programme, where I got to work with cloud services, networking and Linux, and put what I was learning into practice.</p>
          <p>The part I enjoy most is getting hands-on: trying something, running into a problem, working out what went wrong and finally getting it working. I'm now looking for an opportunity to keep learning, contribute to a team and build on the skills I've developed so far.</p>''', 'about paragraphs'),
('''<p class="section-aside">My projects show the journey so far — from the first website I ever built to a serverless AWS application.</p>''', '''<p class="section-aside">They're all at different stages, and that's part of the story. Each one taught me something new and gave me another reason to keep building.</p>''', 'project aside'),
('''<p>A travel website project exploring how to present places, ideas and inspiration through a dedicated web experience.</p>''', '''<p>A project I enjoyed because it let me explore a different side of building for the web: putting together a travel experience that feels inviting and easy to explore.</p>''', 'travel copy'),
('''<p class="project-summary">A serverless web application designed to help workplace teams report items that have been lost or found.</p>
            <p class="project-description">Users can submit an item report with a description, location, date and photograph. The application uses AWS services to handle image uploads, store report details and send an email notification when a new report is submitted.</p>''', '''<p class="project-summary">A lost-and-found website built around a practical question: how can people make it easier to report something they have lost or found?</p>
            <p class="project-description">I built the website and connected it to an AWS serverless backend. People can submit details and a photo; the application stores the image and report information, then sends an email notification when a new report comes in. Getting the services to communicate properly took plenty of testing and troubleshooting — and taught me a lot.</p>''', 'FindIt copy'),
('''<span>CloudWatch</span><span>IAM</span>''', '''<span>CloudWatch</span><span>CloudFormation</span><span>IAM</span>''', 'CloudFormation skill'),
('''Designed and built by Alia Awad · <span id="current-year">2026</span>''', '''Made by Alia Awad · <span id="current-year">2026</span>''', 'footer text'),
]
for old, new, label in repls:
    replace(old, new, label)

old_education = '''    <section class="section section-learning">
      <div class="container learning-card">
        <div class="learning-icon" aria-hidden="true">↗</div>
        <div class="learning-copy"><p class="eyebrow">EDUCATION & DEVELOPMENT</p><h2>A foundation to <span>build on.</span></h2><p><strong>AWS re/Start</strong><br>Completed December 2026</p><p class="learning-note">Practical training in cloud computing, AWS services, networking, Linux and core technical skills.</p></div>
        <div class="learning-side"><span>LEARN</span><strong>BUILD</strong><span>REPEAT</span></div>
      </div>
    </section>'''
new_education = '''    <section class="section section-learning" id="education">
      <div class="container">
        <div class="education-heading">
          <p class="eyebrow">EDUCATION & DEVELOPMENT</p>
          <h2>Learning has been <span>a big part of the journey.</span></h2>
          <p>I came to cloud computing with a Python and software-development background. These are two important parts of that journey.</p>
        </div>
        <div class="education-list">
          <article class="education-entry">
            <p class="education-year">2026</p>
            <span class="education-marker" aria-hidden="true"></span>
            <div class="education-content">
              <p class="education-provider">WESTMINSTER ADULT EDUCATION SERVICE</p>
              <h3>AWS re/Start</h3>
              <p class="education-meta">Completed December 2026</p>
              <p class="education-description">A hands-on cloud computing programme covering AWS services, cloud infrastructure, networking, Linux, Python and the fundamentals of working with cloud environments.</p>
            </div>
          </article>
          <article class="education-entry">
            <p class="education-year">2023</p>
            <span class="education-marker" aria-hidden="true"></span>
            <div class="education-content">
              <p class="education-provider">FIREBRAND TRAINING</p>
              <h3>Software Engineer – Python Bootcamp</h3>
              <p class="education-meta">March 2023</p>
              <p class="education-description">An intensive bootcamp that gave me a grounding in Python and software engineering — an earlier step in the technical path that eventually led me towards cloud computing.</p>
            </div>
          </article>
        </div>
      </div>
    </section>'''
if old_education not in h:
    raise SystemExit('Could not find expected education section to replace')
h = h.replace(old_education, new_education)

# CSS: warm up the background without changing the established navy/teal palette.
c = c.replace('--paper: #f5f7f6;', '--paper: #eff0e9;')
c = c.replace('--white: #ffffff;', '--white: #faf9f3;')
c = c.replace('--line: #dfe7e5;', '--line: #dce3dc;')
c = c.replace('background: rgba(245,247,246,.94);', 'background: rgba(239,240,233,.96);')
c = c.replace('border-bottom: 1px solid rgba(223,231,229,.9);', 'border-bottom: 1px solid rgba(220,227,220,.95);')
c = c.replace('linear-gradient(115deg, #f5f7f6 0%, #f8f8f4 55%, #eef4f1 100%)', 'linear-gradient(115deg, #eff0e9 0%, #f5f2e9 55%, #e8efea 100%)')
c = c.replace('.section-about { background: var(--white); }', '.section-about { background: #f6f5ee; }')
c = c.replace('.section-projects { background: #eef2f0; }', '.section-projects { background: #e9eee8; }')
c = c.replace('.section-skills { background: var(--white); }', '.section-skills { background: #f4f3ec; }')
c = c.replace('.section-learning { padding-top: 0; background: var(--white); }', '.section-learning { padding: 85px 0 100px; background: #ecefe8; }')
c = c.replace('background: rgba(245,247,246,.99);', 'background: rgba(239,240,233,.99);')
c = c.replace('.wordmark { display: inline-flex; align-items: center; gap: 10px; font-family: var(--font-display); font-size: 18px; font-weight: 700; letter-spacing: -.8px; }
.wordmark-mark { display: grid; place-items: center; width: 34px; height: 34px; border-radius: 9px; background: var(--navy); color: var(--white); font-size: 15px; }', '.wordmark { display: inline-flex; align-items: center; font-family: var(--font-display); font-size: 20px; font-weight: 700; letter-spacing: -1px; color: var(--navy); }')
c = c.replace('.primary-nav .nav-contact span { margin-left: 6px; color: #9edbd3; }\n', '')
c = c.replace('.contact-link span { color: #8dd2c6; margin-left: 3px; }\n', '')

# Replace the previous single-item learning card styles with a two-entry education timeline.
start = c.find('.learning-card {')
end = c.find('\n.section-contact {', start)
if start == -1 or end == -1:
    raise SystemExit('Could not find education CSS block')
education_css = '''.education-heading { max-width: 690px; margin-bottom: 36px; }
.education-heading h2 { font-size: clamp(30px, 3.8vw, 43px); line-height: 1.18; margin-bottom: 13px; }
.education-heading > p:last-child { max-width: 610px; color: var(--ink-soft); font-size: 13px; line-height: 1.85; margin: 0; }
.education-list { max-width: 900px; border-top: 1px solid #d4ded6; }
.education-entry { display: grid; grid-template-columns: 72px 18px minmax(0, 1fr); gap: 18px; padding: 27px 0 29px; border-bottom: 1px solid #d4ded6; }
.education-year { margin: 2px 0 0; color: var(--teal-dark); font-family: var(--font-display); font-size: 15px; font-weight: 700; }
.education-marker { position: relative; display: block; width: 11px; height: 11px; margin-top: 7px; border: 2px solid var(--teal); border-radius: 50%; background: #ecefe8; }
.education-content { max-width: 690px; }
.education-provider { margin: 0 0 7px; color: var(--teal-dark); font-size: 9px; font-weight: 800; letter-spacing: 1.4px; }
.education-content h3 { margin: 0 0 5px; font-size: 21px; letter-spacing: -.6px; }
.education-meta { margin: 0 0 10px; color: #74837c; font-size: 11px; font-weight: 600; }
.education-description { max-width: 640px; margin: 0; color: #536660; font-size: 12px; line-height: 1.85; }
'''
c = c[:start] + education_css + c[end:]
c = c.replace('  .container { width: min(100% - 36px, var(--container)); }', '  .container { width: calc(100% - 36px); max-width: var(--container); }')
c = c.replace('.container { width: min(var(--container), calc(100% - 48px)); margin: 0 auto; }', '.container { width: calc(100% - 48px); max-width: var(--container); margin-left: auto; margin-right: auto; }')
c = c.replace('background: rgba(239,240,233,.96); backdrop-filter: blur(16px);', 'background: rgba(239,240,233,.96); -webkit-backdrop-filter: blur(16px); backdrop-filter: blur(16px);')
c = c.replace('  .learning-card { align-items: flex-start; gap: 15px; padding: 27px 20px; }\n  .learning-icon { flex-basis: 42px; width: 42px; height: 42px; font-size: 20px; }\n  .learning-copy h2 { font-size: 24px; }\n  .learning-side { display: none; }', '  .education-entry { grid-template-columns: 48px 14px minmax(0, 1fr); gap: 12px; padding: 22px 0; }\n  .education-content h3 { font-size: 19px; }\n  .education-description { font-size: 11px; }')
c = c.replace('font-size: clamp(25px, 2.5vw, 38px);', 'font-size: 32px; font-size: clamp(25px, 2.5vw, 38px);')

html_path.write_text(h)
css_path.write_text(c)

(root / 'favicon.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="15" fill="#142d3a"/>
  <path d="M18 42 31 22l15 20" fill="none" stroke="#8dd2c6" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M18 42h28" fill="none" stroke="#faf9f3" stroke-width="3" stroke-linecap="round"/>
  <circle cx="18" cy="42" r="4.5" fill="#faf9f3"/>
  <circle cx="31" cy="22" r="4.5" fill="#8dd2c6"/>
  <circle cx="46" cy="42" r="4.5" fill="#faf9f3"/>
</svg>''')
(root / 'README.md').write_text('''# Alia Awad — Portfolio

A personal portfolio built with HTML, CSS and JavaScript and published with GitHub Pages at https://aliaawad.com.

## Files

- `index.html` — page content and structure
- `style.css` — layout, colours and responsive styling
- `script.js` — mobile navigation and current year
- `favicon.svg` — custom browser-tab icon
- `findit-aws-architecture.png` and `.svg` — FindIt architecture diagram in raster and scalable formats
- `CNAME` — custom domain configuration for GitHub Pages

## Projects featured

- AWS Cloud Resume — the first website I built
- Somewhere Soon — travel website project
- FindIt — AWS serverless lost-and-found application

## Education and training

- AWS re/Start — completed December 2026
- Software Engineer – Python Bootcamp, Firebrand Training — March 2023

## Publish updates

Upload the files to the root of the `portfolio` GitHub repository and commit to `main`. Keep the `CNAME` file containing `aliaawad.com`; do not remove it when publishing updates.
''')

assert 'CloudFormation' in h
assert 'Firebrand Training' in h and 'Software Engineer – Python Bootcamp' in h
assert '<span class="wordmark-mark">A</span>' not in h
assert '↗' not in h and '→' not in h and '↑' not in h and '↓' not in h
assert 'View source code' not in h and 'View on GitHub' not in h
assert (root / 'CNAME').read_text().strip() == 'aliaawad.com'
print('Portfolio revised successfully.')
print('HTML bytes:', html_path.stat().st_size)
print('CSS bytes:', css_path.stat().st_size)
