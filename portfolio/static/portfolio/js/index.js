document.querySelector('[data-js-form="vacancy"]')?.addEventListener('submit', async function(e) {
    e.preventDefault();
    const btn = this.querySelector('button');
    
    try {
        const res = await fetch('', {
            method: 'POST',
            body: new FormData(this),
            headers: {'X-Requested-With': 'XMLHttpRequest', 'X-CSRFToken': this.querySelector('[name=csrfmiddlewaretoken]').value}
        });
        const data = await res.json();
        
        if (data.status === 'ok') {
            btn.insertAdjacentHTML('beforebegin', `<div id="msg" style="color:#149ddd; margin-bottom:10px;">${data.msg}</div>`);
            this.reset();
            setTimeout(() => document.getElementById('msg')?.remove(), 3000);
        }
    } catch (e) { console.error('Error:', e); }
});
