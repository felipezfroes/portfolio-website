/* Native controls remain usable without JavaScript. No automatic playback. */
(() => {
  'use strict';
  const videos = [...document.querySelectorAll('video[data-work]')];
  const en = document.documentElement.lang.startsWith('en');
  videos.forEach((video) => {
    video.addEventListener('play', () => {
      videos.forEach((other) => { if (other !== video) other.pause(); });
    });
    const showError = () => {
      const status = video.closest('figure').querySelector('[role="status"]');
      if (status) status.textContent = en
        ? 'The video could not load. Use the MP4 link below to open it directly.'
        : 'Não foi possível carregar o vídeo. Use o link MP4 abaixo para abri-lo diretamente.';
    };
    video.addEventListener('error', showError);
    video.querySelectorAll('source').forEach((source) => source.addEventListener('error', showError));
  });
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(({ target, isIntersecting }) => { if (!isIntersecting) target.pause(); });
    });
    videos.forEach((video) => observer.observe(video));
  }
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) videos.forEach((video) => video.pause());
  });
})();
