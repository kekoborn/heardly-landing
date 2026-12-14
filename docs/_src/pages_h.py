# -*- coding: utf-8 -*-
"""Heardly for Zoom: the participant bot (Zoom Marketplace support/documentation URL).

The page is English-only on purpose. The generator and build_site.py want both
language slots, so every text element is written once and emitted into both
spans by _both(): the Russian build shows the same English text.
"""
import re

PAGES = {}

_RAW = """
    <h2 id="what">What it does</h2>
    <p>Heardly for Zoom brings a visible participant, <b>Heardly AI Notetaker</b> (listed as “Heardly AI Notetaker · heardly.pro · live transcription”), into your Zoom meeting. It hears each participant separately, so every transcript line carries the participant’s real name instead of a generic “Computer” label.</p>
    <p>Speech is recognized locally on your Mac (Parakeet model). Audio and text are not sent to Heardly servers. See <a href="/privacy/en/">Privacy</a> below.</p>

    <h2 id="requirements">Requirements</h2>
    <ul>
      <li>A Mac with Apple Silicon, macOS 14 or later.</li>
      <li>Heardly installed (<a href="install.html">Install and first launch</a>).</li>
      <li>A Zoom account that hosts the meeting: the bot joins meetings hosted by the signed-in account.</li>
      <li>Heardly’s Zoom sign-in: <b>Settings &gt; Integrations &gt; Zoom &gt; Sign in with Zoom</b>, then allow access in the browser.</li>
    </ul>

    <h2 id="use">How to use</h2>
    <ol class="steps">
      <li>
        <b>Sign in once</b>
        <p>Open Heardly Settings &gt; Integrations &gt; Zoom and click Sign in with Zoom. Allow access in the browser window that opens.</p>
      </li>
      <li>
        <b>Start or join your meeting</b>
        <p>Use the Zoom account you signed in with: it has to be the host of the meeting.</p>
      </li>
      <li>
        <b>Connect the bot</b>
        <p>In the Heardly recording window click <b>Zoom</b>. Heardly connects to your current meeting automatically.</p>
      </li>
    </ol>
    <p>Other ways to connect:</p>
    <ul>
      <li>Enable <b>Join my meeting automatically when recording starts</b>, and the bot joins whenever you start a recording.</li>
      <li>Paste an invite link or meeting ID and the passcode manually.</li>
    </ul>
    <p>The host is asked to allow recording permission for the bot. The bot joins muted and sends no video of its own besides its logo tile.</p>

    <h2 id="status">What you see</h2>
    <p>Heardly shows the connection status in the recording window. A green check means the bot is connected to the meeting.</p>

    <h2 id="trouble">Troubleshooting</h2>
    <h3 id="t-none">“No open meeting”</h3>
    <p>Start the meeting first, with the same Zoom account you signed in with. A scheduled meeting must have actually started.</p>
    <h3 id="t-wait">“In the waiting room”</h3>
    <p>The host has to admit Heardly AI Notetaker.</p>
    <h3 id="t-perm">“No recording permission”</h3>
    <p>The host has to allow it for Heardly AI Notetaker in the participant list. Then click Request again in Heardly.</p>
    <h3 id="t-removed">“Heardly was removed by the host and cannot rejoin”</h3>
    <p>Zoom blocks removed participants by default. In your Zoom web settings, go to Meetings &gt; In Meeting (Basic) and enable “Allow removed participants to rejoin”, or start a new meeting. To stop the bot, use Disconnect in Heardly instead of Remove.</p>
    <h3 id="t-locked">“The meeting is locked or restricted”</h3>
    <p>Zoom did not let the bot in. Unlock the meeting or relax its restrictions, then connect again.</p>
    <h3 id="t-signin">“Zoom sign-in expired”</h3>
    <p>Sign in again: Settings &gt; Integrations &gt; Zoom &gt; Sign in with Zoom.</p>
    <h3 id="t-quality">The transcript is inaccurate</h3>
    <p>Quality depends on the audio quality and the language. Recognition covers Russian and 24 other European languages.</p>

    <h2 id="privacy">Privacy</h2>
    <p>Speech is recognized locally on your Mac. Audio and text are not sent to Heardly servers. Full details: <a href="/privacy/en/">Privacy policy</a>.</p>

    <h2 id="disconnect">Disconnect and revoke access</h2>
    <ul>
      <li>Click <b>Disconnect</b> in Heardly to remove the bot from the meeting.</li>
      <li>Click <b>Sign out</b> in Settings &gt; Integrations &gt; Zoom to end Heardly’s Zoom sign-in.</li>
      <li>To revoke access on Zoom’s side: Zoom Marketplace &gt; Manage &gt; Installed Apps &gt; Remove.</li>
    </ul>

    <h2 id="support">Support</h2>
    <p>Write to <a href="mailto:support@kekoborn.ru">support@kekoborn.ru</a>. More ways to get help: <a href="support.html">Report a problem</a>.</p>
    <p>Looking for transcription without a bot in the meeting? See <a href="live-zoom.html">A Zoom call</a>.</p>

    <div class="note">
      <p>Heardly is not affiliated with Zoom. Zoom is a trademark of Zoom Video Communications, Inc.</p>
    </div>
"""


def _both(raw):
    def wrap(m):
        t, attrs, inner = m.group(1), m.group(2), m.group(3)
        return (f'<{t}{attrs}><span lang="ru">{inner}</span>'
                f'<span lang="en">{inner}</span></{t}>')
    # h2/h3/p/li never nest each other here; inner may hold inline tags
    return re.sub(r"<(h2|h3|p|li)([^>]*)>(.*?)</\1>", wrap, raw, flags=re.S)


def _steps(raw):
    # <b>Title</b><p>..</p> inside steps: duplicate the bold title too
    return re.sub(r"(<li>\s*)<b>([^<]*)</b>",
                  lambda m: f'{m.group(1)}<b><span lang="ru">{m.group(2)}</span><span lang="en">{m.group(2)}</span></b>', raw)


_TITLE = "Heardly for Zoom"
_LEDE = ("Heardly AI Notetaker joins your Zoom meeting as a visible participant and hears everyone "
         "separately, so every transcript line carries a real name. Recognition runs on your Mac.")

PAGES["zoom"] = {
    "group_ru": "Calls and meetings", "group_en": "Calls and meetings",
    "title_ru": _TITLE, "title_en": _TITLE,
    "lede_ru": _LEDE, "lede_en": _LEDE,
    "body": _both(_steps(_RAW)),
}
