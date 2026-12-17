'use strict';

(() => {
  const endpoint = 'https://overpoint-feedback.calmhome16.chatgpt.site/api/feedback';
  const form = document.querySelector('#feedback');
  const fields = form.elements;
  const notice = form.querySelector('.support-notice');
  const received = document.querySelector('#received');
  const button = form.querySelector('button');
  const versions = form.querySelector('.support-versions');

  function updateKind() {
    const kind = fields.kind.value;
    versions.hidden = kind !== 'problem';
    fields.subject.placeholder = fields.subject.dataset[kind];
    fields.details.placeholder = fields.details.dataset[kind];
  }

  form.addEventListener('change', event => {
    if (event.target.name === 'kind') updateKind();
  });
  form.addEventListener('input', () => { notice.textContent = ''; });
  received.querySelector('button').addEventListener('click', () => {
    received.hidden = true;
    form.hidden = false;
    fields.subject.focus();
  });

  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (button.disabled) return;
    for (const input of [fields.subject, fields.details]) {
      if (!input.value.trim()) {
        input.focus();
        notice.textContent = notice.dataset.missing;
        return;
      }
    }
    const report = {
      locale: document.documentElement.lang,
      kind: fields.kind.value,
      subject: fields.subject.value.trim(),
      details: fields.details.value.trim(),
      version: versions.hidden ? '' : fields.version.value.trim(),
      system: versions.hidden ? '' : fields.system.value.trim(),
      consent: fields.consent.checked,
      website: fields.website.value,
    };
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 15000);
    for (const field of fields) field.disabled = true;
    notice.textContent = notice.dataset.progress;
    try {
      const response = await fetch(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(report),
        credentials: 'omit',
        referrerPolicy: 'no-referrer',
        redirect: 'error',
        signal: controller.signal,
      });
      if (response.status !== 202 || (await response.json()).accepted !== true) {
        const errors = { 400: 'invalid', 413: 'invalid', 422: 'sensitive', 429: 'busy' };
        notice.textContent = notice.dataset[errors[response.status] || 'retry'];
        return;
      }
      form.reset();
      updateKind();
      notice.textContent = '';
      form.hidden = true;
      received.hidden = false;
      received.querySelector('p').focus();
    } catch {
      notice.textContent = notice.dataset.retry;
    } finally {
      clearTimeout(timer);
      for (const field of fields) field.disabled = false;
    }
  });

  updateKind();
  document.querySelector('#form-fallback').hidden = true;
  form.hidden = false;
})();
