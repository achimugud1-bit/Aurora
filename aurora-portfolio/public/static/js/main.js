'use strict';

const menu = document.getElementById('burger');
const links = document.getElementById('navLinks');
document.documentElement.classList.add('js');

function setMenu(open) {
  links.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
}

menu.addEventListener('click', () => setMenu(!links.classList.contains('open')));
links.addEventListener('click', event => {
  if (event.target.closest('a')) setMenu(false);
});

async function post(path, data) {
  const response = await fetch(path, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  return response.json();
}

const contact = document.getElementById('contactForm');
const contactStatus = document.getElementById('formNote');
const contactButton = document.getElementById('cBtn');
contact.addEventListener('submit', async event => {
  event.preventDefault();
  const name = document.getElementById('cName').value;
  const email = document.getElementById('cEmail').value;
  const message = document.getElementById('cMsg').value;
  if (contact.dataset.emailMode === 'true') {
    const subject = encodeURIComponent('Portfolio enquiry from ' + name);
    const body = encodeURIComponent('From: ' + email + '\n\n' + message);
    contactStatus.textContent = 'Send the draft from your email app to complete your message.';
    window.location.href = 'mailto:achimugud1@gmail.com?subject=' + subject + '&body=' + body;
    return;
  }
  contactButton.disabled = true;
  contactStatus.textContent = 'Sending message…';
  try {
    const result = await post('/api/contact', { name, email, message });
    contactStatus.textContent = result.message || result.error || 'The message could not be sent.';
    if (result.ok) contact.reset();
  } catch {
    contactStatus.textContent = 'The server did not respond. You can send an email instead.';
  } finally {
    contactButton.disabled = false;
  }
});

const guideButton = document.getElementById('chatFab');
const guide = document.getElementById('chatBox');
const question = document.getElementById('chatInput');
const replies = document.getElementById('chatMsgs');

function setGuide(open) {
  guide.hidden = !open;
  guideButton.setAttribute('aria-expanded', String(open));
  (open ? question : guideButton).focus();
}

function appendReply(text) {
  const line = document.createElement('p');
  line.textContent = text;
  replies.append(line);
  replies.scrollTop = replies.scrollHeight;
  return line;
}

async function ask(text) {
  if (!text.trim()) return;
  appendReply('You: ' + text);
  const reply = appendReply('Looking up an answer…');
  try {
    const result = await post('/api/chat', { text });
    reply.textContent = result.reply || result.error || 'No answer is available.';
  } catch {
    reply.textContent = 'The guide is unavailable. The case studies are listed under Selected work.';
  }
  replies.scrollTop = replies.scrollHeight;
}

guideButton.addEventListener('click', () => setGuide(guide.hidden));
document.getElementById('chatClose').addEventListener('click', () => setGuide(false));
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;
  if (!guide.hidden && guide.contains(document.activeElement)) setGuide(false);
  if (links.classList.contains('open')) {
    setMenu(false);
    menu.focus();
  }
});
document.getElementById('chatForm').addEventListener('submit', event => {
  event.preventDefault();
  ask(question.value);
  question.value = '';
});
guide.querySelectorAll('[data-q]').forEach(button => button.addEventListener('click', () => ask(button.dataset.q)));
