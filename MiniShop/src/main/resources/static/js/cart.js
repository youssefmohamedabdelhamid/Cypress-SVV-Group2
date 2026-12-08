/* Cart page: renders the cart returned by GET /api/cart and sends updates to the API. */
(function () {
    'use strict';
    const { api, money, setCartCount } = window.MiniShop;

    const $ = function (cy) { return document.querySelector('[data-cy="' + cy + '"]'); };
    const rows = $('cart-rows');
    const messageBox = $('cart-message');

    function showMessage(text, type) {
        if (!text) { messageBox.hidden = true; return; }
        messageBox.textContent = text;
        messageBox.className = 'alert ' + (type === 'error' ? 'alert-error' : 'alert-success');
        messageBox.dataset.type = type;
        messageBox.hidden = false;
    }

    function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    function render(cart) {
        $('cart-loading').hidden = true;
        setCartCount(cart.itemCount);
        const empty = cart.items.length === 0;
        $('empty-cart').hidden = !empty;
        $('empty-checkout-hint').hidden = !empty;
        $('cart-content').hidden = empty;

        rows.innerHTML = cart.items.map(function (item) {
            return '<tr data-cy="cart-row" data-product-id="' + item.productId + '">' +
                '<td class="product-cell"><img src="' + item.imageUrl + '" alt="">' +
                '<span data-cy="cart-item-name">' + escapeHtml(item.name) + '</span></td>' +
                '<td data-cy="cart-item-price">' + money(item.unitPrice) + '</td>' +
                // DEF-003 fix: novalidate - the Java backend (QuantityPolicy) decides, and its message is shown.
                '<td><form class="qty-form" novalidate data-product-id="' + item.productId + '">' +
                '<input type="number" min="1" max="10" step="1" value="' + item.quantity + '" ' +
                'aria-label="Quantity of ' + escapeHtml(item.name) + '" data-cy="cart-qty">' +
                '<button type="submit" class="btn btn-small btn-ghost" data-cy="update-qty">Update</button>' +
                '</form></td>' +
                '<td data-cy="cart-line-total">' + money(item.lineTotal) + '</td>' +
                '<td><button type="button" class="link-button danger" data-cy="remove-item" ' +
                'data-product-id="' + item.productId + '">Remove</button></td>' +
                '</tr>';
        }).join('');

        $('cart-subtotal').textContent = money(cart.subtotal);
        $('cart-total').textContent = money(cart.total);
        const hasDiscount = !!cart.discountCode;
        document.querySelectorAll('.discount-row').forEach(function (el) { el.hidden = !hasDiscount; });
        $('applied-code').textContent = cart.discountCode || '';
        $('cart-discount').textContent = '-' + money(cart.discount);
    }

    async function run(action) {
        try {
            const cart = await action();
            render(cart);
            showMessage(cart.message, 'success');
        } catch (e) {
            showMessage(e.message, 'error');
            render(await api('GET', '/api/cart'));   // show the unchanged server state
        }
    }

    rows.addEventListener('submit', function (event) {
        event.preventDefault();
        const form = event.target;
        const qty = form.querySelector('input').value;
        run(function () { return api('PUT', '/api/cart/items/' + form.dataset.productId, { quantity: qty }); });
    });

    rows.addEventListener('click', function (event) {
        const button = event.target.closest('[data-cy="remove-item"]');
        if (button) {
            run(function () { return api('DELETE', '/api/cart/items/' + button.dataset.productId); });
        }
    });

    $('discount-form').addEventListener('submit', function (event) {
        event.preventDefault();
        const code = $('discount-input').value;
        run(function () { return api('POST', '/api/cart/discount', { code: code }); });
    });

    $('remove-discount').addEventListener('click', function () {
        run(function () { return api('DELETE', '/api/cart/discount'); });
    });

    api('GET', '/api/cart').then(render).catch(function (e) { showMessage(e.message, 'error'); });
})();
