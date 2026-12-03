#!/usr/bin/env python3
"""Build a narrow 1.3.6 patch from the checked-in 1.3.5 release."""
import ast
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET

BASE = "1.3.5"
NEW = "1.3.6"
HOME = "script.streamselect.home"
SKIN = "skin.streamselect"
INSTALLER = "script.streamselect.installer"
ADDON = "plugin.video.xstreamship"

def readzip(raw):
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert z.testzip() is None
        return {n: z.read(n) for n in z.namelist()}

def writezip(files):
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name, raw in files.items():
            z.writestr(name, raw)
    raw = out.getvalue()
    assert readzip(raw) == files
    return raw

def change_once(src, old, new):
    assert src.count(old) == 1, (old, src.count(old))
    return src.replace(old, new, 1)

def version_xml(raw, addon, old, new):
    root = ET.fromstring(raw)
    assert root.get("id") == addon and root.get("version") == old
    # Change only the root version, not dependencies.
    src = raw.decode("utf-8")
    import re
    src, count = re.subn(r'(<addon\b[^>]*?\bversion=["\x27])' + re.escape(old) + r'(["\x27])', lambda m:m[1]+new+m[2], src, count=1)
    assert count == 1
    assert ET.fromstring(src).get("version") == new
    return src.encode("utf-8")

def update_python(files, path, transform):
    before = files[path].decode("utf-8")
    after = transform(before)
    assert before != after
    ast.parse(after, filename=path)
    files[path] = after.encode("utf-8")

def package_path(addon, version):
    return Path(addon) / (addon + "-" + version + ".zip")

def update_package(addon, old, new, patch):
    files = readzip(package_path(addon,old).read_bytes())
    files[addon+"/addon.xml"] = version_xml(files[addon+"/addon.xml"],addon,old,new)
    patch(files)
    package_path(addon,new).write_bytes(writezip(files))
    (Path(addon)/"addon.xml").write_bytes(files[addon+"/addon.xml"])
    return files

def patch_home(files):
    def edit(s):
        new = """def watchlist():
    if not enabled(TMDB):
        xbmcgui.Dialog().ok(TITLE, 'Für die Merkliste bitte TMDb Helper aktivieren.')
        return
    choices = [('TMDb: gemerkte Filme', 'tmdb_v4_watchlist', 'movie'),
               ('TMDb: gemerkte Serien', 'tmdb_v4_watchlist', 'tv'),
               ('Trakt: gemerkte Filme', 'trakt_watchlist', 'movie'),
               ('Trakt: gemerkte Serien', 'trakt_watchlist', 'tv')]
    index = xbmcgui.Dialog().select('Merkliste (TMDb / Trakt)', [x[0] for x in choices])
    if index < 0:
        return
    _, route, kind = choices[index]
    params = urlencode({'info': route, 'tmdb_type': kind})
    xbmc.executebuiltin('ActivateWindow(Videos,plugin://%s/?%s,return)' % (TMDB, params))


"""
        s=change_once(s,"def addons():",new+"def addons():")
        return change_once(s,"    elif action == 'addons':","    elif action == 'watchlist':\n        watchlist()\n    elif action == 'addons':")
    update_python(files, HOME+"/actions.py",edit)

def patch_skin(files):
    for path in (SKIN+"/xml/Home.xml",SKIN+"/xml-wide/Home.xml"):
        src=files[path].decode("utf-8")
        src=change_once(src,"<onclick>ActivateWindow(FavouritesBrowser)</onclick>",
                        "<onclick>RunScript(script.streamselect.home,action=watchlist)</onclick>")
        root=ET.fromstring(src)
        matches=[n for n in root.iter() if n.findtext("label")=="Merkliste"]
        assert len(matches)==1 and matches[0].findtext("onclick")=="RunScript(script.streamselect.home,action=watchlist)"
        files[path]=src.encode("utf-8")
    path=SKIN+"/addon.xml"
    src=files[path].decode("utf-8")
    import re
    src,n=re.subn(r'(<import\b[^>]*\baddon=["\x27]script\.streamselect\.home["\x27][^>]*\bversion=["\x27])0\.2\.8(["\x27])',r'\g<1>0.2.9\2',src)
    assert n==1
    ET.fromstring(src)
    files[path]=src.encode("utf-8")

def patch_extras(s):
    s=change_once(s,"import hashlib\n","import gzip\nimport hashlib\n")
    s=change_once(s,"'repo': None, 'url': None},  # No currently confirmed maintained source.",
                  "'repo': 'repository.xship', 'url': None},  # Reuse original if installed; otherwise verified fallback.")
    s=change_once(s,"BY_ID = {row['id']: row for row in CATALOG}",
                  """BY_ID = {row['id']: row for row in CATALOG}
KUS = {'repo': 'repository.kus.allinone',
       'url': 'https://kodi-unlimited-support.de/repo/repository.kus.allinone-3.8.zip'}
KUS_ADDONS = {'xship', 'xstream'}
MAX_INDEX = 16 * 1024 * 1024


def repo_candidates(row):
    candidates = []
    if row.get('repo') and (row.get('url') or is_installed(row['repo'])):
        candidates.append(row)
    if row['id'] in KUS_ADDONS:
        candidates.append(dict(row, **KUS))
    return candidates


def repo_status(row):
    for candidate in repo_candidates(row):
        details = addon_details(candidate['repo'])
        if details and details.get('enabled'):
            return 'Repo aktiv'
    return 'Repo fehlt oder deaktiviert'
""")
    s=change_once(s,"row['name'] + ' · ' + status,","row['name'] + ' · ' + status + ' · ' + repo_status(row),")
    s=change_once(s,"'dobbelina.github.io'}","'dobbelina.github.io', 'kodi-unlimited-support.de'}")
    start=s.index("def install_repo(row):")
    end=s.index("\ndef install_choice(",start)
    s=s[:start]+"""def enable_repo(repo_id):
    details = addon_details(repo_id)
    if not details:
        return False
    if not details.get('enabled'):
        request = json.dumps({'jsonrpc': '2.0', 'id': 78,
                              'method': 'Addons.SetAddonEnabled',
                              'params': {'addonid': repo_id, 'enabled': True}})
        xbmc.executeJSONRPC(request)
    return bool((addon_details(repo_id) or {}).get('enabled'))


def install_repo(row):
    repo_id = row.get('repo')
    if not repo_id:
        return False, 'Keine bestätigte Repository-Quelle.'
    if is_installed(repo_id):
        if not enable_repo(repo_id):
            return False, 'Repository konnte nicht aktiviert werden.'
        xbmc.executebuiltin('UpdateAddonRepos')
        return True, 'Repository vorhanden und aktiv.'
    if not row.get('url'):
        return False, 'Keine bestätigte Repository-ZIP.'
    addons_root = Path(xbmcvfs.translatePath('special://home/addons/'))
    addons_root.mkdir(parents=True, exist_ok=True)
    destination = addons_root / repo_id
    if destination.exists():
        xbmc.executebuiltin('UpdateLocalAddons')
        for _ in range(12):
            if is_installed(repo_id):
                return install_repo(row)
            if xbmc.Monitor().waitForAbort(0.5):
                break
        return False, 'Repository liegt im Dateisystem, ist aber nicht registriert.'
    stage = Path(tempfile.mkdtemp(prefix='ssrepo-', dir=str(Path(xbmcvfs.translatePath('special://temp/')))))
    try:
        content = download_repo(row['url'], repo_id)
        with zipfile.ZipFile(io.BytesIO(content)) as z:
            z.extractall(stage)
        shutil.move(str(stage / repo_id), str(destination))
        xbmc.executebuiltin('UpdateLocalAddons')
        for _ in range(20):
            if is_installed(repo_id):
                if not enable_repo(repo_id):
                    return False, 'Repository konnte nicht aktiviert werden.'
                xbmc.executebuiltin('UpdateAddonRepos')
                return True, 'Repository eingerichtet.'
            if xbmc.Monitor().waitForAbort(0.5):
                break
        return False, 'Repository kopiert, noch nicht registriert. Kodi neu starten.'
    finally:
        shutil.rmtree(stage, ignore_errors=True)


def repo_offers(repo_id, addon_id):
    # Check the repository's published index, not global Kodi addon visibility.
    # No guessed source URLs: use the installed repository's metadata.
    folder = Path(xbmcvfs.translatePath(xbmcaddon.Addon(repo_id).getAddonInfo('path')))
    root = ElementTree.parse(folder / 'addon.xml').getroot()
    extension = root.find("extension[@point='xbmc.addon.repository']")
    if extension is None:
        return False
    for node in extension.iter('info'):
        url = (node.text or '').strip()
        parsed = urlparse(url)
        if parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password:
            continue
        try:
            request = urllib.request.Request(url, headers={'User-Agent': 'StreamSelect/1.3.6 Kodi'})
            with urllib.request.urlopen(request, timeout=8) as response:
                target = urlparse(response.geturl())
                if target.scheme != 'https' or target.hostname != parsed.hostname:
                    continue
                raw = response.read(MAX_INDEX + 1)
            if len(raw) > MAX_INDEX:
                continue
            if raw[:2] == b'\\x1f\\x8b':
                with gzip.GzipFile(fileobj=io.BytesIO(raw)) as gz:
                    raw = gz.read(MAX_INDEX + 1)
            if len(raw) > MAX_INDEX:
                continue
            index = ElementTree.fromstring(raw)
            if any(a.get('id') == addon_id for a in index.iter('addon')):
                return True
        except (OSError, ValueError, ElementTree.ParseError):
            continue
    return False


def install_addon(row):
    failures = []
    for candidate in repo_candidates(row):
        repo_id = candidate['repo']
        try:
            ok, info = install_repo(candidate)
            if not ok:
                failures.append(repo_id + ': ' + info)
                continue
            if not repo_offers(repo_id, row['addon']):
                failures.append(repo_id + ': Add-on nicht im erreichbaren Index.')
                continue
            if is_installed(row['addon']):
                return True, 'Add-on vorhanden. Repository aktiv: ' + repo_id
            xbmc.executebuiltin('UpdateAddonRepos')
            if xbmc.Monitor().waitForAbort(2.0):
                return False, 'Installation abgebrochen.'
            xbmc.executebuiltin('InstallAddon(' + row['addon'] + ')')
            mon = xbmc.Monitor()
            for _ in range(40):
                if mon.abortRequested():
                    return False, 'Installation abgebrochen.'
                if is_installed(row['addon']):
                    return True, 'Add-on installiert. Repository aktiv: ' + repo_id
                mon.waitForAbort(1.0)
            # Do not silently retry after Kodi's install prompt was cancelled.
            return False, 'Kodi konnte das Add-on nicht bestätigen. Repository aktiv: ' + repo_id
        except Exception as exc:
            failures.append(repo_id + ': ' + type(exc).__name__ + ': ' + str(exc))
    return False, '; '.join(failures) or 'Keine verifizierte Repository-Quelle verfügbar.'

""" + s[end:]
    s=change_once(s,"    if row.get('url') is None:\n","    if not repo_candidates(row):\n")
    s=change_once(s,"names = [r['name'] + (' ✓' if is_installed(r['addon']) else '') for r in visible]",
                  "names = [r['name'] + (' ✓' if is_installed(r['addon']) else '') + ' · ' + repo_status(r) for r in visible]")
    return s

def smoke_test_extras(source):
    # Stub only the module dependencies; never execute Kodi or network calls.
    import types
    from unittest.mock import patch
    modules={name: types.ModuleType(name) for name in ('xbmc','xbmcaddon','xbmcgui','xbmcplugin','xbmcvfs')}
    with patch.dict(sys.modules,modules):
        env={}
        exec(compile(source,'streamselect_extras.py','exec'),env)
        rows=env['BY_ID']
        enabled=set()
        env['is_installed']=lambda a:a in enabled
        assert [x['repo'] for x in env['repo_candidates'](rows['xship'])]==['repository.kus.allinone']
        enabled.add('repository.xship')
        assert [x['repo'] for x in env['repo_candidates'](rows['xship'])]==['repository.xship','repository.kus.allinone']
        assert [x['repo'] for x in env['repo_candidates'](rows['xstream'])]==['repository.xstream','repository.kus.allinone']
        assert [x['repo'] for x in env['repo_candidates'](rows['cumination'])]==['repository.dobbelina']
        calls=[]
        env['install_repo']=lambda r:(calls.append(r['repo']) or True,'ok')
        env['repo_offers']=lambda repo,addon:repo=='repository.kus.allinone'
        enabled.add('plugin.video.xship')
        ok,msg=env['install_addon'](rows['xship'])
        assert ok and calls==['repository.xship','repository.kus.allinone'] and 'repository.kus.allinone' in msg
        calls.clear()
        env['repo_offers']=lambda repo,addon:True
        ok,msg=env['install_addon'](rows['xship'])
        assert ok and calls==['repository.xship']
        calls.clear()
        env['repo_offers']=lambda repo,addon:False
        assert not env['install_addon'](rows['xship'])[0]

def update_index():
    path=Path('addons.xml')
    root=ET.fromstring(path.read_bytes())
    for addon in (HOME,SKIN,INSTALLER):
        old=root.find("addon[@id='%s']"%addon)
        assert old is not None
        i=list(root).index(old)
        root.remove(old)
        root.insert(i,ET.fromstring((Path(addon)/'addon.xml').read_bytes()))
    ET.indent(root,space='  ')
    raw=ET.tostring(root,encoding='utf-8',xml_declaration=True)+b'\n'
    path.write_bytes(raw)
    Path('addons.xml.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n',encoding='ascii')

def stage_skin():
    update_package(HOME,'0.2.8','0.2.9',patch_home)
    update_package(SKIN,'1.0.1','1.0.2',patch_skin)

def stage_installer(skin_commit):
    src=package_path(INSTALLER,BASE).read_bytes()
    outer=readzip(src)
    prefix=INSTALLER+'/'
    manifest=json.loads(outer[prefix+'resources/manifest.json'])
    old_payload=outer[prefix+'resources/payload.zip']
    assert hashlib.sha256(old_payload).hexdigest()==manifest['sha256']
    payload=readzip(old_payload)
    extra=ADDON+'/resources/lib/streamselect_extras.py'
    old_extra=payload[extra]
    update_python(payload,extra,patch_extras)
    smoke_test_extras(payload[extra].decode('utf-8'))
    payload[ADDON+'/addon.xml']=version_xml(payload[ADDON+'/addon.xml'],ADDON,BASE,NEW)
    old=readzip(old_payload)
    assert {k for k in old if old[k]!=payload[k]}=={extra,ADDON+'/addon.xml'}
    assert old.keys()==payload.keys()
    raw=writezip(payload)
    manifest['version']=NEW
    manifest['sha256']=hashlib.sha256(raw).hexdigest()
    for pkg in manifest['packages']:
        if pkg['id']==ADDON:
            pkg['version']=pkg['minimum']=NEW
    for pkg in manifest['skin_packages']:
        ver={HOME:'0.2.9',SKIN:'1.0.2'}[pkg['id']]
        p=package_path(pkg['id'],ver)
        data=p.read_bytes()
        pkg.update(version=ver,minimum=ver,
                   url='https://raw.githubusercontent.com/pawo81/streamselect-kodi/'+skin_commit+'/'+p.as_posix(),
                   size=len(data),
                   git_blob_sha=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())
    outer[prefix+'resources/payload.zip']=raw
    outer[prefix+'resources/manifest.json']=(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n').encode()
    outer[prefix+'addon.xml']=version_xml(outer[prefix+'addon.xml'],INSTALLER,BASE,NEW)
    outer[prefix+'NEU_IN_1_3_6.txt']=("Merkliste: TMDb/Trakt statt globale Favoriten; vorhandene Favoriten bleiben unverändert.\nRepositorys: Original bevorzugen, KUS-Fallback für xShip/xStream, vorhandene Add-ons nachrüsten.\nSuch- und Wiedergabecode unverändert. PIN bleibt erhalten.\n").encode()
    package_path(INSTALLER,NEW).write_bytes(writezip(outer))
    (Path(INSTALLER)/'addon.xml').write_bytes(outer[prefix+'addon.xml'])
    update_index()
    print('ZIP-Prüfung, Syntax, Merkliste und Repository-Fallback-Tests erfolgreich.')

if __name__=='__main__':
    if sys.argv[1]=='skin':
        stage_skin()
    elif sys.argv[1]=='installer':
        stage_installer(sys.argv[2])
    else:
        raise SystemExit('skin | installer <skin commit>')
