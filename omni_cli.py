import argparse, json, os, re, sys, base64, urllib.request
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse

class Doc(HTMLParser):
    def __init__(self):
        super().__init__(); self.title=False; self.title_text=[]; self.lang=None; self.viewport=False; self.links=[]; self.images=[]; self.main=0; self.nav=0
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if t=="html": self.lang=a.get("lang")
        if t=="title": self.title=True
        if t=="meta" and a.get("name","").lower()=="viewport": self.viewport=True
        if t=="a": self.links.append(a)
        if t=="img": self.images.append(a)
        if t=="main": self.main+=1
        if t=="nav": self.nav+=1
    def handle_endtag(self,t):
        if t=="title": self.title=False
    def handle_data(self,d):
        if self.title and d.strip(): self.title_text.append(d.strip())

def add(out,sev,area,msg,evidence=None):
    out.append({"severity":sev,"area":area,"message":msg,"evidence":evidence})

def code_audit(root):
    root=Path(root); out=[]; suffix={".py",".js",".jsx",".ts",".tsx",".json",".yml",".yaml",".toml",".sh",".go",".rs",".php"}
    files=[root] if root.is_file() else [p for p in root.rglob("*") if p.is_file() and p.suffix.lower() in suffix and not set(p.parts)&{".git","node_modules",".venv","dist","build"}]
    checks=[("HIGH","possible hard-coded credential",re.compile(r"""(?i)(?:api[_-]?key|secret|password|access[_-]?token)\s*[:=]\s*['"][^'"]{8,}""")),("MEDIUM","dynamic code execution",re.compile(r"\b(eval|exec)\s*\(")),("MEDIUM","shell=True",re.compile(r"subprocess\.(?:run|Popen|call)\([^\n]*shell\s*=\s*True")),("MEDIUM","TLS verification disabled",re.compile(r"verify\s*=\s*False")),("MEDIUM","wildcard CORS",re.compile(r"Access-Control-Allow-Origin[^\n]*\*")),("MEDIUM","unsafe HTML injection",re.compile(r"dangerouslySetInnerHTML|innerHTML\s*="))]
    count=0
    for p in files:
        try: text=p.read_text(encoding="utf-8",errors="replace")
        except OSError: continue
        count+=1
        for sev,label,rx in checks:
            for m in rx.finditer(text): add(out,sev,"code-risk",label,f"{p}:{text.count(chr(10),0,m.start())+1}")
    if root.is_dir() and not any((root/x).exists() for x in ("package-lock.json","pnpm-lock.yaml","yarn.lock","bun.lock","uv.lock","poetry.lock","Cargo.lock","go.sum")):
        add(out,"LOW","supply-chain","No recognized dependency lockfile found")
    return {"kind":"code-audit","target":str(root),"files_inspected":count,"findings":out,"status":"BLOCK" if any(x["severity"]=="HIGH" for x in out) else "REVIEW" if out else "NO_STATIC_FINDINGS","limitations":["Heuristic source patterns only; not full SAST, CVE analysis, or penetration testing."]}

def web_audit(url):
    out=[]
    try:
        req=urllib.request.Request(url,headers={"User-Agent":"OMNI-DevTools/4.0","Accept":"text/html,*/*"})
        with urllib.request.urlopen(req,timeout=20) as r: status,final,headers,body=r.status,r.geturl(),r.headers,r.read(2500000)
    except Exception as e:
        return {"kind":"web-audit","target":url,"findings":[{"severity":"BLOCK","area":"network","message":str(e)}],"status":"BLOCK"}
    doc=Doc()
    try: doc.feed(body.decode(headers.get_content_charset() or "utf-8",errors="replace"))
    except Exception: add(out,"LOW","html","Malformed HTML encountered")
    if not doc.title_text: add(out,"MEDIUM","seo","Missing document title")
    if not doc.lang: add(out,"MEDIUM","accessibility","Missing html lang")
    if not doc.viewport: add(out,"MEDIUM","responsive","Missing viewport meta")
    if not doc.main: add(out,"LOW","semantics","No main landmark")
    if not doc.nav: add(out,"LOW","navigation","No nav landmark")
    for img in doc.images:
        if "alt" not in img: add(out,"MEDIUM","accessibility","Image missing alt: "+str(img.get("src","?")))
    for link in doc.links:
        if not link.get("href"): add(out,"LOW","navigation","Anchor without href")
        if link.get("target")=="_blank" and "noopener" not in link.get("rel",""): add(out,"LOW","security","New-tab link missing noopener: "+str(link.get("href")))
    for key,label in (("content-security-policy","CSP"),("strict-transport-security","HSTS"),("x-content-type-options","X-Content-Type-Options"),("referrer-policy","Referrer-Policy")):
        if key not in {k.lower() for k in headers}: add(out,"LOW","security",label+" header absent")
    if urlparse(final).scheme!="https": add(out,"HIGH","transport","Final URL is not HTTPS")
    return {"kind":"web-audit","target":final,"http_status":status,"title":" ".join(doc.title_text),"counts":{"links":len(doc.links),"images":len(doc.images)},"findings":out,"status":"BLOCK" if any(x["severity"]=="HIGH" for x in out) else "REVIEW" if out else "NO_STATIC_FINDINGS","limitations":["Initial HTML and response headers only; no route crawling, login, JS interaction, or layout measurement."]}

def ask_agent(prompt,image=None):
    # Local-first: Ollama loopback API is keyless.
    base=os.getenv("OMNI_BASE_URL","http://127.0.0.1:11434/v1").rstrip("/")
    model=os.getenv("OMNI_MODEL","qwen2.5:7b")
    key=os.getenv("OMNI_API_KEY") or os.getenv("OPENAI_API_KEY")
    remote=not (base.startswith("http://127.0.0.1") or base.startswith("http://localhost"))
    if remote and not key: raise RuntimeError("Remote model endpoints require OMNI_API_KEY. Use local Ollama for keyless mode.")
    content=[{"type":"text","text":prompt}]
    if image: content.append({"type":"image_url","image_url":{"url":"data:image/png;base64,"+base64.b64encode(Path(image).read_bytes()).decode()}})
    payload=json.dumps({"model":model,"messages":[{"role":"system","content":"You are OMNI, an evidence-led software and product audit agent. Separate observation from inference; never invent test results."},{"role":"user","content":content}]}).encode()
    headers={"Content-Type":"application/json"}
    if key: headers["Authorization"]="Bearer "+key
    req=urllib.request.Request(base+"/chat/completions",data=payload,headers=headers)
    try:
        with urllib.request.urlopen(req,timeout=180) as r: return json.loads(r.read())["choices"][0]["message"]["content"]
    except urllib.error.URLError as e:
        if not remote: raise RuntimeError("Local Ollama unavailable. Install Ollama, pull the configured model, then retry. Details: "+str(e))
        raise

def capture(url,path):
    try: from playwright.sync_api import sync_playwright
    except ImportError: raise RuntimeError("Install: pip install 'omni-intelligence-x[browser]' && playwright install chromium")
    with sync_playwright() as p:
        b=p.chromium.launch(headless=True); page=b.new_page(viewport={"width":1440,"height":1000}); errors=[]
        page.on("pageerror",lambda e:errors.append(str(e))); page.goto(url,wait_until="networkidle",timeout=45000); page.screenshot(path=str(path),full_page=True)
        result={"screenshot":str(path),"title":page.title(),"url":page.url,"document_width":page.locator("body").evaluate("(e)=>e.scrollWidth"),"viewport_width":1440,"page_errors":errors}; b.close(); return result

def main():
    p=argparse.ArgumentParser(prog="omni",description="OMNI Intelligence X · CLI / DevTools / Agent"); p.add_argument("--version",action="version",version="4.1.0"); s=p.add_subparsers(dest="cmd",required=True)
    r=s.add_parser("route"); r.add_argument("task")
    a=s.add_parser("audit"); g=a.add_mutually_exclusive_group(required=True); g.add_argument("--path"); g.add_argument("--url"); a.add_argument("--visual",action="store_true"); a.add_argument("--ai",action="store_true"); a.add_argument("--output",default="omni-audit.png"); a.add_argument("--out"); a.add_argument("--json",action="store_true")
    ag=s.add_parser("agent"); sub=ag.add_subparsers(dest="action",required=True); ask=sub.add_parser("ask"); ask.add_argument("prompt"); ask.add_argument("--file"); job=sub.add_parser("run"); job.add_argument("workflow",choices=["plan","research","build","debug","review","security","design","navigation","system","test","release","reverse","prompt-crawl","memory","delegate","verify","compact","docs"]); job.add_argument("task"); job.add_argument("--file")
    return p.parse_args()

def run():
    x=main()
    if x.cmd=="route":
        domains=[("software-engineering","Software Engineering",11,("code","debug","bug","api","react","next.js","testing")),("cybersecurity","Cybersecurity",13,("security","vulnerability","auth","penetration test")),("uiux-design","UI/UX & Design",17,("design","visual","layout","interface","accessibility")),("agent-intelligence","Agent Intelligence",15,("agent","orchestration","mcp","codex","claude","cursor","hermes")),("research-discovery","Research & Discovery",25,("research","audit","investigation","prompt crawler")),("systems-engineering","Systems Engineering",12,("architecture","system","reliability","scalability"))]
        ranked=sorted(((sum(1 for term in terms if term in x.task.lower()),slug,title,num) for slug,title,num,terms in domains),key=lambda z:(-z[0],z[3]))
        score,slug,title,num=ranked[0]
        if score==0: slug,title,num="general-intelligence","General Intelligence",1
        print(json.dumps({"domain":title,"playbook":f"PLAYBOOKS/{num:02d}-{slug}.md","basis":"CLI keyword heuristic","ambiguous":score>0 and len(ranked)>1 and score==ranked[1][0]},indent=2)); return 0
    if x.cmd=="agent":
        if x.action=="ask": prompt=x.prompt
        else:
            briefs={"plan":"Create a scoped plan with acceptance criteria, risks, and stop conditions.","research":"Separate sourced facts, hypotheses, and unknowns.","build":"Propose minimal implementation steps and independent tests; do not claim edits were made.","debug":"Identify root causes and reproducible diagnostics.","review":"Review correctness, maintainability, regressions, and test integrity with evidence.","security":"Review trust boundaries, auth, authorization, validation, secrets, and abuse cases defensively.","design":"Review hierarchy, typography, spacing, contrast, responsive behavior, and visual craft.","navigation":"Review information architecture, routes, labels, links, keyboard flow, and dead ends.","system":"Review architecture, data flow, dependencies, reliability, observability, and operations.","test":"Design independent tests, negative cases, regression checks, and acceptance oracles.","release":"Assess release blockers, verification evidence, rollback, and unresolved risks.","reverse":"Analyze only owned or authorized artifacts; map interfaces and behavior from supplied evidence without bypassing access controls.","prompt-crawl":"Collect and classify only public or explicitly authorized prompt examples; respect robots, terms, privacy, and rate limits.","memory":"Extract a concise project state from supplied context with provenance, expiry, and sensitive-data exclusions.","delegate":"Split the task into bounded work packages with tools, permissions, acceptance criteria, and stop conditions.","verify":"Check claims against supplied evidence and propose independent tests; label unknowns explicitly.","compact":"Compress supplied context while preserving decisions, constraints, evidence, and unresolved questions.","docs":"Review documentation structure, accuracy, examples, links, and drift against implementation."}
            prompt=briefs[x.workflow]+"\nTask: "+x.task
        if x.file: prompt+="\n\nContext:\n"+Path(x.file).read_text()[:40000]
        try: print(ask_agent(prompt)); return 0
        except Exception as e: print("Agent unavailable:",e,file=sys.stderr); return 2
    report=web_audit(x.url) if x.url else code_audit(x.path)
    if x.url and x.visual:
        try:
            report["browser"]=capture(x.url,x.output)
            if x.ai: report["visual_review"]=ask_agent("Review this website screenshot for hierarchy, spacing, typography, contrast, responsive clues, and visible defects. Use only visible evidence.",x.output)
        except Exception as e: report.setdefault("notes",[]).append(str(e))
    elif x.ai:
        try: report["agent_review"]=ask_agent("Review this static audit report and prioritize follow-up checks. Do not claim independent source inspection.\n"+json.dumps(report)[:24000])
        except Exception as e: report.setdefault("notes",[]).append(str(e))
    if x.out: Path(x.out).write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
    if x.json: print(json.dumps(report,indent=2,ensure_ascii=False))
    else:
        print(f"OMNI {report['kind']} · {report['target']} · {report['status']}")
        for f in report.get("findings",[]): print(f"[{f['severity']}] {f['area']}: {f['message']}")
        for n in report.get("notes",[]): print("NOTE:",n)
    return 1 if report["status"]=="BLOCK" else 0

if __name__=="__main__": raise SystemExit(run())
