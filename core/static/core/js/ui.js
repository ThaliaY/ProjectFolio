document.addEventListener('DOMContentLoaded', () => {
    const htmlEl = document.documentElement;
    const menuToggle = document.getElementById('menu-toggle');
    const menuDrawer = document.getElementById('menu-drawer');
    const themeToggle = document.getElementById('theme-toggle');
    const muteToggle = document.getElementById('mute-toggle');
    const volumeSlider = document.getElementById('sfx-volume');
    const clickSfx = document.getElementById('click-sfx');

    // Cookie Helpers
    function setCookie(name, value) {
        document.cookie = `${name}=${encodeURIComponent(value)}; path=/; max-age=31536000; SameSite=Lax`;
    }

    function getCookie(name) {
        const match = document.cookie.match(new RegExp('(^| )' + name + '=([^;]+)'));
        return match ? decodeURIComponent(match[2]) : null;
    }

    // 1. Restore Theme & Volume Cookies
    const savedTheme = getCookie('theme') || 'dark';
    htmlEl.setAttribute('data-theme', savedTheme);
    const savedVolume = getCookie('sfx_volume');
    let currentVolume = savedVolume !== null ? parseFloat(savedVolume) : 0.5;
    if (volumeSlider) volumeSlider.value = currentVolume;

    function playClickSound() {
        if (!clickSfx || currentVolume <= 0) return;
        clickSfx.volume = currentVolume;
        clickSfx.currentTime = 0;
        clickSfx.play().catch(() => {});
    }

    // 2. Hamburger Menu Toggle
    if (menuToggle && menuDrawer) {
        menuToggle.addEventListener('click', () => {
            playClickSound();
            menuDrawer.classList.toggle('hidden');
        });
    }
    
    // 3. Light/Dark Mode Toggle (Bottom Taskbar Moon Button)
    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            playClickSound();
            const nextTheme = htmlEl.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
            htmlEl.setAttribute('data-theme', nextTheme);
            setCookie('theme', nextTheme);
        });
    }

    // 4. Volume Slider & Taskbar Mute Toggle
    if (volumeSlider) {
        volumeSlider.addEventListener('input', (e) => {
            currentVolume = parseFloat(e.target.value);
            setCookie('sfx_volume', currentVolume);
        });
    }

    if (muteToggle) {
        muteToggle.addEventListener('click', () => {
            currentVolume = currentVolume > 0 ? 0 : 0.5;
            muteToggle.textContent = currentVolume > 0 ? '🔊' : '🔇';
            if (volumeSlider) volumeSlider.value = currentVolume;
            setCookie('sfx_volume', currentVolume);
            playClickSound();
        });
    }

    // 5. Universal Multi-Window Manager (Drag, Focus, Maximize, Minimize, Close)
    let highestZIndex = 50;
    function bringToFront(winEl) {
        highestZIndex += 1;
        winEl.style.zIndex = highestZIndex;
    }

    document.querySelectorAll('.os-window').forEach(winEl => {
        const idx = parseInt(winEl.dataset.index || '0', 10);
        if (idx > 0) {
            winEl.style.top = `calc(10% + ${idx * 25}px)`;
            winEl.style.left = `calc(32% + ${idx * 25}px)`;
        }

        const titlebar = winEl.querySelector('.window-titlebar');
        const closeBtn = winEl.querySelector('.win-close-btn');
        const minBtn = winEl.querySelector('.win-min-btn');
        const maxBtn = winEl.querySelector('.win-max-btn');

        function resetFolderIconIfClosed() {
            if (!winEl.classList.contains('hidden')) return;
            const folderBtn = document.querySelector(`.project-folder-btn[data-target="${winEl.id}"]`);
            if (folderBtn && folderBtn.dataset.closedIcon) {
                const img = folderBtn.querySelector('img');
                if (img) img.src = folderBtn.dataset.closedIcon;
            }
        }

        winEl.addEventListener('mousedown', () => bringToFront(winEl));
        if (minBtn) {
            minBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                playClickSound();
                if (winEl.classList.contains('maximized')) {
                    winEl.classList.remove('maximized');
                } else {
                    winEl.classList.add('hidden');
                    resetFolderIconIfClosed();
                }
                });
        }

        if (closeBtn) {
            closeBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                playClickSound();
                winEl.classList.add('hidden');
                winEl.classList.remove('maximized');
                resetFolderIconIfClosed();
                const iframe = winEl.querySelector('iframe');
                if (iframe) iframe.src = '';
            });
        }

        if (maxBtn) {
            maxBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                playClickSound();
                bringToFront(winEl);
                winEl.classList.toggle('maximized');
            });
        }

        if (titlebar) {
            let isDragging = false, offsetX = 0, offsetY = 0;
            titlebar.addEventListener('mousedown', (e) => {
                if (e.target.closest('button')) return;
                if (winEl.classList.contains('maximized')) return;
                isDragging = true;
                bringToFront(winEl);
                offsetX = e.clientX - winEl.offsetLeft;
                offsetY = e.clientY - winEl.offsetTop;
            });
            document.addEventListener('mousemove', (e) => {
                if (!isDragging) return;
                winEl.style.left = `${e.clientX - offsetX}px`;
                winEl.style.top = `${e.clientY - offsetY}px`;
            });
            document.addEventListener('mouseup', () => {
                isDragging = false;
            });
        }
    });

    // Position World Map Pins from data-x / data-y
    document.querySelectorAll('.map-pin').forEach(pin => {
        if (pin.dataset.x) pin.style.left = `${pin.dataset.x}%`;
        if (pin.dataset.y) pin.style.top = `${pin.dataset.y}%`;
    });

    // Open & Focus Windows from Desktop Icons (.window-trigger)
    document.querySelectorAll('.window-trigger').forEach(trigger => {
        trigger.addEventListener('click', () => {
            playClickSound();
            if (menuDrawer) menuDrawer.classList.add('hidden');
            const targetWin = document.getElementById(trigger.dataset.target);
            if (targetWin) {
                targetWin.classList.remove('hidden');
                bringToFront(targetWin);
                if (trigger.dataset.openIcon) {
                    const img = trigger.querySelector('img');
                    if (img) img.src = trigger.dataset.openIcon;
                }
            }
        });
    });

    // 6. Start Embedded Project inside Any Project Window
    document.querySelectorAll('.start-embed-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            playClickSound();
            const winBody = btn.closest('.window-body');
            const iframe = winBody ? winBody.querySelector('iframe') : null;
            if (iframe && iframe.dataset.src) {
              iframe.src = iframe.dataset.src;
            }
        });
    });

    // 7. Achievement Card Click Toggle (Cookie & Global % Persistence)
    document.querySelectorAll('.ach-card').forEach(card => {
        card.addEventListener('click', async () => {
            playClickSound();
            const csrftoken = getCookie('csrftoken') || '';
            const res = await fetch(card.dataset.url, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': csrftoken,
                    'Content-Type': 'application/json',
                },
            });
            if (!res.ok) return;
            const data = await res.json();
            card.classList.toggle('completed', data.completed);
            card.querySelector('.ach-icon-box').textContent = data.completed ? '🏆' : '🔒';
            card.querySelector('.pct-value').textContent = `${data.percentage}%`;
            const countEl = document.getElementById('user-ach-count');
            if (countEl) countEl.textContent = data.user_completed_count;
        });
    });

    // 8. Digital Camera Gallery (Left Camera LCD + Right Sheet < [1 of ...] > Controls)
    document.querySelectorAll('.scrapbook-spread').forEach(spread => {
        const slides = spread.querySelectorAll('.camera-slide');
        const counter = spread.querySelector('.cam-counter');
        let current = 0;

        function showSlide(idx) {
            if (!slides.length) return;
            current = (idx + slides.length) % slides.length;
            slides.forEach((s, i) => s.classList.toggle('hidden', i !== current));
            if (counter) counter.textContent = `[${current + 1} of ${slides.length}]`;
        }

        const prevBtn = spread.querySelector('.cam-prev');
        const nextBtn = spread.querySelector('.cam-next');
        if (prevBtn) prevBtn.addEventListener('click', () => { playClickSound(); showSlide(current - 1); });
        if (nextBtn) nextBtn.addEventListener('click', () => { playClickSound(); showSlide(current + 1); });
    });

    // 8b. Postcard "Draw a New Card" Deck Cycler
    document.querySelectorAll('.postcard-deck').forEach(deck => {
        const cards = deck.querySelectorAll('.airmail-postcard');
        const drawBtn = deck.querySelector('.draw-card-btn');
        let cardIdx = 0;

        if (drawBtn && cards.length > 1) {
            drawBtn.addEventListener('click', () => {
                playClickSound();
                cardIdx = (cardIdx + 1) % cards.length;
                cards.forEach((c, i) => c.classList.toggle('hidden', i !== cardIdx));
            });
        }
    });


    // 9. Postcard AJAX Form Submission
    document.querySelectorAll('.postcard-form').forEach(form => {
        form.addEventListener('submit', async (e) => {
            e.preventDefault();
            playClickSound();
            const statusEl = form.querySelector('.postcard-status');
            const formData = new FormData(form);
            const res = await fetch(form.dataset.url, {
                method: 'POST',
                headers: { 'X-CSRFToken': getCookie('csrftoken') || '' },
                body: formData,
            });
            const data = await res.json();
            statusEl.textContent = data.ok ? data.message : data.error;
            if (data.ok) form.reset();
        });
    });

    // 10. Letter Contact Form Submission
    const contactForm = document.getElementById('contact-form');
    if (contactForm) {
        contactForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            playClickSound();
            const statusEl = document.getElementById('contact-status');
            const formData = new FormData(contactForm);
            const res = await fetch(contactForm.dataset.url, {
                method: 'POST',
                headers: { 'X-CSRFToken': getCookie('csrftoken') || '' },
                body: formData,
            });
            const data = await res.json();
            statusEl.style.color = data.ok ? '#2a7b46' : '#d9385a';
            statusEl.textContent = data.ok ? data.message : data.error;
            if (data.ok) contactForm.reset();
        });
    }
});