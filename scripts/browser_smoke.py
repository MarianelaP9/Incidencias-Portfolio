"""Real browser + original templates + independent PostgreSQL; no mocked backend."""
from pathlib import Path
import os,sys,json,time,re,urllib.request
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root));os.environ.setdefault('DJANGO_SETTINGS_MODULE','proyecto_web.settings')
import django
django.setup()
from direccion.models import Direccion
base=os.environ.get('DEMO_URL','http://127.0.0.1:5500')
assert urlparse(base).hostname=='127.0.0.1' and urlparse(base).port==5500
accounts=json.loads((root/'.local/credenciales-demo.json').read_text(encoding='utf8'))
secrets=[u['password'] for u in accounts.values()]
def redact(message):
    for value in secrets:message=message.replace(value,'[REDACTED]')
    return message
out=root/'docs/capturas';out.mkdir(parents=True,exist_ok=True)
results=[];external=set()
def record(step):results.append({'step':step,'passed':True});print('PASS:',step,flush=True)
for _ in range(60):
    try:
        with urllib.request.urlopen(base,timeout=2) as response:
            if response.status==200:break
    except Exception:time.sleep(.5)
else:raise SystemExit('Demo local no disponible.')
direction=Direccion.objects.get(nombre_direccion='DEMO: Servicios')
try:
    with sync_playwright() as p:
        browser=p.chromium.launch(channel='msedge' if os.name=='nt' else None,headless=True)
        def context(width=1440,height=1000):
            c=browser.new_context(viewport={'width':width,'height':height})
            def route(request):
                host=urlparse(request.request.url).hostname
                if host not in (None,'127.0.0.1','localhost'):
                    external.add(host);return request.abort()
                return request.continue_()
            c.route('**/*',route)
            return c
        def login(page,key):
            user=accounts[key]
            page.goto(base+'/secpla/login/'+key+'/',wait_until='domcontentloaded')
            page.locator('input[name="correo"]').fill(user['email'])
            page.locator('input[name="contraseña"]').fill(user['password'])
            page.get_by_role('button',name='Ingresar',exact=True).click()
            page.wait_for_url(base+'/perfil/'+key+'/',timeout=15000)
            text=page.locator('body').inner_text()
            assert 'Traceback' not in text and 'No tienes permisos' not in text,'Role page failed'
        c=context();page=c.new_page();page.goto(base)
        assert page.locator('img').evaluate_all('(images) => images.every(image => image.complete && image.naturalWidth > 0)'), 'Homepage image did not load'
        page.screenshot(path=str(out/'inicio.png'),full_page=True);record('Homepage with neutral branding');c.close()
        for key in ['secpla','direccion','departamento','territorial','cuadrilla']:
            c=context();page=c.new_page();login(page,key);page.wait_for_timeout(250)
            page.screenshot(path=str(out/(key+'.png')),full_page=True);record('Original '+key+' login and dashboard')
            response=c.request.get(base+'/secpla/api/departamentos_por_direccion/'+str(direction.pk)+'/')
            assert response.status==200
            values=response.json();assert values and all(isinstance(x['id'],int) and isinstance(x['nombre'],str) for x in values)
            record('Authenticated catalog contract: '+key)
            if page.locator('#menu-toggle').count() and 'sidebar-active' not in (page.locator('body').get_attribute('class') or ''):
                page.locator('#menu-toggle').click()
            page.get_by_role('link',name=re.compile('Cerrar sesi[oó]n',re.I)).first.click()
            page.wait_for_url(base+'/',timeout=10000)
            assert c.request.get(base+'/perfil/'+key+'/',max_redirects=0).status==302
            record('Actual logout invalidates '+key+' session');c.close()
        c=context(390,844);page=c.new_page();login(page,'secpla');page.screenshot(path=str(out/'secpla-mobile.png'),full_page=True);record('Original UI captured in mobile viewport');c.close()
        browser.close()
    report={'real_backend':True,'steps':results,'external_hosts_blocked':sorted(external),'all_passed':True}
except Exception as error:
    report={'real_backend':True,'steps':results,'all_passed':False,'failure':redact(str(error))}
    print('FAILED:',report['failure'],flush=True)
(root/'.local/browser-results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
if not report['all_passed']:sys.exit(1)
