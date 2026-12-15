(() => {
  const header = document.querySelector('.top');
  const menu = document.querySelector('#menu-toggle');
  const nav = document.querySelector('#portfolio-nav');
  if (header && menu && nav) {
    header.classList.add('nav-enhanced');
    menu.hidden = false;
    const closeMenu = (restore = false) => {
      nav.classList.remove('is-open');
      menu.setAttribute('aria-expanded', 'false');
      menu.firstChild.textContent = 'Menu ';
      // Hidden mobile links must not remain in the keyboard tab order.
      nav.inert = window.innerWidth <= 900;
      if (restore) menu.focus();
    };
    const updateLayout = () => {
      closeMenu();
      menu.hidden = window.innerWidth > 900;
      nav.inert = false;
      if (window.innerWidth <= 900) nav.inert = true;
    };
    menu.addEventListener('click', () => {
      const open = menu.getAttribute('aria-expanded') !== 'true';
      nav.classList.toggle('is-open', open);
      nav.inert = !open;
      menu.setAttribute('aria-expanded', String(open));
      menu.firstChild.textContent = open ? 'Close ' : 'Menu ';
    });
    nav.addEventListener('click', event => { if (event.target.closest('a')) closeMenu(); });
    document.addEventListener('keydown', event => { if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') closeMenu(true); });
    document.addEventListener('click', event => { if (!header.contains(event.target)) closeMenu(); });
    matchMedia('(max-width:900px)').addEventListener('change', updateLayout);
    updateLayout();
  }

  document.querySelectorAll('[data-project-open]').forEach(button => {
    const dialog = document.getElementById('project-' + button.dataset.projectOpen);
    if (!dialog || typeof dialog.showModal !== 'function') return;
    button.hidden = false;
    button.closest('.project-actions').querySelector('.case-fallback').hidden = true;
    button.addEventListener('click', () => {
      const cursor = document.querySelector('.cursor');
      if (cursor) { cursor.style.display = 'none'; dialog.append(cursor); }
      delete document.documentElement.dataset.customCursor;
      dialog.showModal();
      dialog.scrollTop = 0;
      // Native modal dialog traps focus, handles Escape, and restores its trigger.
      dialog.querySelector('.close-dialog').focus();
      document.dispatchEvent(new Event('portfolio-dialog-open'));
    });
    dialog.querySelector('.close-dialog').addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', event => {
      const rect = dialog.getBoundingClientRect();
      if (event.target === dialog && (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom)) dialog.close();
    });
    dialog.addEventListener('close', () => {
      const cursor = dialog.querySelector('.cursor');
      if (cursor) { cursor.style.display = 'none'; document.body.append(cursor); }
      delete document.documentElement.dataset.customCursor;
      button.focus({preventScroll:true});
    });
  });

  const reduced = matchMedia('(prefers-reduced-motion:reduce)');
  const motion = document.querySelector('#motion-toggle');
  const role = document.querySelector('#animated-role');
  const roles = ['Software Developer','Backend Developer','Full-Stack Developer','Cloud & Platform Enthusiast','AI/ML Explorer'];
  let timer, index = 0, paused = false;
  const canMove = () => !reduced.matches && !paused && !document.hidden;
  const scheduleRole = () => {
    clearTimeout(timer);
    if (!role || !canMove()) { if (role) role.classList.remove('changing'); return; }
    timer = setTimeout(() => {
      role.classList.add('changing');
      timer = setTimeout(() => {
        if (canMove()) { index = (index + 1) % roles.length; role.textContent = roles[index]; }
        role.classList.remove('changing');
        scheduleRole();
      }, 200);
    }, 3200);
  };
  const applyMotion = () => {
    document.documentElement.dataset.motion = reduced.matches || paused ? 'paused' : 'active';
    if (motion) {
      motion.hidden = reduced.matches;
      motion.textContent = paused ? 'Resume motion' : 'Pause motion';
      motion.setAttribute('aria-pressed',String(paused));
    }
    scheduleRole();
  };
  if (motion) motion.addEventListener('click', () => { paused = !paused; applyMotion(); });
  reduced.addEventListener('change', applyMotion);
  document.addEventListener('visibilitychange', () => {
    document.documentElement.dataset.visibility = document.hidden ? 'hidden' : 'visible';
    scheduleRole();
  });
  applyMotion();

  if ('IntersectionObserver' in window) {
    const reveal = new IntersectionObserver(entries => {
      for (const entry of entries) if (entry.isIntersecting) {
        if (canMove()) entry.target.classList.add('reveal-enter');
        reveal.unobserve(entry.target);
      }
    }, {threshold:.08});
    document.querySelectorAll('[data-reveal]').forEach(item => reveal.observe(item));
  }
  const hero = document.querySelector('.hero');
  if (hero && matchMedia('(hover:hover) and (pointer:fine)').matches) {
    let pointerQueued = false, pointerX = 0, pointerY = 0;
    hero.addEventListener('pointermove', event => {
      if (!canMove()) return;
      pointerX = event.clientX; pointerY = event.clientY;
      if (pointerQueued) return;
      pointerQueued = true;
      requestAnimationFrame(() => {
        pointerQueued = false;
        if (!canMove()) return;
        const box = hero.getBoundingClientRect();
        hero.style.setProperty('--pointer-x',(pointerX-box.left)+'px');
        hero.style.setProperty('--pointer-y',(pointerY-box.top)+'px');
      });
    }, {passive:true});
  }
  const top = document.querySelector('#back-top');
  if (top) {
    const sync = () => top.classList.toggle('is-visible', scrollY > 550);
    addEventListener('scroll',sync,{passive:true});sync();
  }
})();
