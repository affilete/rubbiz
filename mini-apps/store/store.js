(function() {
  'use strict';

  if (window.Telegram && window.Telegram.WebApp) {
    Telegram.WebApp.ready();
    Telegram.WebApp.expand();
  }

  const CATEGORIES = [
    { id: 'all', name: 'Всё' },
    { id: 'clothing', name: 'Одежда' },
    { id: 'shoes', name: 'Обувь' },
    { id: 'accessories', name: 'Аксессуары' }
  ];

  const PRODUCTS = [
    { id: 1, name: 'Футболка Oversize', price: 2490, category: 'clothing', new: true, img: 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400&h=400&fit=crop', desc: 'Мягкий хлопок, oversize крой. Универсальный размер. Состав: 100% хлопок.' },
    { id: 2, name: 'Худи с капюшоном', price: 3990, category: 'clothing', new: true, img: 'https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=400&h=400&fit=crop', desc: 'Тёплое худи из футера. Карман кенгуру. Удобно для повседневной носки.' },
    { id: 3, name: 'Джинсы Slim', price: 3490, category: 'clothing', new: true, img: 'https://images.unsplash.com/photo-1541099649105-f69ad21f3246?w=400&h=400&fit=crop', desc: 'Классический slim fit. Эластичный деним. Размеры: 28-36.' },
    { id: 4, name: 'Кроссовки Urban', price: 5990, category: 'shoes', new: true, img: 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400&h=400&fit=crop', desc: 'Лёгкие повседневные кроссовки. Размеры: 38-44.' },
    { id: 5, name: 'Кожаная куртка', price: 12990, category: 'clothing', new: false, img: 'https://images.unsplash.com/photo-1551028719-00167b16eac5?w=400&h=400&fit=crop', desc: 'Классическая кожаная куртка. Натуральная кожа. Размеры: S–XL.' },
    { id: 6, name: 'Сумка кросс-боди', price: 4590, category: 'accessories', new: false, img: 'https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=400&h=400&fit=crop', desc: 'Минималистичная сумка через плечо. Натуральная кожа.' },
    { id: 7, name: 'Сникеры Low', price: 4490, category: 'shoes', new: false, img: 'https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=400&h=400&fit=crop', desc: 'Низкие сникеры. Унисекс. Размеры: 36-44.' },
    { id: 8, name: 'Часы Minimal', price: 7990, category: 'accessories', new: false, img: 'https://images.unsplash.com/photo-1524592094714-0f0654e20314?w=400&h=400&fit=crop', desc: 'Минималистичные часы. Металлический корпус, кожаный ремешок.' }
  ];

  const HERO_SLIDES = [
    { img: 'https://images.unsplash.com/photo-1441984904996-e0b6ba687e04?w=800&h=500&fit=crop', title: 'Новая коллекция SS26', sub: 'Бестселлеры сезона' },
    { img: 'https://images.unsplash.com/photo-1558769132-cb1aea8c96c3?w=800&h=500&fit=crop', title: 'Скидки до −30%', sub: 'На избранные товары' },
    { img: 'https://images.unsplash.com/photo-1441986300917-64674bd600d8?w=800&h=500&fit=crop', title: 'Бесплатная доставка', sub: 'При заказе от 5000 ₽' }
  ];

  const SIZES = {
    clothing: ['S', 'M', 'L', 'XL'],
    shoes: ['38', '39', '40', '41', '42', '43', '44'],
    accessories: ['One size']
  };

  let cart = [];
  let currentProduct = null;
  let currentSize = null;
  let activeCategory = 'all';
  let heroSwiper, newProductsSwiper;

  const $ = id => document.getElementById(id);
  const $$ = sel => document.querySelectorAll(sel);

  function show(screenId) {
    $$('.screen').forEach(s => s.classList.remove('active'));
    const el = $(`screen${screenId.charAt(0).toUpperCase() + screenId.slice(1)}`);
    if (el) el.classList.add('active');
  }

  function getProducts(cat) {
    if (cat === 'all') return PRODUCTS;
    return PRODUCTS.filter(p => p.category === cat);
  }

  function getNewProducts() {
    return PRODUCTS.filter(p => p.new);
  }

  function initHeroSlider() {
    const slidesHtml = HERO_SLIDES.map(s =>
      `<div class="swiper-slide"><div class="hero-slide">
        <img src="${s.img}" alt="">
        <div class="hero-slide-overlay">
          <h3>${s.title}</h3>
          <p>${s.sub}</p>
        </div>
      </div></div>`
    ).join('');
    $('heroSlides').innerHTML = slidesHtml;

    heroSwiper = new Swiper('#heroSwiper', {
      loop: true,
      autoplay: { delay: 4000, disableOnInteraction: false },
      pagination: { el: '.hero-pagination', clickable: true }
    });
  }

  function initNewProductsSlider() {
    const newProducts = getNewProducts();
    const slidesHtml = newProducts.map(p =>
      `<div class="swiper-slide"><div class="product-card-slide" data-id="${p.id}">
        ${p.new ? '<span class="badge">NEW</span>' : ''}
        <img src="${p.img}" alt="">
        <div class="info">
          <div class="name">${p.name}</div>
          <div class="price">${p.price.toLocaleString()} ₽</div>
        </div>
      </div></div>`
    ).join('');
    $('newProductsSlides').innerHTML = slidesHtml;

    newProductsSwiper = new Swiper('#newProductsSwiper', {
      slidesPerView: 'auto',
      spaceBetween: 14,
      freeMode: true,
      grabCursor: true
    });

    $$('.product-card-slide').forEach(card => {
      card.addEventListener('click', () => {
        const p = PRODUCTS.find(x => x.id === parseInt(card.dataset.id, 10));
        if (p) openProduct(p);
      });
    });
  }

  function renderCategories() {
    const html = CATEGORIES.map(c =>
      `<button class="cat-pill ${c.id === activeCategory ? 'active' : ''}" data-cat="${c.id}">${c.name}</button>`
    ).join('');
    $('categoriesList').innerHTML = html;
    $$('.cat-pill').forEach(btn => {
      btn.addEventListener('click', () => {
        activeCategory = btn.dataset.cat;
        $$('.cat-pill').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        renderCatalog();
      });
    });
  }

  function renderCatalog() {
    const products = getProducts(activeCategory);
    const html = products.map(p =>
      `<div class="product-card" data-id="${p.id}">
        <img src="${p.img}" alt="">
        <div class="info">
          <div class="name">${p.name}</div>
          <div class="price">${p.price.toLocaleString()} ₽</div>
        </div>
      </div>`
    ).join('');
    $('catalogGrid').innerHTML = html;
    $$('.product-card').forEach(card => {
      card.addEventListener('click', () => {
        const p = PRODUCTS.find(x => x.id === parseInt(card.dataset.id, 10));
        if (p) openProduct(p);
      });
    });
  }

  function getSizes(product) {
    if (product.category === 'clothing') return SIZES.clothing;
    if (product.category === 'shoes') return SIZES.shoes;
    return SIZES.accessories;
  }

  function openProduct(p) {
    currentProduct = p;
    currentSize = getSizes(p).length === 1 ? getSizes(p)[0] : null;
    const sizes = getSizes(p);
    const sizeHtml = sizes.map(s =>
      `<button type="button" class="size-btn ${s === currentSize ? 'selected' : ''}" data-size="${s}">${s}</button>`
    ).join('');
    $('productDetail').innerHTML = `
      <img class="product-detail-img" src="${p.img}" alt="">
      <div class="name">${p.name}</div>
      <div class="price">${p.price.toLocaleString()} ₽</div>
      <div class="desc">${p.desc}</div>
      <div class="size-label">Размер</div>
      <div class="sizes">${sizeHtml}</div>
    `;
    $('btnAddCart').disabled = !currentSize;
    $$('.size-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        $$('.size-btn').forEach(b => b.classList.remove('selected'));
        btn.classList.add('selected');
        currentSize = btn.dataset.size;
        $('btnAddCart').disabled = false;
      });
    });
    show('product');
  }

  function addToCart() {
    if (!currentProduct) return;
    const size = currentSize || '—';
    const existing = cart.find(x => x.id === currentProduct.id && x.size === size);
    if (existing) existing.qty++;
    else cart.push({
      id: currentProduct.id,
      name: currentProduct.name,
      price: currentProduct.price,
      img: currentProduct.img,
      size,
      qty: 1
    });
    updateCartBadge();
    show('catalog');
  }

  function updateCartBadge() {
    const total = cart.reduce((s, i) => s + i.qty, 0);
    const badge = $('cartBadge');
    badge.textContent = total;
    badge.classList.toggle('hidden', total === 0);
  }

  function renderCart() {
    const list = $('cartList');
    const totalBar = $('cartTotalBar');
    if (!cart.length) {
      list.innerHTML = `
        <div class="cart-empty">
          <div class="cart-empty-icon">🛒</div>
          <p>Корзина пуста</p>
          <p style="font-size:0.9rem;margin-top:8px">Добавьте товары из каталога</p>
        </div>`;
      totalBar.style.display = 'none';
      return;
    }
    totalBar.style.display = 'block';
    let totalSum = 0;
    list.innerHTML = cart.map((item, idx) => {
      totalSum += item.price * item.qty;
      return `<div class="cart-item" data-idx="${idx}">
        <img src="${item.img}" alt="">
        <div class="info">
          <div class="name">${item.name}</div>
          <div class="meta">Размер: ${item.size}</div>
          <div class="row">
            <div class="qty">
              <button type="button" class="qty-btn qty-minus">−</button>
              <span>${item.qty}</span>
              <button type="button" class="qty-btn qty-plus">+</button>
            </div>
            <span class="price">${(item.price * item.qty).toLocaleString()} ₽</span>
          </div>
        </div>
      </div>`;
    }).join('');
    $('cartSum').textContent = totalSum.toLocaleString() + ' ₽';
    list.querySelectorAll('.qty-minus').forEach(btn => {
      btn.addEventListener('click', () => {
        const idx = parseInt(btn.closest('.cart-item').dataset.idx, 10);
        cart[idx].qty--;
        if (cart[idx].qty <= 0) cart.splice(idx, 1);
        renderCart();
        updateCartBadge();
      });
    });
    list.querySelectorAll('.qty-plus').forEach(btn => {
      btn.addEventListener('click', () => {
        const idx = parseInt(btn.closest('.cart-item').dataset.idx, 10);
        cart[idx].qty++;
        renderCart();
        updateCartBadge();
      });
    });
  }

  function openCart() {
    renderCart();
    show('cart');
  }

  // Events
  $$('[data-back]').forEach(link => {
    link.addEventListener('click', () => show(link.dataset.back));
  });
  $('btnAddCart').addEventListener('click', addToCart);
  $('cartBtn').addEventListener('click', openCart);
  $('btnCheckout').addEventListener('click', () => {
    if (!cart.length) return;
    show('checkout');
  });
  $('checkoutForm').addEventListener('submit', e => {
    e.preventDefault();
    const fd = new FormData(e.target);
    const order = {
      city: fd.get('city'),
      address: fd.get('address'),
      phone: fd.get('phone'),
      comment: fd.get('comment'),
      cart,
      total: cart.reduce((s, i) => s + i.price * i.qty, 0)
    };
    if (window.Telegram && window.Telegram.WebApp) {
      Telegram.WebApp.sendData(JSON.stringify(order));
      Telegram.WebApp.close();
    } else {
      alert('Заказ оформлен! Сумма: ' + order.total.toLocaleString() + ' ₽');
    }
  });

  // Init
  initHeroSlider();
  initNewProductsSlider();
  renderCategories();
  renderCatalog();
  updateCartBadge();
})();
