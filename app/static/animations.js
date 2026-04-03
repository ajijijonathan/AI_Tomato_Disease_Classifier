// Scroll-reveal and mouse-parallax animations
(function(){
  'use strict';

  // IntersectionObserver for reveal-on-scroll
  const revealObserver = new IntersectionObserver((entries)=>{
    entries.forEach(entry => {
      if(entry.isIntersecting){
        entry.target.classList.add('is-visible');
        // Optionally unobserve to avoid retriggering
        revealObserver.unobserve(entry.target);
      }
    });
  }, { root: null, rootMargin: '0px 0px -8% 0px', threshold: 0.08 });

  function observeReveals(){
    document.querySelectorAll('.reveal').forEach(el => revealObserver.observe(el));
  }

  // Mouse-based parallax for elements with data-parallax attribute
  function initParallax(){
    const parallaxEls = Array.from(document.querySelectorAll('[data-parallax]'));
    if(parallaxEls.length === 0) return;

    const container = document.body;
    container.addEventListener('mousemove', (ev)=>{
      const cx = window.innerWidth/2;
      const cy = window.innerHeight/2;
      const dx = (ev.clientX - cx) / cx; // -1..1
      const dy = (ev.clientY - cy) / cy;

      parallaxEls.forEach(el => {
        const depth = parseFloat(el.getAttribute('data-parallax')) || 0.06;
        const tx = dx * 12 * depth; // translate x
        const ty = dy * 10 * depth; // translate y
        const r = dx * 3 * depth; // slight rotation
        el.style.transform = `translate3d(${tx}px, ${ty}px, 0) rotate(${r}deg)`;
      });
    });

    // Reset transforms on mouseleave
    container.addEventListener('mouseleave', ()=>{
      parallaxEls.forEach(el => el.style.transform = '');
    });
  }

  // Initialize when DOM ready
  if(document.readyState === 'loading'){
    document.addEventListener('DOMContentLoaded', ()=>{ observeReveals(); initParallax(); });
  } else {
    observeReveals(); initParallax();
  }

})();
