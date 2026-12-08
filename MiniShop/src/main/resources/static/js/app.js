/* MiniShop shared front-end helpers. All business rules are enforced by the Java backend;
   this script only sends requests to the JSON API and displays the results. */
(function () {
    'use strict';

    function money(value) {
        return '$' + Number(value).toFixed(2);
    }

    async function api(method, url, body) {
        const response = await fetch(url, {
            method: method,
            headers: body ? { 'Content-Type': 'application/json' } : {},
            body: body ? JSON.stringify(body) : undefined,
            credentials: 'same-origin'
        });
        let data = {};
        try { data = await response.json(); } catch (e) { /* empty body */ }
        if (!response.ok) {
            throw new Error(data.error || 'Something went wrong. Please try again.');
        }
        return data;
    }

    function setCartCount(count) {
        const badge = document.querySelector('[data-cy="cart-count"]');
        if (badge) { badge.textContent = count; }
    }

    let toastTimer;
    function toast(message, type) {
        const el = document.getElementById('toast');
        if (!el) { return; }
        el.textContent = message;
        el.className = 'toast ' + (type === 'error' ? 'toast-error' : 'toast-success');
        el.dataset.type = type || 'success';
        el.hidden = false;
        clearTimeout(toastTimer);
        toastTimer = setTimeout(function () { el.hidden = true; }, 4000);
    }

    async function addToCart(productId, quantity) {
        const cart = await api('POST', '/api/cart/items', { productId: productId, quantity: String(quantity) });
        setCartCount(cart.itemCount);
        return cart;
    }

    // Catalog page: "Add to cart" buttons add one unit.
    document.querySelectorAll('.js-add').forEach(function (button) {
        button.addEventListener('click', async function () {
            button.disabled = true;
            try {
                const cart = await addToCart(button.dataset.productId, 1);
                toast(cart.message, 'success');
            } catch (e) {
                toast(e.message, 'error');
            } finally {
                button.disabled = false;
            }
        });
    });

    // Product page: "Add to cart" with a chosen quantity.
    document.querySelectorAll('.js-add-detail').forEach(function (button) {
        button.addEventListener('click', async function () {
            const qty = document.querySelector('[data-cy="product-qty"]').value;
            const errorBox = document.querySelector('[data-cy="cart-error"]');
            errorBox.hidden = true;
            button.disabled = true;
            try {
                const cart = await addToCart(button.dataset.productId, qty);
                toast(cart.message, 'success');
            } catch (e) {
                errorBox.textContent = e.message;
                errorBox.hidden = false;
            } finally {
                button.disabled = false;
            }
        });
    });

    window.MiniShop = { api: api, money: money, setCartCount: setCartCount, toast: toast };
})();
