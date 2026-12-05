# SpoorWright PH v1.0.1 (Android)
# Reads an Android screen through Appium and writes a text report of every element:
# what identifies it, the best locator (Appium Python client), and whether it is
# steady, triggered by something you did, or comes and goes.
#
# Needs only Python 3.8 or newer. No packages to install.
#
#   python spoorwright_ph.py snapshot --source page_source.xml
#   python spoorwright_ph.py capture --server http://127.0.0.1:4723 --caps caps.json
#   python spoorwright_ph.py capture --server http://127.0.0.1:4723 --session SESSION_ID

import argparse
import json
import sys
import threading
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime

VERSION = '1.0.1'

# ---------------------------------------------------------------------
# Reading the screen
# ---------------------------------------------------------------------

TYPE_NAMES = {
    'EditText': 'text field', 'AutoCompleteTextView': 'text field', 'Button': 'button', 'ImageButton': 'image button',
    'CheckBox': 'checkbox', 'RadioButton': 'radio button', 'Switch': 'switch', 'ToggleButton': 'toggle button',
    'Spinner': 'dropdown (spinner)', 'TextView': 'text', 'ImageView': 'image', 'SeekBar': 'slider',
    'ProgressBar': 'progress indicator', 'RecyclerView': 'scrolling list', 'ListView': 'scrolling list',
    'ScrollView': 'scrolling area', 'WebView': 'web view', 'Toolbar': 'toolbar', 'TabWidget': 'tabs'
}

INTERACTIVE_CLASSES = ('EditText', 'Button', 'CheckBox', 'RadioButton', 'Switch', 'Spinner', 'SeekBar', 'ImageButton', 'AutoCompleteTextView')


class Node:
    # One element from the page source
    def __init__(self, tag, attrs, position):
        self.cls = tag
        self.short = tag.split('.')[-1]
        self.attrs = attrs
        self.rid = attrs.get('resource-id', '')
        self.text = attrs.get('text', '')
        self.desc = attrs.get('content-desc', '')
        self.hint = attrs.get('hint', '')
        self.position = position          # the order in the page source, from 1
        self.key = None

    def flag(self, name):
        return self.attrs.get(name) == 'true'

    def is_editable(self):
        return self.short in ('EditText', 'AutoCompleteTextView')

    def is_interactive(self):
        return (self.flag('clickable') or self.flag('long-clickable') or self.flag('checkable') or self.flag('scrollable')
                or self.short in INTERACTIVE_CLASSES or self.rid != '' and self.short != 'FrameLayout')

    def displayed(self):
        # Older servers leave 'displayed' out: everything in the source is taken as visible then
        return self.attrs.get('displayed', 'true') == 'true'

    def name(self):
        # What a person would call it. Typed text is never used, only the fixed label or hint.
        if self.is_editable():
            return self.desc or self.hint or self.rid.split('/')[-1] or ''
        return self.desc or self.text or self.hint or self.rid.split('/')[-1] or ''

    def kind(self):
        base = TYPE_NAMES.get(self.short, self.short)
        flags = []
        if not self.flag('enabled'):
            flags.append('disabled')
        if self.flag('checkable') and self.flag('checked'):
            flags.append('checked')
        if self.flag('password'):
            flags.append('password')
        if self.flag('focused'):
            flags.append('has focus')
        return base + (', ' + ', '.join(flags) if flags else '')


def parse_source(xml_text):
    # Returns the elements in page order. The page source is XML with the class as the tag.
    root = ET.fromstring(xml_text)
    nodes = []
    for position, element in enumerate(root.iter(), start=1):
        if element.tag in ('hierarchy', 'AppiumAUT'):
            continue
        nodes.append(Node(element.tag, dict(element.attrib), position))
    # The same element in two snapshots has to get the same key: class, id, label and the
    # number of earlier elements that look just the same
    seen = {}
    for node in nodes:
        base = (node.cls, node.rid, node.desc, node.hint, '' if node.is_editable() else node.text)
        seen[base] = seen.get(base, 0) + 1
        node.key = base + (seen[base],)
    return nodes


# ---------------------------------------------------------------------
# Locators
# ---------------------------------------------------------------------

def xpath_quote(value):
    if '"' not in value:
        return '"' + value + '"'
    if "'" not in value:
        return "'" + value + "'"
    return None


def ui_quote(value):
    return '"' + value.replace('\\', '\\\\').replace('"', '\\"') + '"'


def py_quote(value):
    return json.dumps(value)


def candidates(node):
    # Each: (strategy, value, plain-language reason, test that says which elements it matches)
    out = []
    if node.desc:
        out.append(('ACCESSIBILITY_ID', node.desc, 'uses the accessibility id (content-desc), which is made for test tools',
                    lambda n, v=node.desc: n.desc == v, '//*[@content-desc=%s]' % xpath_quote(node.desc)))
    if node.rid:
        out.append(('ID', node.rid, 'uses the resource-id',
                    lambda n, v=node.rid: n.rid == v, '//*[@resource-id=%s]' % xpath_quote(node.rid)))
    if node.rid and node.text and not node.is_editable():
        out.append(('ANDROID_UIAUTOMATOR', 'new UiSelector().resourceId(%s).text(%s)' % (ui_quote(node.rid), ui_quote(node.text)),
                    'uses the resource-id together with the text', lambda n, r=node.rid, t=node.text: n.rid == r and n.text == t,
                    '//*[@resource-id=%s and @text=%s]' % (xpath_quote(node.rid), xpath_quote(node.text))))
    if node.text and not node.is_editable():
        out.append(('ANDROID_UIAUTOMATOR', 'new UiSelector().text(%s)' % ui_quote(node.text),
                    'uses the visible text, so it breaks if the wording or the language changes',
                    lambda n, v=node.text: n.text == v and not n.is_editable(), '//*[@text=%s]' % xpath_quote(node.text)))
    if node.hint and node.is_editable():
        out.append(('ANDROID_UIAUTOMATOR', 'new UiSelector().className(%s).text(%s)' % (ui_quote(node.cls), ui_quote(node.hint)),
                    'uses the hint', lambda n, v=node.hint, c=node.cls: n.cls == c and n.hint == v,
                    '//%s[@hint=%s]' % (node.cls, xpath_quote(node.hint))))
    # XPath on attributes
    for field, label in (('desc', 'content-desc'), ('text', 'text')):
        value = getattr(node, field)
        if value and not (field == 'text' and node.is_editable()):
            q = xpath_quote(value)
            if q:
                out.append(('XPATH', '//%s[@%s=%s]' % (node.cls, label, q), 'uses the class and the ' + label + ' in XPath (slow on a phone)',
                            lambda n, v=value, f=field, c=node.cls: n.cls == c and getattr(n, f) == v,
                            '//%s[@%s=%s]' % (node.cls, label, q)))
    return out


def best_locator(node, nodes):
    # The first candidate that matches this element and no other. If none does, an index XPath
    # on the best shared candidate, flagged.
    shared = None
    for by, value, why, test, xp in candidates(node):
        count = sum(1 for n in nodes if test(n))
        if count == 1:
            return {'by': by, 'value': value, 'why': why, 'warn': weak_note(by, value), 'verified': True}
        if shared is None and count > 1:
            shared = (test, xp, count)
    same_class = [n for n in nodes if n.cls == node.cls]
    if shared:
        test, xp, count = shared
        matches = [n for n in nodes if test(n)]
        index = matches.index(node) + 1
        return {'by': 'XPATH', 'value': '(%s)[%d]' % (xp, index),
                'why': 'the best attribute is shared by %d elements, so this picks number %d of them' % (count, index),
                'warn': 'Position-based: it breaks if the order on the screen changes.', 'verified': True}
    index = same_class.index(node) + 1
    return {'by': 'XPATH', 'value': '(//%s)[%d]' % (node.cls, index),
            'why': 'no id, label or text to use, so it counts elements of the same class',
            'warn': 'Position-based: it breaks if anything is added above it. Ask the developers for an accessibility id.', 'verified': True}


def weak_note(by, value):
    if by == 'XPATH':
        return 'XPath is the slowest strategy on a phone. Use it only when nothing else works.'
    if by == 'ANDROID_UIAUTOMATOR' and 'text(' in value:
        return 'Depends on the visible wording: a language or copy change breaks it.'
    return ''


def code_line(loc):
    # Appium Python client
    return 'driver.find_element(AppiumBy.%s, %s)' % (loc['by'], py_quote(loc['value']))


# ---------------------------------------------------------------------
# Watching the screen over time
# ---------------------------------------------------------------------

class Watch:
    def __init__(self, scope='interactive', trigger_window=3.0, max_elements=2500):
        self.scope = scope
        self.trigger_window = trigger_window
        self.max_elements = max_elements
        self.records = {}       # key -> record
        self.order = []
        self.markers = []       # (time, note)
        self.last_keys = None
        self.last_change = 0.0
        self.truncated = 0
        self.snapshots = 0

    def wanted(self, node):
        if node.cls.endswith('hierarchy'):
            return False
        return True if self.scope == 'all' else node.is_interactive()

    def marker_for(self, t):
        # The most recent thing the person said they did, if it was just before t
        for when, note in reversed(self.markers):
            if when <= t and t - when <= self.trigger_window:
                return (note, t - when)
        return None

    def add_marker(self, t, note):
        self.markers.append((t, note))

    def feed(self, t, nodes):
        # Takes one snapshot. Returns True when the set of elements shown changed.
        self.snapshots += 1
        shown = [n for n in nodes if self.wanted(n)]
        present = set()
        for node in shown:
            if node.displayed():
                present.add(node.key)
        first = self.last_keys is None
        for node in shown:
            rec = self.records.get(node.key)
            if rec is None:
                if len(self.records) >= self.max_elements:
                    self.truncated += 1
                    continue
                rec = {'node': node, 'loc': best_locator(node, nodes), 'start_visible': first and node.displayed(),
                       'on': False, 'since': None, 'visible_time': 0.0, 'appear': [], 'leave': []}
                self.records[node.key] = rec
                self.order.append(node.key)
        for key in self.order:
            rec = self.records[key]
            here = key in present
            if here and not rec['on']:
                rec['on'] = True
                rec['since'] = t
                if not first:
                    rec['appear'].append((t, self.marker_for(t)))
            elif not here and rec['on']:
                rec['on'] = False
                rec['visible_time'] += t - rec['since']
                rec['leave'].append((t, self.marker_for(t)))
        changed = (not first) and present != self.last_keys
        if changed or first:
            self.last_change = t
        self.last_keys = present
        return changed

    def lock(self, t):
        for rec in self.records.values():
            if rec['on']:
                rec['visible_time'] += t - rec['since']
                rec['end_visible'] = True
            else:
                rec['end_visible'] = False
        self.locked_at = t

    def behavior(self, rec):
        a, d = rec['appear'], rec['leave']
        if not a and not d:
            return 'steady'
        if a and all(x[1] for x in a) and len(d) <= len(a):
            return 'triggered'
        if not a and all(x[1] for x in d):
            return 'triggered'
        if a and not d and rec.get('end_visible'):
            return 'steady'
        return 'comes'


def run_capture(client, watch, capture, steady, cap, poll, clock=time.time, sleep=time.sleep, log=print):
    # Watches for 'capture' seconds, then until the screen has been unchanged for 'steady'
    # seconds (or 'cap' more seconds have passed), then locks the list.
    start = clock()
    now = lambda: clock() - start
    note = ''
    watch.feed(0.0, parse_source(client.source()))
    phase = 'capturing'
    settle_from = None
    while True:
        sleep(poll)
        t = now()
        try:
            watch.feed(t, parse_source(client.source()))
        except (urllib.error.URLError, ET.ParseError) as err:
            log('  could not read the screen (%s), trying again' % err)
            continue
        if phase == 'capturing' and t >= capture:
            phase = 'settling'
            settle_from = t
            log('  %s: capture time is up, waiting for the screen to be steady for %s s' % (stamp(t), steady))
        if phase == 'settling':
            if t - watch.last_change >= steady:
                note = 'locked at %s, after the screen was steady for %s s' % (stamp(t), steady)
                break
            if t - settle_from >= cap:
                note = 'locked at %s. The screen never stayed steady for %s s (still changing after %s s of waiting), so this is the state it was in then' % (stamp(t), steady, cap)
                break
        if client.stop_requested:
            note = 'stopped by you at %s, before the screen was confirmed steady' % stamp(t)
            break
    watch.lock(now())
    return note


def stamp(t):
    return '%d:%02d' % (int(t) // 60, int(t) % 60)


# ---------------------------------------------------------------------
# The report
# ---------------------------------------------------------------------

def trim(text, n):
    text = ' '.join((text or '').split())
    return text if len(text) <= n else text[:n - 1] + '…'


def identifiers(node):
    bits = []
    if node.rid:
        bits.append('resource-id="%s"' % node.rid)
    if node.desc:
        bits.append('content-desc="%s"' % trim(node.desc, 60))
    if node.text and not node.is_editable():
        bits.append('text="%s"' % trim(node.text, 60))
    if node.hint:
        bits.append('hint="%s"' % trim(node.hint, 60))
    bits.append('class="%s"' % node.cls)
    if node.attrs.get('package'):
        bits.append('package="%s"' % node.attrs['package'])
    if node.attrs.get('bounds'):
        bits.append('bounds=%s' % node.attrs['bounds'])
    return bits


def wrap(label, text, width=100):
    indent = ' ' * 20
    words, lines, cur = str(text).split(' '), [], ''
    for w in words:
        if cur and len(cur + ' ' + w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + ' ' + w) if cur else w
    lines.append(cur)
    return '      ' + (label + ' ' * 14)[:14] + ('\n' + indent).join(lines)


def behavior_text(watch, rec, kind):
    a, d = rec['appear'], rec['leave']
    if kind == 'steady':
        if not a and not d:
            return 'On the screen from the start to the end.' if rec['start_visible'] else 'In the page source the whole time but never shown on screen.'
        return 'Not there at the start. It appeared at %.1f s with nothing you reported causing it, and stayed. Treat it as arriving late: a test should wait for it.' % a[0][0]
    if kind == 'triggered':
        if a:
            note, after = a[0][1]
            text = '%s. It appeared at %.1f s, %.1f s after you reported "%s".' % ('On the screen at the start, then left and came back' if rec['start_visible'] else 'Not on the screen at the start', a[0][0], after, note)
            if len(a) > 1:
                text += ' It appeared %d times, each right after something you reported.' % len(a)
            text += (' It left again at %.1f s.' % d[0][0]) if d else ' It was still there when the list was locked.'
        else:
            note, after = d[0][1]
            text = 'On the screen at the start. It left at %.1f s, %.1f s after you reported "%s".' % (d[0][0], after, note)
        return text + ' To use it, do the trigger first and wait for the element.'
    unmarked = len([x for x in a if not x[1]])
    text = '%s It appeared %d time(s) and left %d time(s). It was on screen for %.1f s in all.' % (
        'On the screen at the start.' if rec['start_visible'] else 'Not on the screen at the start.', len(a), len(d), rec['visible_time'])
    if unmarked:
        text += ' %d appearance(s) had nothing you reported just before: it comes by itself, on a timer or from the app.' % unmarked
    return text + ' It may not be there when a test looks for it: wait for it, and do not rely on it staying.'


def build_report(watch, note, source_label, capture_seconds=None):
    entries = []
    for key in watch.order:
        rec = watch.records[key]
        entries.append((watch.behavior(rec), rec))
    counts = {k: len([e for e in entries if e[0] == k]) for k in ('steady', 'triggered', 'comes')}
    out = []
    out.append('SPOORWRIGHT PH SUPER-CAPTURE REPORT (ANDROID)')
    out.append('=' * 44)
    out.append('Source        : ' + source_label)
    out.append('Captured      : ' + datetime.now().strftime('%Y-%m-%d %H:%M') + ' (local time)')
    if capture_seconds is not None:
        out.append('Watched       : a %s capture window, then %s. %d screen readings.' % (stamp(capture_seconds), note, watch.snapshots))
    out.append('Locators for  : Appium Python client (AppiumBy)')
    out.append('Scope         : ' + ('every element' if watch.scope == 'all' else 'interactive elements (clickable, checkable, scrollable, fields, buttons, anything with a resource-id)'))
    out.append('Listed        : %d elements: %d steady, %d with a trigger, %d come and go' % (len(entries), counts['steady'], counts['triggered'], counts['comes']))
    if watch.truncated:
        out.append('Not listed    : %d more elements after the limit of %d' % (watch.truncated, watch.max_elements))
    out.append('')
    out.append('HOW TO READ THIS')
    out.append('  STEADY          there the whole time (or arrived late and stayed)')
    out.append('  TRIGGERED       appeared or left within %.0f s of something you reported while capturing. The trigger is named.' % watch.trigger_window)
    out.append('  COMES AND GOES  appeared and left with nothing you reported: toasts, loaders, timers, redraws.')
    out.append('  Every locator was checked against the screen it was seen on: it matches that element and no other,')
    out.append('  unless it says otherwise. Position-based locators are flagged. What is typed into fields is never recorded.')
    out.append('  The phone has no feed of your taps, so TRIGGERED needs you to type what you did (the capture command')
    out.append('  asks for it). Without that, an element shown by a tap is listed as comes and goes or arriving late.')
    out.append('')
    n = 0
    for kind, title in (('triggered', 'TRIGGERED'), ('comes', 'COMES AND GOES'), ('steady', 'STEADY')):
        section = [e for e in entries if e[0] == kind]
        heading = '%s (%d)' % (title, len(section))
        out.append(heading)
        out.append('-' * len(heading))
        if not section:
            out.append('  (none)')
        for _, rec in section:
            n += 1
            node = rec['node']
            label = '"%s"' % trim(node.name(), 60) if node.name() else '(unnamed)'
            out.append('')
            out.append('  [%d] %s  — %s' % (n, label, node.kind()))
            out.append(wrap('Behavior', behavior_text(watch, rec, kind)))
            out.append(wrap('Identifiers', '  '.join(identifiers(node))))
            loc = rec['loc']
            out.append('      Locator       ' + code_line(loc))
            out.append(wrap('Why', loc['why']))
            if loc['warn']:
                out.append(wrap('Careful', loc['warn']))
        out.append('')
    return '\n'.join(out)


# ---------------------------------------------------------------------
# Talking to Appium (plain HTTP, W3C protocol)
# ---------------------------------------------------------------------

class Client:
    def __init__(self, server, caps=None, session=None):
        self.server = server.rstrip('/')
        self.session = session
        self.owns = False
        self.stop_requested = False
        if session is None:
            reply = self.call('POST', '/session', {'capabilities': {'alwaysMatch': caps or {}, 'firstMatch': [{}]}})
            self.session = reply['value']['sessionId']
            self.owns = True

    def call(self, method, path, body=None):
        data = json.dumps(body).encode() if body is not None else None
        request = urllib.request.Request(self.server + path, data=data, method=method, headers={'Content-Type': 'application/json'})
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.loads(response.read().decode() or '{}')

    def source(self):
        return self.call('GET', '/session/%s/source' % self.session)['value']

    def close(self):
        if self.owns:
            try:
                self.call('DELETE', '/session/' + self.session)
            except Exception:
                pass


def read_markers(watch, start, client):
    # Type what you just did and press Enter. Type 'stop' to end the capture early.
    for line in sys.stdin:
        text = line.strip()
        if not text:
            continue
        if text.lower() == 'stop':
            client.stop_requested = True
            return
        watch.add_marker(time.time() - start, text)
        print('  noted: ' + text)


# ---------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------

def save(text, path):
    with open(path, 'w', encoding='utf-8') as handle:
        handle.write(text)
    print('Report written to ' + path)


def load_caps(path):
    # Reads the capabilities file. A typing slip in it gets a plain message, not a traceback.
    try:
        with open(path, encoding='utf-8') as handle:
            caps = json.load(handle)
    except FileNotFoundError:
        sys.exit('Cannot find the capabilities file: ' + path)
    except json.JSONDecodeError as err:
        sys.exit('The capabilities file %s is not valid JSON: %s (line %d, column %d).\n'
                 'The file must hold ONE block that starts with { and ends with }. Nothing may come after the closing }.\n'
                 'A second copy pasted below the first, or stray text after it, causes this exact message.' % (path, err.msg, err.lineno, err.colno))
    if not isinstance(caps, dict):
        sys.exit('The capabilities file must hold one { ... } block.')
    return caps


def main(argv=None):
    parser = argparse.ArgumentParser(description='SpoorWright PH v%s: Android screen report through Appium' % VERSION)
    sub = parser.add_subparsers(dest='command', required=True)
    snap = sub.add_parser('snapshot', help='report on one saved page source (an XML file)')
    snap.add_argument('--source', required=True)
    cap = sub.add_parser('capture', help='watch a live screen through an Appium server')
    cap.add_argument('--server', default='http://127.0.0.1:4723')
    cap.add_argument('--caps', help='JSON file of capabilities, to start a new session')
    cap.add_argument('--session', help='id of an Appium session that is already running')
    cap.add_argument('--capture', type=float, default=120, help='seconds to watch (default 120)')
    cap.add_argument('--steady', type=float, default=10, help='seconds the screen must stay unchanged (default 10)')
    cap.add_argument('--cap', type=float, default=60, help='most extra seconds to wait for a steady screen (default 60)')
    cap.add_argument('--poll', type=float, default=1.0, help='seconds between screen readings (default 1)')
    for p in (snap, cap):
        p.add_argument('--scope', choices=('interactive', 'all'), default='interactive')
        p.add_argument('--out', help='report file name')
    args = parser.parse_args(argv)

    stampname = datetime.now().strftime('%Y%m%d-%H%M')
    if args.command == 'snapshot':
        watch = Watch(args.scope)
        with open(args.source, encoding='utf-8') as handle:
            watch.feed(0.0, parse_source(handle.read()))
        watch.lock(0.0)
        report = build_report(watch, '', 'saved page source ' + args.source)
        report = report.replace('Watched       : ', '')
        save(report, args.out or 'ph-report-%s.txt' % stampname)
        return 0

    if not args.caps and not args.session:
        parser.error('capture needs --caps (to start a session) or --session (to use one that is running)')
    caps = None
    if args.caps:
        caps = load_caps(args.caps)
    try:
        client = Client(args.server, caps, args.session)
    except urllib.error.HTTPError as err:
        detail = err.read().decode(errors='replace')[:600]
        sys.exit('Appium refused the session (HTTP %s). Appium says:\n%s\nCheck the phone is connected (adb devices) and the capabilities.' % (err.code, detail))
    except urllib.error.URLError as err:
        sys.exit('Cannot reach an Appium server at %s (%s). Start it first with: appium' % (args.server, err.reason))
    watch = Watch(args.scope)
    start = time.time()
    threading.Thread(target=read_markers, args=(watch, start, client), daemon=True).start()
    print('Watching for %s s. Use the app. Type what you did and press Enter (for example: tapped Menu).' % args.capture)
    print('Type stop and press Enter to end early.')
    try:
        note = run_capture(client, watch, args.capture, args.steady, args.cap, args.poll)
    finally:
        client.close()
    report = build_report(watch, note, args.server + ' session ' + str(client.session), args.capture)
    save(report, args.out or 'ph-report-%s.txt' % stampname)
    return 0


if __name__ == '__main__':
    sys.exit(main())
