/**
 * Anchor waitlist → Google Sheet
 *
 * Paste this whole file into Extensions → Apps Script of your waitlist Google Sheet,
 * then Deploy → New deployment → Web app (Execute as: Me, Who has access: Anyone).
 * Full steps are in SETUP.md, step 2.
 */

// Optional: put your email between the quotes to get an email for every new sign-up.
const NOTIFY_EMAIL = '';

const SHEET_NAME = 'Waitlist';
const HEADERS = ['Signed up', 'Email', 'Occupation', 'Phone', 'Careers picked in demo', 'Site', 'Comments, questions, concerns'];

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const d = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    if (d.website) return json({ ok: true }); // hidden spam-trap field was filled: a bot

    const email = String(d.email || '').trim().toLowerCase();
    const occupation = String(d.occupation || '').trim().slice(0, 80);
    const phone = String(d.phone || '').trim().slice(0, 40);
    if (!/^\S+@\S+\.\S+$/.test(email)) return json({ ok: false, error: 'email' });
    if (!occupation) return json({ ok: false, error: 'occupation' });
    if (phone.replace(/\D/g, '').length < 7) return json({ ok: false, error: 'phone' });

    const sheet = getSheet();
    const last = sheet.getLastRow();
    if (last > 1) {
      const emails = sheet.getRange(2, 2, last - 1, 1).getValues().flat().map(String);
      if (emails.indexOf(email) !== -1) return json({ ok: true, duplicate: true });
    }

    sheet.appendRow([new Date(), safe(email), safe(occupation), safe(phone), safe(String(d.careers || '').slice(0, 300)), safe(String(d.page || '').slice(0, 100)), safe(String(d.comments || '').slice(0, 1500))]);

    if (NOTIFY_EMAIL) {
      MailApp.sendEmail(NOTIFY_EMAIL, 'New Anchor waitlist sign-up', `${email}\n${occupation}\n${phone}\n${String(d.comments || '').slice(0, 1500)}\n\nTotal sign-ups: ${sheet.getLastRow() - 1}`);
    }
    return json({ ok: true });
  } catch (err) {
    return json({ ok: false, error: 'server' });
  } finally {
    lock.releaseLock();
  }
}

// Opening the web app URL in a browser shows this, so you can check the deployment works.
function doGet() {
  return json({ ok: true, message: 'Anchor waitlist is connected.' });
}

function getSheet() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sheet = ss.getSheetByName(SHEET_NAME);
  if (!sheet) sheet = ss.insertSheet(SHEET_NAME);
  if (sheet.getLastRow() === 0) {
    sheet.appendRow(HEADERS);
    sheet.setFrozenRows(1);
    sheet.getRange(1, 1, 1, HEADERS.length).setFontWeight('bold');
  }
  return sheet;
}

// Stops values like "=SUM(...)" or "+1 416..." being treated as spreadsheet formulas.
function safe(v) {
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}

function json(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
