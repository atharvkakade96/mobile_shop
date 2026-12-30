<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>NexPhone | Premium Mobile Store</title>
  <meta name="description" content="Shop the latest smartphones, accessories, and deals at NexPhone. Free shipping, easy returns, and expert support.">

  <!-- Bootstrap 5 -->
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
  <!-- Bootstrap Icons -->
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
  <!-- Google Fonts -->
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">

  <style>
    :root {
      --primary: #2563eb;
      --primary-dark: #1d4ed8;
      --primary-light: #3b82f6;
      --accent: #06b6d4;
      --dark: #0f172a;
      --gray-900: #1e293b;
      --gray-700: #334155;
      --gray-500: #64748b;
      --gray-300: #cbd5e1;
      --gray-100: #f1f5f9;
      --white: #ffffff;
      --success: #10b981;
      --danger: #ef4444;
      --warning: #f59e0b;
    }

    * { margin: 0; padding: 0; box-sizing: border-box; }

    body {
      font-family: 'Inter', sans-serif;
      color: var(--dark);
      background: var(--white);
      overflow-x: hidden;
    }

    h1, h2, h3, h4, h5, h6 {
      font-family: 'Space Grotesk', sans-serif;
      font-weight: 600;
    }

    /* ========== NAVBAR ========== */
    .navbar {
      background: rgba(255,255,255,0.95);
      backdrop-filter: blur(12px);
      padding: 0.85rem 0;
      transition: all 0.3s ease;
      border-bottom: 1px solid transparent;
    }
    .navbar.scrolled {
      box-shadow: 0 4px 20px rgba(0,0,0,0.06);
      border-bottom-color: var(--gray-100);
    }
    .navbar-brand {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 1.5rem;
      font-weight: 700;
      color: var(--dark) !important;
      letter-spacing: -0.02em;
    }
    .navbar-brand span { color: var(--primary); }
    .nav-link {
      font-size: 0.9rem;
      font-weight: 500;
      color: var(--gray-700) !important;
      padding: 0.5rem 0.9rem !important;
      transition: color 0.2s;
    }
    .nav-link:hover, .nav-link.active { color: var(--primary) !important; }

    .btn-primary-custom {
      background: var(--primary);
      color: #fff;
      border: none;
      padding: 0.65rem 1.5rem;
      font-size: 0.875rem;
      font-weight: 600;
      border-radius: 8px;
      transition: all 0.25s ease;
    }
    .btn-primary-custom:hover {
      background: var(--primary-dark);
      color: #fff;
      transform: translateY(-1px);
      box-shadow: 0 4px 12px rgba(37,99,235,0.35);
    }
    .btn-outline-custom {
      background: transparent;
      color: var(--dark);
      border: 1.5px solid var(--gray-300);
      padding: 0.65rem 1.5rem;
      font-size: 0.875rem;
      font-weight: 600;
      border-radius: 8px;
      transition: all 0.25s ease;
    }
    .btn-outline-custom:hover {
      border-color: var(--primary);
      color: var(--primary);
      background: rgba(37,99,235,0.05);
    }

    /* ========== HERO ========== */
    .hero {
      min-height: 100vh;
      display: flex;
      align-items: center;
      background: linear-gradient(135deg, #f0f7ff 0%, #e8f4fd 40%, #f8fafc 100%);
      position: relative;
      overflow: hidden;
      padding-top: 80px;
    }
    .hero::before {
      content: '';
      position: absolute;
      top: -30%;
      right: -15%;
      width: 55%;
      height: 130%;
      background: radial-gradient(ellipse, rgba(37,99,235,0.1) 0%, transparent 65%);
      pointer-events: none;
    }
    .hero-badge {
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      background: rgba(37,99,235,0.1);
      color: var(--primary);
      font-size: 0.8rem;
      font-weight: 600;
      padding: 0.35rem 0.9rem;
      border-radius: 50px;
      margin-bottom: 1.25rem;
    }
    .hero h1 {
      font-size: clamp(2.4rem, 5vw, 3.6rem);
      line-height: 1.15;
      margin-bottom: 1.25rem;
      letter-spacing: -0.03em;
    }
    .hero h1 span { color: var(--primary); }
    .hero-text {
      font-size: 1.1rem;
      color: var(--gray-500);
      max-width: 480px;
      line-height: 1.7;
      margin-bottom: 2rem;
      font-weight: 400;
    }
    .hero-stats {
      display: flex;
      gap: 2.5rem;
      margin-top: 2.5rem;
      flex-wrap: wrap;
    }
    .hero-stat h4 {
      font-size: 1.5rem;
      color: var(--dark);
      margin-bottom: 0.15rem;
    }
    .hero-stat p {
      font-size: 0.8rem;
      color: var(--gray-500);
      margin: 0;
    }
    .hero-img-wrap {
      position: relative;
      text-align: center;
    }
    .hero-img {
      max-width: 100%;
      max-height: 520px;
      object-fit: contain;
      filter: drop-shadow(0 25px 50px rgba(0,0,0,0.15));
      animation: float 4s ease-in-out infinite;
    }
    @keyframes float {
      0%, 100% { transform: translateY(0); }
      50% { transform: translateY(-12px); }
    }
    .hero-float-card {
      position: absolute;
      background: #fff;
      border-radius: 12px;
      padding: 0.85rem 1.1rem;
      box-shadow: 0 10px 30px rgba(0,0,0,0.1);
      display: flex;
      align-items: center;
      gap: 0.7rem;
      font-size: 0.85rem;
    }
    .hero-float-card.top { top: 12%; left: 0; }
    .hero-float-card.bottom { bottom: 15%; right: 5%; }
    .hero-float-card i {
      width: 36px;
      height: 36px;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1rem;
    }
    .hero-float-card .icon-blue { background: rgba(37,99,235,0.12); color: var(--primary); }
    .hero-float-card .icon-green { background: rgba(16,185,129,0.12); color: var(--success); }

    /* ========== BRANDS ========== */
    .brands {
      padding: 2.5rem 0;
      background: var(--white);
      border-bottom: 1px solid var(--gray-100);
    }
    .brand-logo {
      font-size: 1.1rem;
      font-weight: 600;
      color: var(--gray-500);
      opacity: 0.7;
      transition: opacity 0.2s;
      text-align: center;
    }
    .brand-logo:hover { opacity: 1; color: var(--dark); }

    /* ========== SECTIONS ========== */
    section { padding: 5rem 0; }
    .section-label {
      font-size: 0.8rem;
      font-weight: 600;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--primary);
      margin-bottom: 0.6rem;
    }
    .section-title {
      font-size: clamp(1.75rem, 3.5vw, 2.4rem);
      margin-bottom: 0.75rem;
      letter-spacing: -0.02em;
    }
    .section-sub {
      font-size: 1.05rem;
      color: var(--gray-500);
      max-width: 540px;
      margin: 0 auto 2.5rem;
      line-height: 1.65;
    }

    /* ========== CATEGORIES ========== */
    .category-card {
      background: var(--gray-100);
      border-radius: 16px;
      padding: 1.75rem 1.25rem;
      text-align: center;
      transition: all 0.3s ease;
      cursor: pointer;
      height: 100%;
      border: 1.5px solid transparent;
    }
    .category-card:hover {
      background: #fff;
      border-color: var(--primary);
      box-shadow: 0 12px 30px rgba(37,99,235,0.12);
      transform: translateY(-4px);
    }
    .category-icon {
      width: 60px;
      height: 60px;
      background: #fff;
      border-radius: 14px;
      display: flex;
      align-items: center;
      justify-content: center;
      margin: 0 auto 1rem;
      font-size: 1.5rem;
      color: var(--primary);
      box-shadow: 0 4px 12px rgba(0,0,0,0.06);
    }
    .category-card h5 {
      font-size: 1rem;
      margin-bottom: 0.25rem;
    }
    .category-card p {
      font-size: 0.8rem;
      color: var(--gray-500);
      margin: 0;
    }

    /* ========== PRODUCTS ========== */
    .filter-bar {
      display: flex;
      flex-wrap: wrap;
      gap: 0.5rem;
      justify-content: center;
      margin-bottom: 2.5rem;
    }
    .filter-btn {
      background: transparent;
      border: 1.5px solid var(--gray-300);
      padding: 0.45rem 1.2rem;
      font-size: 0.85rem;
      font-weight: 500;
      border-radius: 50px;
      color: var(--gray-700);
      cursor: pointer;
      transition: all 0.2s;
    }
    .filter-btn:hover, .filter-btn.active {
      background: var(--primary);
      border-color: var(--primary);
      color: #fff;
    }

    .product-card {
      background: #fff;
      border: 1.5px solid var(--gray-100);
      border-radius: 16px;
      overflow: hidden;
      transition: all 0.3s ease;
      height: 100%;
      display: flex;
      flex-direction: column;
    }
    .product-card:hover {
      box-shadow: 0 16px 40px rgba(0,0,0,0.08);
      transform: translateY(-6px);
      border-color: transparent;
    }
    .product-img-wrap {
      position: relative;
      background: var(--gray-100);
      aspect-ratio: 1;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 1.5rem;
      overflow: hidden;
    }
    .product-img-wrap img {
      max-width: 85%;
      max-height: 85%;
      object-fit: contain;
      transition: transform 0.4s ease;
    }
    .product-card:hover .product-img-wrap img {
      transform: scale(1.08);
    }
    .product-badge {
      position: absolute;
      top: 12px;
      left: 12px;
      font-size: 0.7rem;
      font-weight: 700;
      padding: 0.3rem 0.7rem;
      border-radius: 6px;
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }
    .badge-sale { background: var(--danger); color: #fff; }
    .badge-new { background: var(--success); color: #fff; }
    .badge-hot { background: var(--warning); color: #fff; }

    .product-actions {
      position: absolute;
      top: 12px;
      right: 12px;
      display: flex;
      flex-direction: column;
      gap: 0.4rem;
      opacity: 0;
      transform: translateX(8px);
      transition: all 0.3s ease;
    }
    .product-card:hover .product-actions {
      opacity: 1;
      transform: translateX(0);
    }
    .action-btn {
      width: 36px;
      height: 36px;
      background: #fff;
      border: none;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      box-shadow: 0 2px 8px rgba(0,0,0,0.1);
      transition: all 0.2s;
      color: var(--gray-700);
    }
    .action-btn:hover {
      background: var(--primary);
      color: #fff;
    }

    .product-body {
      padding: 1.15rem 1.25rem 1.35rem;
      flex: 1;
      display: flex;
      flex-direction: column;
    }
    .product-brand {
      font-size: 0.75rem;
      font-weight: 600;
      color: var(--primary);
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 0.3rem;
    }
    .product-name {
      font-size: 1rem;
      font-weight: 600;
      margin-bottom: 0.4rem;
      color: var(--dark);
      line-height: 1.3;
    }
    .product-specs {
      font-size: 0.8rem;
      color: var(--gray-500);
      margin-bottom: 0.75rem;
    }
    .product-rating {
      display: flex;
      align-items: center;
      gap: 0.35rem;
      margin-bottom: 0.75rem;
      font-size: 0.8rem;
    }
    .product-rating .stars { color: var(--warning); }
    .product-rating .count { color: var(--gray-500); }
    .product-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-top: auto;
    }
    .product-price {
      font-size: 1.15rem;
      font-weight: 700;
      color: var(--dark);
    }
    .product-price .old {
      font-size: 0.85rem;
      font-weight: 400;
      color: var(--gray-500);
      text-decoration: line-through;
      margin-left: 0.4rem;
    }
    .add-cart-btn {
      width: 40px;
      height: 40px;
      background: var(--primary);
      color: #fff;
      border: none;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.2s;
      font-size: 1.1rem;
    }
    .add-cart-btn:hover {
      background: var(--primary-dark);
      transform: scale(1.08);
    }

    /* ========== DEALS ========== */
    .deals {
      background: var(--dark);
      color: #fff;
    }
    .deal-card {
      background: var(--gray-900);
      border-radius: 16px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      height: 100%;
      border: 1px solid rgba(255,255,255,0.06);
      transition: all 0.3s;
    }
    .deal-card:hover {
      border-color: rgba(37,99,235,0.4);
      transform: translateY(-4px);
    }
    .deal-img {
      background: #1a2332;
      padding: 1.5rem;
      text-align: center;
      height: 200px;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    .deal-img img {
      max-height: 160px;
      object-fit: contain;
    }
    .deal-body { padding: 1.25rem; flex: 1; display: flex; flex-direction: column; }
    .deal-tag {
      display: inline-block;
      background: var(--danger);
      color: #fff;
      font-size: 0.7rem;
      font-weight: 700;
      padding: 0.25rem 0.6rem;
      border-radius: 4px;
      margin-bottom: 0.6rem;
    }
    .deal-body h5 { font-size: 1.05rem; margin-bottom: 0.4rem; color: #fff; }
    .deal-body p { font-size: 0.85rem; color: var(--gray-500); margin-bottom: 1rem; }
    .deal-price {
      font-size: 1.3rem;
      font-weight: 700;
      color: #fff;
      margin-bottom: 1rem;
    }
    .deal-price .old {
      font-size: 0.9rem;
      font-weight: 400;
      color: var(--gray-500);
      text-decoration: line-through;
      margin-left: 0.5rem;
    }
    .progress { height: 6px; background: rgba(255,255,255,0.1); border-radius: 3px; margin-bottom: 0.5rem; }
    .progress-bar { background: var(--primary); border-radius: 3px; }
    .deal-stock { font-size: 0.75rem; color: var(--gray-500); margin-bottom: 1rem; }

    /* ========== FEATURES ========== */
    .feature-box {
      text-align: center;
      padding: 1.5rem 1rem;
    }
    .feature-icon {
      width: 56px;
      height: 56px;
      background: rgba(37,99,235,0.1);
      color: var(--primary);
      border-radius: 14px;
      display: flex;
      align-items: center;
      justify-content: center;
      margin: 0 auto 1rem;
      font-size: 1.4rem;
    }
    .feature-box h5 { font-size: 1rem; margin-bottom: 0.4rem; }
    .feature-box p { font-size: 0.85rem; color: var(--gray-500); margin: 0; line-height: 1.5; }

    /* ========== ABOUT / WHY ========== */
    .why-img {
      border-radius: 16px;
      width: 100%;
      height: 420px;
      object-fit: cover;
    }
    .why-list { list-style: none; padding: 0; margin-top: 1.5rem; }
    .why-list li {
      display: flex;
      gap: 0.85rem;
      margin-bottom: 1.15rem;
      align-items: flex-start;
    }
    .why-list li i {
      width: 28px;
      height: 28px;
      background: rgba(37,99,235,0.1);
      color: var(--primary);
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 0.8rem;
      flex-shrink: 0;
      margin-top: 2px;
    }
    .why-list li strong { display: block; font-size: 0.95rem; margin-bottom: 0.15rem; }
    .why-list li span { font-size: 0.85rem; color: var(--gray-500); }

    /* ========== TESTIMONIALS ========== */
    .testimonials { background: var(--gray-100); }
    .testimonial-card {
      background: #fff;
      border-radius: 16px;
      padding: 1.75rem;
      height: 100%;
      border: 1px solid transparent;
      transition: all 0.3s;
    }
    .testimonial-card:hover {
      box-shadow: 0 10px 30px rgba(0,0,0,0.06);
    }
    .testimonial-stars { color: var(--warning); margin-bottom: 0.85rem; font-size: 0.9rem; }
    .testimonial-text {
      font-size: 0.95rem;
      line-height: 1.65;
      color: var(--gray-700);
      margin-bottom: 1.25rem;
    }
    .testimonial-author {
      display: flex;
      align-items: center;
      gap: 0.85rem;
    }
    .testimonial-author img {
      width: 44px;
      height: 44px;
      border-radius: 50%;
      object-fit: cover;
    }
    .testimonial-author h6 { font-size: 0.9rem; margin-bottom: 0.1rem; font-family: 'Inter', sans-serif; font-weight: 600; }
    .testimonial-author span { font-size: 0.8rem; color: var(--gray-500); }

    /* ========== NEWSLETTER ========== */
    .newsletter {
      background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
      color: #fff;
      border-radius: 20px;
      padding: 3rem 2rem;
      text-align: center;
    }
    .newsletter h2 { color: #fff; margin-bottom: 0.6rem; }
    .newsletter p { opacity: 0.85; margin-bottom: 1.5rem; max-width: 420px; margin-left: auto; margin-right: auto; }
    .newsletter-form {
      display: flex;
      gap: 0.5rem;
      max-width: 460px;
      margin: 0 auto;
      flex-wrap: wrap;
      justify-content: center;
    }
    .newsletter-form input {
      flex: 1;
      min-width: 200px;
      padding: 0.75rem 1.15rem;
      border: none;
      border-radius: 10px;
      font-size: 0.95rem;
      outline: none;
    }
    .newsletter-form button {
      background: var(--dark);
      color: #fff;
      border: none;
      padding: 0.75rem 1.5rem;
      border-radius: 10px;
      font-weight: 600;
      cursor: pointer;
      transition: background 0.2s;
    }
    .newsletter-form button:hover { background: #000; }

    /* ========== CONTACT ========== */
    .contact-info-item {
      display: flex;
      gap: 1rem;
      margin-bottom: 1.4rem;
    }
    .contact-info-item .icon {
      width: 44px;
      height: 44px;
      background: rgba(37,99,235,0.1);
      color: var(--primary);
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.1rem;
      flex-shrink: 0;
    }
    .contact-info-item h6 { font-size: 0.9rem; margin-bottom: 0.15rem; font-family: 'Inter', sans-serif; font-weight: 600; }
    .contact-info-item p { font-size: 0.9rem; color: var(--gray-500); margin: 0; }

    .contact-form .form-control {
      border: 1.5px solid var(--gray-300);
      border-radius: 10px;
      padding: 0.75rem 1rem;
      font-size: 0.9rem;
      transition: border-color 0.2s;
    }
    .contact-form .form-control:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(37,99,235,0.12);
    }

    /* ========== FOOTER ========== */
    footer {
      background: var(--dark);
      color: rgba(255,255,255,0.65);
      padding: 4rem 0 1.5rem;
    }
    footer h6 {
      color: #fff;
      font-size: 0.9rem;
      letter-spacing: 0.04em;
      text-transform: uppercase;
      margin-bottom: 1.15rem;
      font-family: 'Inter', sans-serif;
      font-weight: 600;
    }
    footer a {
      color: rgba(255,255,255,0.55);
      text-decoration: none;
      font-size: 0.9rem;
      transition: color 0.2s;
    }
    footer a:hover { color: var(--primary-light); }
    footer ul { list-style: none; padding: 0; }
    footer ul li { margin-bottom: 0.55rem; }
    .footer-brand {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 1.4rem;
      font-weight: 700;
      color: #fff;
      margin-bottom: 0.85rem;
    }
    .footer-brand span { color: var(--primary-light); }
    .social-links a {
      display: inline-flex;
      width: 36px;
      height: 36px;
      border: 1px solid rgba(255,255,255,0.15);
      border-radius: 8px;
      align-items: center;
      justify-content: center;
      margin-right: 0.4rem;
      transition: all 0.2s;
    }
    .social-links a:hover {
      background: var(--primary);
      border-color: var(--primary);
      color: #fff;
    }
    .footer-bottom {
      border-top: 1px solid rgba(255,255,255,0.08);
      margin-top: 2.5rem;
      padding-top: 1.25rem;
      font-size: 0.85rem;
    }

    /* ========== CART ========== */
    .cart-item {
      display: flex;
      gap: 0.9rem;
      padding: 1rem 0;
      border-bottom: 1px solid var(--gray-100);
    }
    .cart-item img {
      width: 64px;
      height: 64px;
      object-fit: contain;
      background: var(--gray-100);
      border-radius: 8px;
      padding: 0.3rem;
    }
    .cart-item-info h6 {
      font-size: 0.9rem;
      font-weight: 600;
      margin-bottom: 0.15rem;
      font-family: 'Inter', sans-serif;
    }
    .cart-qty {
      display: flex;
      align-items: center;
      gap: 0.4rem;
      margin-top: 0.35rem;
    }
    .cart-qty button {
      width: 26px;
      height: 26px;
      border: 1px solid var(--gray-300);
      background: #fff;
      border-radius: 6px;
      font-size: 0.85rem;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    .cart-qty button:hover { background: var(--gray-100); }

    /* ========== TOAST ========== */
    .toast-container {
      position: fixed;
      bottom: 24px;
      right: 24px;
      z-index: 1100;
    }

    /* ========== BACK TO TOP ========== */
    .back-to-top {
      position: fixed;
      bottom: 28px;
      right: 28px;
      width: 44px;
      height: 44px;
      background: var(--primary);
      color: #fff;
      border: none;
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      opacity: 0;
      visibility: hidden;
      transition: all 0.3s;
      z-index: 1000;
      box-shadow: 0 4px 15px rgba(37,99,235,0.4);
    }
    .back-to-top.visible { opacity: 1; visibility: visible; }
    .back-to-top:hover { background: var(--primary-dark); }

    /* ========== RESPONSIVE ========== */
    @media (max-width: 991.98px) {
      .hero { min-height: auto; padding: 7rem 0 3.5rem; }
      .hero-float-card { display: none !important; }
      section { padding: 3.5rem 0; }
      .why-img { height: 300px; margin-bottom: 2rem; }
    }
    @media (max-width: 575.98px) {
      .hero h1 { font-size: 2.1rem; }
      .newsletter { padding: 2rem 1.25rem; }
    }

    html { scroll-behavior: smooth; }

    .product-col {
      transition: opacity 0.3s ease, transform 0.3s ease;
    }
    .product-col.hidden {
      opacity: 0;
      transform: scale(0.95);
      pointer-events: none;
      position: absolute;
      visibility: hidden;
    }
  </style>
</head>
<body>

  <!-- ========== NAVBAR ========== -->
  <nav class="navbar navbar-expand-lg fixed-top" id="mainNav">
    <div class="container">
      <a class="navbar-brand" href="#home">Nex<span>Phone</span></a>
      <button class="navbar-toggler border-0" type="button" data-bs-toggle="collapse" data-bs-target="#navMenu">
        <span class="navbar-toggler-icon"></span>
      </button>
      <div class="collapse navbar-collapse" id="navMenu">
        <ul class="navbar-nav mx-auto">
          <li class="nav-item"><a class="nav-link active" href="#home">Home</a></li>
          <li class="nav-item"><a class="nav-link" href="#categories">Categories</a></li>
          <li class="nav-item"><a class="nav-link" href="#products">Shop</a></li>
          <li class="nav-item"><a class="nav-link" href="#deals">Deals</a></li>
          <li class="nav-item"><a class="nav-link" href="#about">About</a></li>
          <li class="nav-item"><a class="nav-link" href="#contact">Contact</a></li>
        </ul>
        <div class="d-flex align-items-center gap-3">
          <button class="btn p-0 border-0 bg-transparent position-relative" data-bs-toggle="offcanvas" data-bs-target="#cartOffcanvas" aria-label="Cart">
            <i class="bi bi-bag" style="font-size: 1.25rem;"></i>
            <span class="position-absolute top-0 start-100 translate-middle badge rounded-pill bg-primary" id="cartCount" style="font-size: 0.65rem;">0</span>
          </button>
        </div>
      </div>
    </div>
  </nav>

  <!-- ========== HERO ========== -->
  <section class="hero" id="home">
    <div class="container">
      <div class="row align-items-center g-4">
        <div class="col-lg-6">
          <div class="hero-badge"><i class="bi bi-lightning-charge-fill"></i> New Arrivals 2026</div>
          <h1>The future of <span>smartphones</span> starts here</h1>
          <p class="hero-text">Discover the latest flagship phones, exclusive deals, and premium accessories. Free shipping on every order over $50.</p>
          <div class="d-flex flex-wrap gap-3">
            <a href="#products" class="btn btn-primary-custom">Shop Now</a>
            <a href="#deals" class="btn btn-outline-custom">View Deals</a>
          </div>
          <div class="hero-stats">
            <div class="hero-stat">
              <h4>50k+</h4>
              <p>Happy customers</p>
            </div>
            <div class="hero-stat">
              <h4>200+</h4>
              <p>Phone models</p>
            </div>
            <div class="hero-stat">
              <h4>4.9★</h4>
              <p>Average rating</p>
            </div>
          </div>
        </div>
        <div class="col-lg-6">
          <div class="hero-img-wrap">
            <img src="https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=700&q=80" alt="Latest smartphone" class="hero-img">
            <div class="hero-float-card top d-none d-lg-flex">
              <i class="bi bi-truck icon-blue"></i>
              <div>
                <strong style="display:block;font-size:0.85rem;">Free Delivery</strong>
                <span style="font-size:0.75rem;color:var(--gray-500);">On orders $50+</span>
              </div>
            </div>
            <div class="hero-float-card bottom d-none d-lg-flex">
              <i class="bi bi-shield-check icon-green"></i>
              <div>
                <strong style="display:block;font-size:0.85rem;">2-Year Warranty</strong>
                <span style="font-size:0.75rem;color:var(--gray-500);">On all devices</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ========== BRANDS ========== -->
  <div class="brands">
    <div class="container">
      <div class="row align-items-center justify-content-center g-3">
        <div class="col-4 col-md-2"><div class="brand-logo">Apple</div></div>
        <div class="col-4 col-md-2"><div class="brand-logo">Samsung</div></div>
        <div class="col-4 col-md-2"><div class="brand-logo">Google</div></div>
        <div class="col-4 col-md-2"><div class="brand-logo">Xiaomi</div></div>
        <div class="col-4 col-md-2"><div class="brand-logo">OnePlus</div></div>
        <div class="col-4 col-md-2"><div class="brand-logo">Nothing</div></div>
      </div>
    </div>
  </div>

  <!-- ========== CATEGORIES ========== -->
  <section id="categories">
    <div class="container">
      <div class="text-center mb-4">
        <p class="section-label">Browse by</p>
        <h2 class="section-title">Shop Categories</h2>
      </div>
      <div class="row g-3">
        <div class="col-6 col-md-4 col-lg-2">
          <div class="category-card" onclick="filterProducts('flagship')">
            <div class="category-icon"><i class="bi bi-phone"></i></div>
            <h5>Flagship</h5>
            <p>Premium phones</p>
          </div>
        </div>
        <div class="col-6 col-md-4 col-lg-2">
          <div class="category-card" onclick="filterProducts('budget')">
            <div class="category-icon"><i class="bi bi-cash-stack"></i></div>
            <h5>Budget</h5>
            <p>Best value</p>
          </div>
        </div>
        <div class="col-6 col-md-4 col-lg-2">
          <div class="category-card" onclick="filterProducts('foldable')">
            <div class="category-icon"><i class="bi bi-phone-flip"></i></div>
            <h5>Foldable</h5>
            <p>Next-gen design</p>
          </div>
        </div>
        <div class="col-6 col-md-4 col-lg-2">
          <div class="category-card" onclick="filterProducts('accessories')">
            <div class="category-icon"><i class="bi bi-headphones"></i></div>
            <h5>Accessories</h5>
            <p>Cases & more</p>
          </div>
        </div>
        <div class="col-6 col-md-4 col-lg-2">
          <div class="category-card" onclick="filterProducts('audio')">
            <div class="category-icon"><i class="bi bi-earbuds"></i></div>
            <h5>Audio</h5>
            <p>Earbuds & speakers</p>
          </div>
        </div>
        <div class="col-6 col-md-4 col-lg-2">
          <div class="category-card" onclick="filterProducts('all')">
            <div class="category-icon"><i class="bi bi-grid"></i></div>
            <h5>All</h5>
            <p>View everything</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ========== PRODUCTS ========== -->
  <section id="products" style="background: var(--gray-100);">
    <div class="container">
      <div class="text-center">
        <p class="section-label">Our Collection</p>
        <h2 class="section-title">Featured Products</h2>
        <p class="section-sub">Handpicked smartphones and accessories loved by thousands of customers.</p>
      </div>

      <div class="filter-bar">
        <button class="filter-btn active" data-filter="all" onclick="filterProducts('all')">All</button>
        <button class="filter-btn" data-filter="flagship" onclick="filterProducts('flagship')">Flagship</button>
        <button class="filter-btn" data-filter="budget" onclick="filterProducts('budget')">Budget</button>
        <button class="filter-btn" data-filter="foldable" onclick="filterProducts('foldable')">Foldable</button>
        <button class="filter-btn" data-filter="accessories" onclick="filterProducts('accessories')">Accessories</button>
        <button class="filter-btn" data-filter="audio" onclick="filterProducts('audio')">Audio</button>
      </div>

      <div class="row g-4" id="productGrid">
        <!-- Product 1 -->
        <div class="col-6 col-md-4 col-lg-3 product-col" data-category="flagship">
          <div class="product-card">
            <div class="product-img-wrap">
              <span class="product-badge badge-hot">Hot</span>
              <img src="https://images.unsplash.com/photo-1695048133142-1a20484d2569?w=400&q=80" alt="iPhone 16 Pro">
              <div class="product-actions">
                <button class="action-btn" title="Wishlist"><i class="bi bi-heart"></i></button>
                <button class="action-btn" title="Quick view"><i class="bi bi-eye"></i></button>
              </div>
            </div>
            <div class="product-body">
              <p class="product-brand">Apple</p>
              <h3 class="product-name">iPhone 16 Pro</h3>
              <p class="product-specs">256GB · Titanium · A18 Pro</p>
              <div class="product-rating">
                <span class="stars"><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-half"></i></span>
                <span class="count">(2.1k)</span>
              </div>
              <div class="product-footer">
                <div class="product-price">$999</div>
                <button class="add-cart-btn" onclick="addToCart('iPhone 16 Pro', 999, 'https://images.unsplash.com/photo-1695048133142-1a20484d2569?w=100&q=80')"><i class="bi bi-bag-plus"></i></button>
              </div>
            </div>
          </div>
        </div>

        <!-- Product 2 -->
        <div class="col-6 col-md-4 col-lg-3 product-col" data-category="flagship">
          <div class="product-card">
            <div class="product-img-wrap">
              <span class="product-badge badge-new">New</span>
              <img src="https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=400&q=80" alt="Samsung Galaxy S25">
              <div class="product-actions">
                <button class="action-btn" title="Wishlist"><i class="bi bi-heart"></i></button>
                <button class="action-btn" title="Quick view"><i class="bi bi-eye"></i></button>
              </div>
            </div>
            <div class="product-body">
              <p class="product-brand">Samsung</p>
              <h3 class="product-name">Galaxy S25 Ultra</h3>
              <p class="product-specs">512GB · Titanium · Snapdragon 8</p>
              <div class="product-rating">
                <span class="stars"><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i></span>
                <span class="count">(1.8k)</span>
              </div>
              <div class="product-footer">
                <div class="product-price">$1,199</div>
                <button class="add-cart-btn" onclick="addToCart('Galaxy S25 Ultra', 1199, 'https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=100&q=80')"><i class="bi bi-bag-plus"></i></button>
              </div>
            </div>
          </div>
        </div>

        <!-- Product 3 -->
        <div class="col-6 col-md-4 col-lg-3 product-col" data-category="flagship">
          <div class="product-card">
            <div class="product-img-wrap">
              <img src="https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=400&q=80" alt="Google Pixel 9">
              <div class="product-actions">
                <button class="action-btn" title="Wishlist"><i class="bi bi-heart"></i></button>
                <button class="action-btn" title="Quick view"><i class="bi bi-eye"></i></button>
              </div>
            </div>
            <div class="product-body">
              <p class="product-brand">Google</p>
              <h3 class="product-name">Pixel 9 Pro</h3>
              <p class="product-specs">256GB · Obsidian · Tensor G4</p>
              <div class="product-rating">
                <span class="stars"><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-half"></i></span>
                <span class="count">(960)</span>
              </div>
              <div class="product-footer">
                <div class="product-price">$899</div>
                <button class="add-cart-btn" onclick="addToCart('Pixel 9 Pro', 899, 'https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=100&q=80')"><i class="bi bi-bag-plus"></i></button>
              </div>
            </div>
          </div>
        </div>

        <!-- Product 4 -->
        <div class="col-6 col-md-4 col-lg-3 product-col" data-category="budget">
          <div class="product-card">
            <div class="product-img-wrap">
              <span class="product-badge badge-sale">-20%</span>
              <img src="https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?w=400&q=80" alt="Redmi Note 14">
              <div class="product-actions">
                <button class="action-btn" title="Wishlist"><i class="bi bi-heart"></i></button>
                <button class="action-btn" title="Quick view"><i class="bi bi-eye"></i></button>
              </div>
            </div>
            <div class="product-body">
              <p class="product-brand">Xiaomi</p>
              <h3 class="product-name">Redmi Note 14 Pro</h3>
              <p class="product-specs">128GB · 108MP · 5000mAh</p>
              <div class="product-rating">
                <span class="stars"><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star"></i></span>
                <span class="count">(3.4k)</span>
              </div>
              <div class="product-footer">
                <div class="product-price">$279 <span class="old">$349</span></div>
                <button class="add-cart-btn" onclick="addToCart('Redmi Note 14 Pro', 279, 'https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?w=100&q=80')"><i class="bi bi-bag-plus"></i></button>
              </div>
            </div>
          </div>
        </div>

        <!-- Product 5 -->
        <div class="col-6 col-md-4 col-lg-3 product-col" data-category="foldable">
          <div class="product-card">
            <div class="product-img-wrap">
              <span class="product-badge badge-new">New</span>
              <img src="https://images.unsplash.com/photo-1678911820864-e2c55505fbbf?w=400&q=80" alt="Galaxy Z Fold 6">
              <div class="product-actions">
                <button class="action-btn" title="Wishlist"><i class="bi bi-heart"></i></button>
                <button class="action-btn" title="Quick view"><i class="bi bi-eye"></i></button>
              </div>
            </div>
            <div class="product-body">
              <p class="product-brand">Samsung</p>
              <h3 class="product-name">Galaxy Z Fold 6</h3>
              <p class="product-specs">512GB · 7.6" · Snapdragon 8</p>
              <div class="product-rating">
                <span class="stars"><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-half"></i></span>
                <span class="count">(720)</span>
              </div>
              <div class="product-footer">
                <div class="product-price">$1,799</div>
                <button class="add-cart-btn" onclick="addToCart('Galaxy Z Fold 6', 1799, 'https://images.unsplash.com/photo-1678911820864-e2c55505fbbf?w=100&q=80')"><i class="bi bi-bag-plus"></i></button>
              </div>
            </div>
          </div>
        </div>

        <!-- Product 6 -->
        <div class="col-6 col-md-4 col-lg-3 product-col" data-category="budget">
          <div class="product-card">
            <div class="product-img-wrap">
              <img src="https://images.unsplash.com/photo-1565849904461-04a58ad377e0?w=400&q=80" alt="Nothing Phone 3">
              <div class="product-actions">
                <button class="action-btn" title="Wishlist"><i class="bi bi-heart"></i></button>
                <button class="action-btn" title="Quick view"><i class="bi bi-eye"></i></button>
              </div>
            </div>
            <div class="product-body">
              <p class="product-brand">Nothing</p>
              <h3 class="product-name">Nothing Phone (3)</h3>
              <p class="product-specs">256GB · Glyph · Snapdragon 8s</p>
              <div class="product-rating">
                <span class="stars"><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star"></i></span>
                <span class="count">(1.1k)</span>
              </div>
              <div class="product-footer">
                <div class="product-price">$599</div>
                <button class="add-cart-btn" onclick="addToCart('Nothing Phone (3)', 599, 'https://images.unsplash.com/photo-1565849904461-04a58ad377e0?w=100&q=80')"><i class="bi bi-bag-plus"></i></button>
              </div>
            </div>
          </div>
        </div>

        <!-- Product 7 -->
        <div class="col-6 col-md-4 col-lg-3 product-col" data-category="accessories">
          <div class="product-card">
            <div class="product-img-wrap">
              <img src="https://images.unsplash.com/photo-1601784551446-20c9e07cdbdb?w=400&q=80" alt="MagSafe Case">
              <div class="product-actions">
                <button class="action-btn" title="Wishlist"><i class="bi bi-heart"></i></button>
                <button class="action-btn" title="Quick view"><i class="bi bi-eye"></i></button>
              </div>
            </div>
            <div class="product-body">
              <p class="product-brand">Apple</p>
              <h3 class="product-name">MagSafe Clear Case</h3>
              <p class="product-specs">iPhone 16 · Transparent</p>
              <div class="product-rating">
                <span class="stars"><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i></span>
                <span class="count">(5.2k)</span>
              </div>
              <div class="product-footer">
                <div class="product-price">$49</div>
                <button class="add-cart-btn" onclick="addToCart('MagSafe Clear Case', 49, 'https://images.unsplash.com/photo-1601784551446-20c9e07cdbdb?w=100&q=80')"><i class="bi bi-bag-plus"></i></button>
              </div>
            </div>
          </div>
        </div>

        <!-- Product 8 -->
        <div class="col-6 col-md-4 col-lg-3 product-col" data-category="audio">
          <div class="product-card">
            <div class="product-img-wrap">
              <span class="product-badge badge-sale">-15%</span>
              <img src="https://images.unsplash.com/photo-1606220588913-b3aacb4d2f46?w=400&q=80" alt="AirPods Pro">
              <div class="product-actions">
                <button class="action-btn" title="Wishlist"><i class="bi bi-heart"></i></button>
                <button class="action-btn" title="Quick view"><i class="bi bi-eye"></i></button>
              </div>
            </div>
            <div class="product-body">
              <p class="product-brand">Apple</p>
              <h3 class="product-name">AirPods Pro 2</h3>
              <p class="product-specs">ANC · USB-C · Spatial Audio</p>
              <div class="product-rating">
                <span class="stars"><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-half"></i></span>
                <span class="count">(8.7k)</span>
              </div>
              <div class="product-footer">
                <div class="product-price">$199 <span class="old">$249</span></div>
                <button class="add-cart-btn" onclick="addToCart('AirPods Pro 2', 199, 'https://images.unsplash.com/photo-1606220588913-b3aacb4d2f46?w=100&q=80')"><i class="bi bi-bag-plus"></i></button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ========== DEALS ========== -->
  <section class="deals" id="deals">
    <div class="container">
      <div class="text-center mb-4">
        <p class="section-label" style="color: var(--primary-light);">Limited Time</p>
        <h2 class="section-title" style="color:#fff;">Hot Deals</h2>
        <p class="section-sub" style="color:rgba(255,255,255,0.6);">Grab these exclusive offers before they’re gone.</p>
      </div>
      <div class="row g-4">
        <div class="col-md-4">
          <div class="deal-card">
            <div class="deal-img">
              <img src="https://images.unsplash.com/photo-1695048133142-1a20484d2569?w=300&q=80" alt="iPhone Deal">
            </div>
            <div class="deal-body">
              <span class="deal-tag">Save $150</span>
              <h5>iPhone 16 + Free Case</h5>
              <p>Get a free MagSafe case with every iPhone 16 purchase this week.</p>
              <div class="deal-price">$849 <span class="old">$999</span></div>
              <div class="progress"><div class="progress-bar" style="width:68%"></div></div>
              <p class="deal-stock">68% claimed · 12 left</p>
              <button class="btn btn-primary-custom w-100" onclick="addToCart('iPhone 16 Deal', 849, 'https://images.unsplash.com/photo-1695048133142-1a20484d2569?w=100&q=80')">Grab Deal</button>
            </div>
          </div>
        </div>
        <div class="col-md-4">
          <div class="deal-card">
            <div class="deal-img">
              <img src="https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=300&q=80" alt="Galaxy Deal">
            </div>
            <div class="deal-body">
              <span class="deal-tag">Save $200</span>
              <h5>Galaxy S25 Bundle</h5>
              <p>Phone + buds + charger. Complete package at a special price.</p>
              <div class="deal-price">$999 <span class="old">$1,199</span></div>
              <div class="progress"><div class="progress-bar" style="width:45%"></div></div>
              <p class="deal-stock">45% claimed · 28 left</p>
              <button class="btn btn-primary-custom w-100" onclick="addToCart('Galaxy S25 Bundle', 999, 'https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=100&q=80')">Grab Deal</button>
            </div>
          </div>
        </div>
        <div class="col-md-4">
          <div class="deal-card">
            <div class="deal-img">
              <img src="https://images.unsplash.com/photo-1606220588913-b3aacb4d2f46?w=300&q=80" alt="Audio Deal">
            </div>
            <div class="deal-body">
              <span class="deal-tag">Save $50</span>
              <h5>AirPods Pro 2</h5>
              <p>Industry-leading ANC at the lowest price of the year.</p>
              <div class="deal-price">$199 <span class="old">$249</span></div>
              <div class="progress"><div class="progress-bar" style="width:82%"></div></div>
              <p class="deal-stock">82% claimed · 7 left</p>
              <button class="btn btn-primary-custom w-100" onclick="addToCart('AirPods Pro 2', 199, 'https://images.unsplash.com/photo-1606220588913-b3aacb4d2f46?w=100&q=80')">Grab Deal</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ========== FEATURES ========== -->
  <section>
    <div class="container">
      <div class="row g-3">
        <div class="col-6 col-md-3">
          <div class="feature-box">
            <div class="feature-icon"><i class="bi bi-truck"></i></div>
            <h5>Free Shipping</h5>
            <p>On all orders over $50 worldwide</p>
          </div>
        </div>
        <div class="col-6 col-md-3">
          <div class="feature-box">
            <div class="feature-icon"><i class="bi bi-arrow-repeat"></i></div>
            <h5>30-Day Returns</h5>
            <p>Hassle-free returns & exchanges</p>
          </div>
        </div>
        <div class="col-6 col-md-3">
          <div class="feature-box">
            <div class="feature-icon"><i class="bi bi-shield-check"></i></div>
            <h5>2-Year Warranty</h5>
            <p>Full coverage on every device</p>
          </div>
        </div>
        <div class="col-6 col-md-3">
          <div class="feature-box">
            <div class="feature-icon"><i class="bi bi-headset"></i></div>
            <h5>24/7 Support</h5>
            <p>Expert help whenever you need</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ========== WHY US ========== -->
  <section id="about" style="background: var(--gray-100);">
    <div class="container">
      <div class="row align-items-center g-5">
        <div class="col-lg-6">
          <img src="https://images.unsplash.com/photo-1556656793-08538906a9f8?w=800&q=80" alt="Mobile store" class="why-img">
        </div>
        <div class="col-lg-6">
          <p class="section-label">Why NexPhone</p>
          <h2 class="section-title">Your trusted mobile destination</h2>
          <p style="color: var(--gray-500); line-height: 1.7; margin-bottom: 0.5rem;">
            Since 2018 we’ve helped over 50,000 customers find the perfect phone. Authentic products, competitive prices, and real human support.
          </p>
          <ul class="why-list">
            <li>
              <i class="bi bi-check-lg"></i>
              <div>
                <strong>100% Authentic</strong>
                <span>Official brand partners — no gray-market devices</span>
              </div>
            </li>
            <li>
              <i class="bi bi-check-lg"></i>
              <div>
                <strong>Price Match Guarantee</strong>
                <span>Found it cheaper? We’ll match it within 14 days</span>
              </div>
            </li>
            <li>
              <i class="bi bi-check-lg"></i>
              <div>
                <strong>Expert Advice</strong>
                <span>Chat with phone specialists before you buy</span>
              </div>
            </li>
            <li>
              <i class="bi bi-check-lg"></i>
              <div>
                <strong>Trade-In Program</strong>
                <span>Get instant credit for your old device</span>
              </div>
            </li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <!-- ========== TESTIMONIALS ========== -->
  <section class="testimonials" id="testimonials">
    <div class="container">
      <div class="text-center mb-4">
        <p class="section-label">Reviews</p>
        <h2 class="section-title">What customers say</h2>
      </div>
      <div class="row g-4">
        <div class="col-md-4">
          <div class="testimonial-card">
            <div class="testimonial-stars">
              <i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i>
            </div>
            <p class="testimonial-text">"Ordered the Galaxy S25 Ultra and it arrived the next day. Packaging was perfect and the phone is genuine. Best mobile store experience I’ve had."</p>
            <div class="testimonial-author">
              <img src="https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=100&q=80" alt="Marcus T.">
              <div>
                <h6>Marcus T.</h6>
                <span>Verified buyer</span>
              </div>
            </div>
          </div>
        </div>
        <div class="col-md-4">
          <div class="testimonial-card">
            <div class="testimonial-stars">
              <i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i>
            </div>
            <p class="testimonial-text">"Switched from another retailer. NexPhone’s prices are better and the support team actually knows phones. Already recommended to three friends."</p>
            <div class="testimonial-author">
              <img src="https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=100&q=80" alt="Priya S.">
              <div>
                <h6>Priya S.</h6>
                <span>Verified buyer</span>
              </div>
            </div>
          </div>
        </div>
        <div class="col-md-4">
          <div class="testimonial-card">
            <div class="testimonial-stars">
              <i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-half"></i>
            </div>
            <p class="testimonial-text">"Bought AirPods Pro on the hot deal. Fast shipping, easy returns policy, and the product was sealed and original. Will shop here again."</p>
            <div class="testimonial-author">
              <img src="https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=100&q=80" alt="Elena R.">
              <div>
                <h6>Elena R.</h6>
                <span>Verified buyer</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ========== NEWSLETTER ========== -->
  <section>
    <div class="container">
      <div class="newsletter">
        <h2>Stay in the loop</h2>
        <p>Get exclusive deals, new launches, and tech tips delivered to your inbox. No spam, unsubscribe anytime.</p>
        <form class="newsletter-form" onsubmit="handleNewsletter(event)">
          <input type="email" placeholder="Enter your email" required>
          <button type="submit">Subscribe</button>
        </form>
      </div>
    </div>
  </section>

  <!-- ========== CONTACT ========== -->
  <section id="contact" style="background: var(--gray-100);">
    <div class="container">
      <div class="row g-5">
        <div class="col-lg-5">
          <p class="section-label">Contact</p>
          <h2 class="section-title">Get in touch</h2>
          <p style="color: var(--gray-500); line-height: 1.7; margin-bottom: 1.75rem;">
            Questions about a product, order, or trade-in? We’re here to help.
          </p>
          <div class="contact-info-item">
            <div class="icon"><i class="bi bi-geo-alt"></i></div>
            <div>
              <h6>Visit us</h6>
              <p>128 Tech Avenue, San Francisco, CA 94107</p>
            </div>
          </div>
          <div class="contact-info-item">
            <div class="icon"><i class="bi bi-envelope"></i></div>
            <div>
              <h6>Email</h6>
              <p>support@nexphone.com</p>
            </div>
          </div>
          <div class="contact-info-item">
            <div class="icon"><i class="bi bi-telephone"></i></div>
            <div>
              <h6>Phone</h6>
              <p>+1 (415) 555-0192</p>
            </div>
          </div>
          <div class="contact-info-item">
            <div class="icon"><i class="bi bi-clock"></i></div>
            <div>
              <h6>Hours</h6>
              <p>Mon–Sat 9am–8pm · Sun 10am–6pm</p>
            </div>
          </div>
        </div>
        <div class="col-lg-7">
          <form class="contact-form" onsubmit="handleContact(event)">
            <div class="row g-3">
              <div class="col-md-6">
                <input type="text" class="form-control" placeholder="Your name" required>
              </div>
              <div class="col-md-6">
                <input type="email" class="form-control" placeholder="Email address" required>
              </div>
              <div class="col-12">
                <select class="form-control">
                  <option value="" selected disabled>How can we help?</option>
                  <option>Product inquiry</option>
                  <option>Order status</option>
                  <option>Returns & warranty</option>
                  <option>Trade-in</option>
                  <option>Other</option>
                </select>
              </div>
              <div class="col-12">
                <textarea class="form-control" rows="5" placeholder="Your message..." required></textarea>
              </div>
              <div class="col-12">
                <button type="submit" class="btn btn-primary-custom">Send Message</button>
              </div>
            </div>
          </form>
        </div>
      </div>
    </div>
  </section>

  <!-- ========== FOOTER ========== -->
  <footer>
    <div class="container">
      <div class="row g-4">
        <div class="col-lg-4">
          <div class="footer-brand">Nex<span>Phone</span></div>
          <p class="mb-3" style="max-width: 280px; font-size: 0.9rem;">Your trusted destination for the latest smartphones, accessories, and exclusive deals.</p>
          <div class="social-links">
            <a href="#"><i class="bi bi-instagram"></i></a>
            <a href="#"><i class="bi bi-facebook"></i></a>
            <a href="#"><i class="bi bi-twitter-x"></i></a>
            <a href="#"><i class="bi bi-youtube"></i></a>
          </div>
        </div>
        <div class="col-6 col-md-2">
          <h6>Shop</h6>
          <ul>
            <li><a href="#products">All Phones</a></li>
            <li><a href="#products">Flagship</a></li>
            <li><a href="#products">Budget</a></li>
            <li><a href="#deals">Deals</a></li>
          </ul>
        </div>
        <div class="col-6 col-md-2">
          <h6>Support</h6>
          <ul>
            <li><a href="#">Shipping</a></li>
            <li><a href="#">Returns</a></li>
            <li><a href="#">Warranty</a></li>
            <li><a href="#">Track Order</a></li>
          </ul>
        </div>
        <div class="col-6 col-md-2">
          <h6>Company</h6>
          <ul>
            <li><a href="#about">About</a></li>
            <li><a href="#">Careers</a></li>
            <li><a href="#">Blog</a></li>
            <li><a href="#contact">Contact</a></li>
          </ul>
        </div>
        <div class="col-6 col-md-2">
          <h6>Legal</h6>
          <ul>
            <li><a href="#">Privacy</a></li>
            <li><a href="#">Terms</a></li>
            <li><a href="#">Cookies</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom d-flex flex-column flex-md-row justify-content-between align-items-center gap-2">
        <span>&copy; 2026 NexPhone. All rights reserved.</span>
        <span>Single-page mobile shop · Built with Bootstrap</span>
      </div>
    </div>
  </footer>

  <!-- ========== CART OFFCANVAS ========== -->
  <div class="offcanvas offcanvas-end" tabindex="-1" id="cartOffcanvas">
    <div class="offcanvas-header border-bottom">
      <h5 class="offcanvas-title" style="font-family: 'Space Grotesk', sans-serif;">Your Cart</h5>
      <button type="button" class="btn-close" data-bs-dismiss="offcanvas"></button>
    </div>
    <div class="offcanvas-body d-flex flex-column">
      <div id="cartItems">
        <p class="text-muted text-center py-5" id="emptyCart">Your cart is empty</p>
      </div>
      <div class="mt-auto pt-3 border-top" id="cartFooter" style="display: none;">
        <div class="d-flex justify-content-between mb-3">
          <span class="fw-semibold">Subtotal</span>
          <span class="fw-semibold" id="cartTotal">$0</span>
        </div>
        <button class="btn btn-primary-custom w-100 mb-2">Checkout</button>
        <button class="btn btn-outline-custom w-100" data-bs-dismiss="offcanvas">Continue Shopping</button>
      </div>
    </div>
  </div>

  <!-- ========== TOAST ========== -->
  <div class="toast-container">
    <div id="addToast" class="toast align-items-center border-0 shadow" role="alert">
      <div class="d-flex">
        <div class="toast-body">
          <i class="bi bi-check-circle-fill text-success me-2"></i>
          <span id="toastMsg">Added to cart</span>
        </div>
        <button type="button" class="btn-close me-2 m-auto" data-bs-dismiss="toast"></button>
      </div>
    </div>
  </div>

  <!-- ========== BACK TO TOP ========== -->
  <button class="back-to-top" id="backToTop" aria-label="Back to top">
    <i class="bi bi-arrow-up"></i>
  </button>

  <!-- Bootstrap JS -->
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>

  <script>
    // Navbar scroll
    const nav = document.getElementById('mainNav');
    window.addEventListener('scroll', () => {
      nav.classList.toggle('scrolled', window.scrollY > 40);

      const sections = document.querySelectorAll('section[id]');
      let current = '';
      sections.forEach(section => {
        if (window.scrollY >= section.offsetTop - 120) current = section.getAttribute('id');
      });
      document.querySelectorAll('.nav-link').forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === '#' + current) link.classList.add('active');
      });

      document.getElementById('backToTop').classList.toggle('visible', window.scrollY > 500);
    });

    document.getElementById('backToTop').addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });

    // Product filter
    function filterProducts(category) {
      document.querySelectorAll('.filter-btn').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.filter === category);
      });

      document.querySelectorAll('.product-col').forEach(product => {
        if (category === 'all' || product.dataset.category === category) {
          product.classList.remove('hidden');
          product.style.display = '';
        } else {
          product.classList.add('hidden');
          setTimeout(() => {
            if (product.classList.contains('hidden')) product.style.display = 'none';
          }, 300);
        }
      });

      if (category !== 'all') {
        document.getElementById('products').scrollIntoView({ behavior: 'smooth' });
      }
    }

    // Cart
    let cart = [];

    function addToCart(name, price, img) {
      const existing = cart.find(i => i.name === name);
      if (existing) existing.qty += 1;
      else cart.push({ name, price, img, qty: 1 });
      updateCartUI();
      showToast(name + ' added to cart');
    }

    function updateCartUI() {
      const container = document.getElementById('cartItems');
      const footer = document.getElementById('cartFooter');
      const countEl = document.getElementById('cartCount');
      const totalEl = document.getElementById('cartTotal');

      const totalQty = cart.reduce((s, i) => s + i.qty, 0);
      countEl.textContent = totalQty;

      if (cart.length === 0) {
        container.innerHTML = '<p class="text-muted text-center py-5">Your cart is empty</p>';
        footer.style.display = 'none';
        return;
      }

      footer.style.display = 'block';
      let html = '';
      let total = 0;

      cart.forEach((item, idx) => {
        total += item.price * item.qty;
        html += `
          <div class="cart-item">
            <img src="${item.img}" alt="${item.name}">
            <div class="cart-item-info flex-grow-1">
              <h6>${item.name}</h6>
              <div class="text-muted" style="font-size:0.85rem;">$${item.price.toLocaleString()}</div>
              <div class="cart-qty">
                <button onclick="changeQty(${idx}, -1)">−</button>
                <span>${item.qty}</span>
                <button onclick="changeQty(${idx}, 1)">+</button>
              </div>
            </div>
            <button class="btn btn-sm p-0 text-muted" onclick="removeItem(${idx})"><i class="bi bi-x-lg"></i></button>
          </div>`;
      });

      container.innerHTML = html;
      totalEl.textContent = '$' + total.toLocaleString();
    }

    function changeQty(idx, delta) {
      cart[idx].qty += delta;
      if (cart[idx].qty <= 0) cart.splice(idx, 1);
      updateCartUI();
    }

    function removeItem(idx) {
      cart.splice(idx, 1);
      updateCartUI();
    }

    function showToast(msg) {
      document.getElementById('toastMsg').textContent = msg;
      new bootstrap.Toast(document.getElementById('addToast'), { delay: 2500 }).show();
    }

    function handleContact(e) {
      e.preventDefault();
      showToast('Message sent! We’ll reply soon.');
      e.target.reset();
    }

    function handleNewsletter(e) {
      e.preventDefault();
      showToast('Subscribed successfully!');
      e.target.reset();
    }

    // Close mobile nav on link click
    document.querySelectorAll('.nav-link').forEach(link => {
      link.addEventListener('click', () => {
        const collapse = document.getElementById('navMenu');
        if (collapse.classList.contains('show')) {
          new bootstrap.Collapse(collapse).hide();
        }
      });
    });
  </script>
</body>
</html>