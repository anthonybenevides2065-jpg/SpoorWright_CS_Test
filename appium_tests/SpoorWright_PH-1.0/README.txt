SPOORWRIGHT PH  -  VERSION 1.0.1  (Android, Python)

What it does
  Reads an Android screen through Appium and writes a text report for engineers:
  every element, what identifies it, the best locator (Appium Python client,
  AppiumBy), and whether the element is steady, triggered by something you did,
  or comes and goes. Same report idea as Super-Capture in the browser extension.

What you need
  Python 3.8 or newer. Nothing to install: it talks to the Appium server over
  plain HTTP. A running Appium 2 or 3 server with the UiAutomator2 driver, and
  an Android device or emulator.

Use it
  1. Start Appium and your device or emulator as you normally do.
  2. Edit caps.json. As shipped it connects to the phone with that udid and reads whatever app
     is open on screen: open the app first. To make Appium launch the app, add
     "appium:appPackage" and "appium:appActivity" lines. The file must hold ONE { } block only.
     Or use an existing session's id (below).
  3. Run:
       python spoorwright_ph.py capture --server http://127.0.0.1:4723 --caps caps.json
     or, with a session that is already running:
       python spoorwright_ph.py capture --session SESSION_ID
  4. For 2 minutes (--capture 120) it reads the screen once a second. Use the
     app. When you do something, type it and press Enter ('tapped Menu'). That
     is how an element that appears afterwards is listed as TRIGGERED.
  5. After the time is up it waits until the screen has been unchanged for 10
     seconds (--steady 10), then locks. If the screen never settles it locks
     after 60 more seconds (--cap 60) and says so. Type 'stop' to end early.
  6. The report is written as ph-report-<date>-<time>.txt (or use --out).

One saved screen, no phone needed
  python spoorwright_ph.py snapshot --source page_source.xml
  (page_source.xml is the XML from Appium Inspector's source panel.)

Options
  --scope interactive|all   interactive (default): clickable, checkable,
                            scrollable, fields, buttons, anything with a
                            resource-id. all: every element.

Locator order (first one that matches this element and no other)
  accessibility id (content-desc), resource-id, resource-id plus text, text
  (UiSelector), then XPath on class and attribute. If nothing is unique it uses
  a numbered XPath and flags it as position-based.

Limits of 1.0
  - Android only. iOS (XCUITest) is not started.
  - The phone gives no feed of your taps, so TRIGGERED depends on the notes you
    type. Without notes, a late element is 'steady, arrived late' or 'comes and
    goes'.
  - Typed text and passwords are never recorded; fields are named by their
    content-desc or hint.
  - Elements are told apart between readings by class, id, label and order, so
    an element whose text changes (a clock) is listed as comes and goes.
  - Tested against saved page-source samples and a fake Appium server. It has
    NOT been run against a real device or a real Appium server yet.
  - Only the locator checking is against the screen it was seen on; XPath
    behavior on UiAutomator2 may differ slightly from the test.

Test:  python test_spoorwright_ph.py
