const form = document.querySelector('#login-form');
const status = document.querySelector('#status');

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  status.className = 'status';
  status.textContent = 'Signing in…';
  const body = {
    username: form.username.value.trim(),
    password: form.password.value
  };
  try {
    const response = await fetch('/api/login', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || 'Sign in failed.');
    localStorage.setItem('northstar_token', data.token);
    window.location.href = '/home.html';
  } catch (error) {
    status.textContent = error.message;
  }
});
