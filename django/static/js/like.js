document.addEventListener('DOMContentLoaded', function () {
  const btn = document.getElementById('like-btn');
  if (!btn) return;

  btn.addEventListener('click', function () {
    document.getElementById('like-form').submit();
  });
});
