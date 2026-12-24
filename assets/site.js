// LockDirect: call back form, lead tracking, cookie choice.

(function () {
  var BUSINESS_PHONE = '07397 389234';
  var FORM_ENDPOINT = 'https://api.web3forms.com/submit';
  var FORM_KEY = '7d9679a5-b655-4352-9fda-f6de28f9546b';

  // ── Tracking ────────────────────────────────────────────────
  // Three events reach Google Analytics. Mark them as key events there,
  // then import them into Google Ads as conversions:
  //   call_click, whatsapp_click, generate_lead
  function track(name, params) {
    if (typeof window.gtag === 'function') {
      window.gtag('event', name, Object.assign({ page_path: location.pathname }, params));
    }
  }

  document.addEventListener('click', function (e) {
    var link = e.target.closest('a[href]');
    if (!link) return;
    var href = link.getAttribute('href');
    var where = link.dataset.where || 'page';
    if (href.indexOf('tel:') === 0) track('call_click', { placement: where });
    if (href.indexOf('https://wa.me/') === 0) track('whatsapp_click', { placement: where });
  });

  // ── Cookie choice ───────────────────────────────────────────
  // Analytics and ad cookies stay off until someone says yes (see the
  // consent defaults in the page head).
  var ask = document.getElementById('cookieAsk');
  var saved = null;
  try { saved = localStorage.getItem('ld-cookies'); } catch (_) {}
  if (ask) {
    if (!saved) ask.hidden = false;
    ask.addEventListener('click', function (e) {
      var choice = e.target.dataset && e.target.dataset.cookies;
      if (!choice) return;
      try { localStorage.setItem('ld-cookies', choice); } catch (_) {}
      var state = choice === 'yes' ? 'granted' : 'denied';
      if (typeof window.gtag === 'function') {
        window.gtag('consent', 'update', {
          analytics_storage: state, ad_storage: state, ad_user_data: state, ad_personalization: state
        });
      }
      ask.hidden = true;
    });
  }
  document.querySelectorAll('[data-cookie-settings]').forEach(function (b) {
    b.addEventListener('click', function () { if (ask) ask.hidden = false; });
  });

  // ── Call back form ──────────────────────────────────────────
  var form = document.getElementById('callback');
  if (!form) return;
  var msg = document.getElementById('callbackMsg');
  var button = form.querySelector('button[type=submit]');

  function say(text, ok) {
    msg.textContent = text;
    msg.classList.toggle('form__msg--ok', !!ok);
  }

  form.addEventListener('submit', async function (e) {
    e.preventDefault();
    say('');

    var postcode = form.postcode.value.trim().toUpperCase();
    var phone = form.phone.value.trim();
    if (!postcode) { say('Please add your postcode so we know where you are.'); form.postcode.focus(); return; }
    if (phone.replace(/\D/g, '').length < 10) { say('Please check your phone number. It looks too short.'); form.phone.focus(); return; }

    var captcha = form.querySelector('[name="h-captcha-response"]');
    if (!captcha || !captcha.value) {
      say('Please tick the "I am human" box. If you can\'t see it, ring us on ' + BUSINESS_PHONE + '.');
      return;
    }

    var problem = form.problem.value;
    var query = new URLSearchParams(location.search);
    var data = new FormData();
    data.append('access_key', FORM_KEY);
    data.append('subject', 'LockDirect call back: ' + problem + ', ' + postcode);
    data.append('from_name', 'LockDirect website');
    data.append('Problem', problem);
    data.append('Name', form.name.value.trim() || 'Not given');
    data.append('Postcode', postcode);
    data.append('Phone', phone);
    data.append('Time', new Date().toLocaleString('en-GB', { timeZone: 'Europe/London' }));
    data.append('Page', location.origin + location.pathname);
    // Shows which advert a lead came from, when it came from one.
    ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term'].forEach(function (k) {
      if (query.get(k)) data.append(k, query.get(k));
    });
    if (query.get('gclid')) data.append('Came from', 'Google Ads');
    data.append('botcheck', form.botcheck.checked ? '1' : '');
    data.append('h-captcha-response', captcha.value);

    button.disabled = true;
    button.textContent = 'Sending';
    try {
      var res = await fetch(FORM_ENDPOINT, { method: 'POST', body: data });
      var out = await res.json();
      if (!out.success) throw new Error(out.message || 'Form service refused the request');
      track('generate_lead', { problem: problem });
      form.reset();
      say('Got it. We\'ll ring ' + phone + ' as soon as we can. If it\'s urgent, ring us on ' + BUSINESS_PHONE + '.', true);
    } catch (err) {
      console.error('Call back form failed:', err);
      say('That didn\'t send. Please ring or WhatsApp us on ' + BUSINESS_PHONE + ' instead.');
    }
    if (window.hcaptcha) { try { window.hcaptcha.reset(); } catch (_) {} }
    button.disabled = false;
    button.textContent = 'Ask for a call back';
  });
})();
