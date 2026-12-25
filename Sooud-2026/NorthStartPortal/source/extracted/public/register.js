const form = document.querySelector('#register-form');
const status = document.querySelector('#status');

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  status.className = 'status';
  status.textContent = 'Creating account…';
  const body = {
    username: form.username.value.trim(),
    password: form.password.value
  };
  try {
    const response = await fetch('/api/register', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || 'Registration failed.');
    status.className = 'status ok';
    status.textContent = `${data.message} Redirecting to sign in…`;
    setTimeout(() => { window.location.href = '/login.html'; }, 900);
  } catch (error) {
    status.textContent = error.message;
  }
});
