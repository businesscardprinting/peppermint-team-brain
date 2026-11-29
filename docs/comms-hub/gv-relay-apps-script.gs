/**
 * PP GV Text Relay — runs as info@printpeppermint.com (the Google Voice owner).
 * The admin ticket reply POSTs here; this replies in Gmail to the customer's
 * ...@txt.voice.google.com relay address, and Google Voice delivers it as an SMS
 * from (214) 702-8404.
 *
 * Setup (once, ~3 min):
 * 1. script.google.com (signed in as info@) → New project → name "PP GV Text Relay" → paste this file.
 * 2. Project Settings → Script properties → add RELAY_SECRET = <long random string Claude gives you>.
 * 3. Deploy → New deployment → Web app → Execute as: Me (info@) → Who has access: Anyone → Deploy → Authorize.
 * 4. Copy the Web app URL (ends in /exec) and paste it into the Lovable secret form (GV_RELAY_URL).
 * Rollback: Deploy → Manage deployments → Archive. Replies fall back to "reply in Google Voice".
 */

const RELAY_RE = /^\d{11}\.\d{11}\.[A-Za-z0-9_-]+@txt\.voice\.google\.com$/;
const MAX_LEN = 1000;

function doPost(e) {
  try {
    const b = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    const secret = PropertiesService.getScriptProperties().getProperty('RELAY_SECRET');
    if (!secret || b.secret !== secret) return out_({ ok: false, error: 'auth' });

    const to = String(b.to || '').trim().toLowerCase();
    if (!RELAY_RE.test(to) || !to.startsWith('12147028404.')) return out_({ ok: false, error: 'bad_to' });

    const text = String(b.text || '').replace(/\r/g, '').trim();
    if (!text) return out_({ ok: false, error: 'empty' });
    if (text.length > MAX_LEN) return out_({ ok: false, error: 'too_long', max: MAX_LEN });

    // Reply inside the existing Gmail thread when we have one (most reliable), else send fresh.
    const threads = GmailApp.search('from:' + to, 0, 1);
    let mode = 'fresh';
    if (threads.length) {
      const msgs = threads[0].getMessages().filter(m => m.getFrom().toLowerCase().indexOf(to) !== -1);
      if (msgs.length) {
        msgs[msgs.length - 1].reply(text);
        mode = 'thread_reply';
      }
    }
    if (mode === 'fresh') GmailApp.sendEmail(to, 'Re: text message', text);

    return out_({ ok: true, mode: mode, sent_at: new Date().toISOString() });
  } catch (err) {
    return out_({ ok: false, error: String(err) });
  }
}

function doGet() { return out_({ ok: true, service: 'pp-gv-relay' }); }

function out_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
