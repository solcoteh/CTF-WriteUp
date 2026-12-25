const result = document.querySelector('#result');
const status = document.querySelector('#status');
const tokenKey = 'northstar_token';

async function loadHomepage() {
  const token = localStorage.getItem(tokenKey);
  if (!token) {
    window.location.href = '/login.html';
    return;
  }
  result.textContent = 'Loading your account…';
  status.textContent = '';
  try {
    const response = await fetch('/api/home', {
      headers: { Authorization: `Bearer ${token}` }
    });
    const data = await response.json();
    if (response.status === 401) {
      localStorage.removeItem(tokenKey);
      throw new Error(data.error || 'Please sign in again.');
    }
    if (!response.ok) throw new Error(data.error || 'Could not load homepage.');

    const message = document.createElement('p');
    message.textContent = data.message;
    const role = document.createElement('p');
    role.textContent = `Role: ${data.role}`;
    result.replaceChildren(message, role);

    if (data.flag) {
      const heading = document.createElement('p');
      heading.textContent = 'Congratulations! Here is your flag:';
      const flag = document.createElement('div');
      flag.className = 'flag';
      flag.textContent = data.flag;
      result.append(heading, flag);
    }
  } catch (error) {
    result.textContent = 'Unable to load your homepage.';
    status.textContent = error.message;
  }
}

document.querySelector('#refresh').addEventListener('click', loadHomepage);
document.querySelector('#logout').addEventListener('click', () => {
  localStorage.removeItem(tokenKey);
  window.location.href = '/login.html';
});

loadHomepage();
