/* Landing-page quotes only. Uses the existing Formspree endpoint, no local storage. */
(() => {
  'use strict';
  const form = document.getElementById('quote-form');
  if (!form) return;
  const en = document.documentElement.lang.toLowerCase().startsWith('en');
  const t = en ? {
    name: 'Enter your name or company name.', email: 'Enter a valid email address.',
    link: 'Enter a full http:// or https:// link, or leave this field blank.',
    length: 'This field exceeds the allowed length.', choice: 'Choose one of the available options.',
    review: 'Please review the highlighted fields.', sending: 'Sending…',
    success: 'Your quote request was received. I’ll review it and reply by email.',
    failure: 'The request was not accepted. Please try again or email ',
    network: 'I couldn’t confirm receipt of your request. Check your connection before retrying, or email ',
    limited: 'Too many requests or the form’s submission limit has been reached. Please wait before retrying, or email ',
    rejected: 'The service could not accept the form. Review your details or contact me by email: ',
    duplicate: 'This request has already been received. To add more details, email ',
  } : {
    name: 'Informe seu nome ou o nome da empresa.', email: 'Informe um e-mail válido.',
    link: 'Informe um link completo com http:// ou https://, ou deixe o campo vazio.',
    length: 'Este campo excede o tamanho permitido.', choice: 'Escolha uma das opções disponíveis.',
    review: 'Revise os campos destacados.', sending: 'Enviando…',
    success: 'Seu pedido de orçamento foi recebido. Vou avaliar e responder por e-mail.',
    failure: 'A solicitação não foi aceita. Tente novamente ou escreva para ',
    network: 'Não foi possível confirmar o recebimento. Confira sua conexão antes de tentar novamente ou escreva para ',
    limited: 'Muitas solicitações ou limite de envios do formulário atingido. Aguarde antes de tentar novamente ou escreva para ',
    rejected: 'O serviço não pôde aceitar o formulário. Revise seus dados ou entre em contato por e-mail: ',
    duplicate: 'Esta solicitação já foi recebida. Para acrescentar informações, escreva para ',
  };
  const fields = [...form.querySelectorAll('[data-quote-field]')];
  const button = form.querySelector('.form-submit');
  const label = button.querySelector('.form-submit-label');
  const icon = button.querySelector('i');
  const defaultLabel = label.textContent;
  const status = form.querySelector('.form-status');
  const email = form.dataset.fallbackEmail;
  let sending = false;
  let lastAccepted = '';

  function validate(field) {
    const value = field.value.trim();
    let error = '';
    if (field.name === 'name' && !value) error = t.name;
    if (field.name === 'email' && (!value || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(value) || field.validity.typeMismatch)) error = t.email;
    if (value && field.name === 'reference') {
      try {
        const url = new URL(value);
        if (!['https:', 'http:'].includes(url.protocol) || !url.hostname || url.username || url.password) error = t.link;
      } catch (_) { error = t.link; }
    }
    if (field.maxLength > 0 && field.value.length > field.maxLength) error = t.length;
    if (field.tagName === 'SELECT' && ![...field.options].some((option) => option.value === value)) error = t.choice;
    field.setAttribute('aria-invalid', String(Boolean(error)));
    document.getElementById(`${field.id}-error`).textContent = error;
    return !error;
  }

  function show(type, message, withEmail = false) {
    status.className = `form-status is-visible ${type}`;
    status.textContent = message;
    if (withEmail) {
      const link = document.createElement('a');
      link.href = `mailto:${email}`;
      link.textContent = email;
      status.append(link, '.');
    }
  }

  function loading(value) {
    sending = value;
    button.disabled = value;
    fields.forEach((field) => { field.disabled = value; });
    button.classList.toggle('is-loading', value);
    form.setAttribute('aria-busy', String(value));
    label.textContent = value ? t.sending : defaultLabel;
    icon.className = value ? 'bx bx-loader-alt' : 'bx bx-send';
  }

  fields.forEach((field) => {
    field.addEventListener('blur', () => { if (field.value || field.hasAttribute('aria-invalid')) validate(field); });
    field.addEventListener('input', () => {
      if (field.getAttribute('aria-invalid') === 'true') validate(field);
      if (!sending) { status.className = 'form-status'; status.textContent = ''; }
    });
    field.addEventListener('change', () => { if (field.tagName === 'SELECT') validate(field); });
  });

  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (sending || form.elements._gotcha.value) return;
    const invalid = fields.filter((field) => !validate(field));
    if (invalid.length) {
      show('error', t.review);
      invalid[0].focus();
      return;
    }
    const data = new FormData(form);
    fields.forEach((field) => data.set(field.name, field.value.trim()));
    const fingerprint = JSON.stringify(fields.map((field) => data.get(field.name)));
    // In-memory guard only; not persistent or server-side deduplication.
    if (fingerprint === lastAccepted) {
      show('info', t.duplicate, true);
      status.focus();
      return;
    }
    loading(true);
    status.className = 'form-status';
    status.textContent = '';
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 20000);
    let received = false;
    try {
      const response = await fetch(form.action, {
        method: 'POST', body: data, headers: { Accept: 'application/json' }, signal: controller.signal,
      });
      if (response.ok) {
        lastAccepted = fingerprint;
        form.reset();
        fields.forEach((field) => {
          field.removeAttribute('aria-invalid');
          document.getElementById(`${field.id}-error`).textContent = '';
        });
        show('success', t.success);
        received = true;
      } else {
        show('error', response.status === 429 ? t.limited : [400, 403, 422].includes(response.status) ? t.rejected : t.failure, true);
      }
    } catch (_) {
      // A timeout may follow server acceptance. Never silently retry an uncertain POST.
      show('error', t.network, true);
    } finally {
      clearTimeout(timeout);
      loading(false);
      status.focus();
    }
    if (received) form.dispatchEvent(new CustomEvent('quote:accepted'));
  });
  // Keep native validation when JS is absent or fails before this setup completes.
  form.noValidate = true;
})();
