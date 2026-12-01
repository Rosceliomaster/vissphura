/* ============================================================
   VIS SPHURA — Força & Forja Diária
   JavaScript compartilhado (sem dependências)
   Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861
   ============================================================ */

(function () {
  'use strict';

  /* ------------------------------------------------------------
     CONFIGURAÇÕES OFICIAIS
     ------------------------------------------------------------
     A inscrição é feita pelo Google Forms oficial (embebido na
     página de cadastro). O link da Comunidade é liberado para
     quem já se inscreveu.
     ------------------------------------------------------------ */
  const GOOGLE_FORMS_URL = 'https://forms.gle/ifCJF1gzkNtdELmHA';
  const GOOGLE_FORMS_CORRIDA_URL = 'https://forms.gle/ifCJF1gzkNtdELmHA';
  const WHATSAPP_GROUP_URL = 'https://chat.whatsapp.com/KSWxBuzgEOj5ic1xWGHkAw';
  const WHATSAPP_FORJA_URL = 'https://chat.whatsapp.com/D52f49aUwdI85iPDfAIkRN';
  const WHATSAPP_CORRIDA_URL = 'https://chat.whatsapp.com/Kg9oU0zSGPUG8cDnSQ6xTT';

  /* Mantém todos os botões de inscrição/grupo sincronizados. */
  document.querySelectorAll('[data-forms-link]').forEach(function (el) {
    el.href = GOOGLE_FORMS_URL;
  });
  document.querySelectorAll('[data-forms-corrida-link]').forEach(function (el) {
    el.href = GOOGLE_FORMS_CORRIDA_URL;
  });
  document.querySelectorAll('[data-grupo-link]').forEach(function (el) {
    el.href = WHATSAPP_GROUP_URL;
  });
  document.querySelectorAll('[data-grupo-corrida-link]').forEach(function (el) {
    el.href = WHATSAPP_CORRIDA_URL;
  });
  document.querySelectorAll('[data-grupo-forja-link]').forEach(function (el) {
    el.href = WHATSAPP_FORJA_URL;
  });

  /* ---------- Cabeçalho e menu mobile ---------- */
  const header = document.querySelector('.site-header');
  const menuToggle = document.querySelector('.menu-toggle');
  const nav = document.querySelector('.main-nav');

  function onScroll() {
    if (!header) return;
    header.classList.toggle('is-scrolled', window.scrollY > 12);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  if (menuToggle && nav) {
    menuToggle.addEventListener('click', function () {
      const aberto = nav.classList.toggle('is-open');
      menuToggle.setAttribute('aria-expanded', String(aberto));
      menuToggle.setAttribute('aria-label', aberto ? 'Fechar menu' : 'Abrir menu');
    });
    nav.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        nav.classList.remove('is-open');
        menuToggle.setAttribute('aria-expanded', 'false');
      });
    });
  }

  /* ---------- Ano no rodapé ---------- */
  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });

  /* ---------- Botão de imprimir/salvar PDF dos documentos ---------- */
  document.querySelectorAll('[data-imprimir]').forEach(function (btn) {
    btn.addEventListener('click', function () { window.print(); });
  });

  /* ---------- Revelação ao rolar ---------- */
  const reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && reveals.length) {
    const observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });
    reveals.forEach(function (el) { observer.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('is-visible'); });
  }

  /* ---------- FAQ ---------- */
  document.querySelectorAll('.faq-item__q').forEach(function (btn) {
    btn.addEventListener('click', function () {
      const item = btn.closest('.faq-item');
      const aberto = item.classList.toggle('is-open');
      btn.setAttribute('aria-expanded', String(aberto));
    });
  });

  /* ============================================================
     CERTIFICADO — prévia interativa (página Premiações)
     ============================================================ */
  const certCanvas = document.getElementById('certCanvas');
  if (certCanvas && certCanvas.getContext) {
    const ctx = certCanvas.getContext('2d');
    const nomeInput = document.getElementById('certNome');
    const btnAtualizar = document.getElementById('btnCertAtualizar');
    const btnDownload = document.getElementById('btnCertDownload');

    /* Logotipo oficial no certificado. Em file:// uma imagem local "contamina"
       o canvas e bloqueia toDataURL(), por isso ela só é carregada via http(s). */
    let logoImage = null;
    if (location.protocol !== 'file:') {
      logoImage = new Image();
      logoImage.onload = function () { desenharCertificado(); };
      logoImage.src = 'assets/logo-vis-sphura.png';
    }

    function linhaCentral(texto, y, fonte, cor) {
      ctx.font = fonte;
      ctx.fillStyle = cor;
      ctx.textAlign = 'center';
      ctx.fillText(texto, certCanvas.width / 2, y);
    }

    function desenharCertificado() {
      const W = certCanvas.width;
      const H = certCanvas.height;
      const nome = (nomeInput && nomeInput.value.trim()) || 'SEU NOME COMPLETO';

      // fundo
      const fundo = ctx.createLinearGradient(0, 0, W, H);
      fundo.addColorStop(0, '#1b1230');
      fundo.addColorStop(0.5, '#2b1b4d');
      fundo.addColorStop(1, '#120d20');
      ctx.fillStyle = fundo;
      ctx.fillRect(0, 0, W, H);

      // brilho
      const brilho = ctx.createRadialGradient(W * 0.82, H * 0.12, 20, W * 0.82, H * 0.12, 480);
      brilho.addColorStop(0, 'rgba(192,132,252,0.35)');
      brilho.addColorStop(1, 'rgba(192,132,252,0)');
      ctx.fillStyle = brilho;
      ctx.fillRect(0, 0, W, H);

      // moldura dupla
      ctx.strokeStyle = 'rgba(233,213,255,0.75)';
      ctx.lineWidth = 3;
      ctx.strokeRect(34, 34, W - 68, H - 68);
      ctx.strokeStyle = 'rgba(192,132,252,0.35)';
      ctx.lineWidth = 1.5;
      ctx.strokeRect(48, 48, W - 96, H - 96);

      // cantos decorativos
      ctx.strokeStyle = 'rgba(192,132,252,0.6)';
      ctx.lineWidth = 4;
      [[70, 70, 1, 1], [W - 70, 70, -1, 1], [70, H - 70, 1, -1], [W - 70, H - 70, -1, -1]].forEach(function (c) {
        ctx.beginPath();
        ctx.moveTo(c[0], c[1] + 34 * c[3]);
        ctx.lineTo(c[0], c[1]);
        ctx.lineTo(c[0] + 34 * c[2], c[1]);
        ctx.stroke();
      });

      // selo com o logotipo oficial no canto superior direito
      if (logoImage && logoImage.complete && logoImage.naturalWidth > 0) {
        ctx.save();
        ctx.beginPath();
        ctx.roundRect(W - 212, 78, 130, 130, 16);
        ctx.closePath();
        ctx.clip();
        ctx.drawImage(logoImage, W - 212, 78, 130, 130);
        ctx.restore();
        ctx.strokeStyle = 'rgba(192,132,252,0.7)';
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.roundRect(W - 212, 78, 130, 130, 16);
        ctx.stroke();
      }

      // cabeçalho
      linhaCentral('VIS SPHURA', 128, '800 34px Segoe UI, Arial', '#e9d5ff');
      linhaCentral('F O R Ç A   &   F O R J A   D I Á R I A', 166, '600 15px Segoe UI, Arial', '#c084fc');

      ctx.strokeStyle = 'rgba(233,213,255,0.25)';
      ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(180, 196); ctx.lineTo(W - 180, 196); ctx.stroke();

      // título
      linhaCentral('CERTIFICADO DE', 268, '800 46px Segoe UI, Arial', '#ffffff');
      linhaCentral('PARTICIPAÇÃO E VITÓRIA', 322, '800 46px Segoe UI, Arial', '#ffffff');
      linhaCentral('Ciclo de 1 Mês — Piloto de 30 Dias', 372, '500 20px Segoe UI, Arial', '#c084fc');

      // nome
      let tamanho = 58;
      if (nome.length > 32) tamanho = 42;
      else if (nome.length > 22) tamanho = 48;
      linhaCentral(nome.toUpperCase(), 470, '800 ' + tamanho + 'px Segoe UI, Arial', '#ffffff');

      ctx.strokeStyle = 'rgba(192,132,252,0.7)';
      ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(W / 2 - 230, 492); ctx.lineTo(W / 2 + 230, 492); ctx.stroke();

      // texto
      linhaCentral('Certificamos que este participante concluiu o ciclo de 30 dias,', 545, '400 21px Segoe UI, Arial', '#d8cdea');
      linhaCentral('com envio diário de vídeos no grupo e evolução no seu próprio ritmo.', 580, '400 21px Segoe UI, Arial', '#d8cdea');

      // selos da trilha
      const selos = ['1 DIA', '1 SEMANA', '15 DIAS', '1 MÊS'];
      const largura = 170, espaco = 22;
      const total = selos.length * largura + (selos.length - 1) * espaco;
      let x = (W - total) / 2;
      selos.forEach(function (s, i) {
        const grad = ctx.createLinearGradient(x, 630, x + largura, 690);
        const cores = [
          ['#f3e8ff', '#e9d5ff'],
          ['#d8b4fe', '#c084fc'],
          ['#a855f7', '#7e22ce'],
          ['#7e22ce', '#4338ca']
        ][i];
        grad.addColorStop(0, cores[0]);
        grad.addColorStop(1, cores[1]);
        ctx.fillStyle = grad;
        ctx.beginPath();
        ctx.roundRect(x, 630, largura, 58, 12);
        ctx.fill();
        ctx.font = '800 17px Segoe UI, Arial';
        ctx.fillStyle = i < 2 ? '#3b0764' : '#ffffff';
        ctx.textAlign = 'center';
        ctx.fillText(s, x + largura / 2, 666);
        x += largura + espaco;
      });

      // rodapé
      const data = new Date().toLocaleDateString('pt-BR');
      ctx.textAlign = 'left';
      ctx.font = '500 16px Segoe UI, Arial';
      ctx.fillStyle = '#b9aed3';
      ctx.fillText('Emitido por VIS SPHURA — ' + data, 90, 770);
      ctx.textAlign = 'right';
      ctx.fillText('Criação e Copyright © Uracan Marketing Multimídia · Fone: 11 98002-7861', W - 90, 770);
    }

    // roundRect pode não existir em navegadores antigos
    if (!CanvasRenderingContext2D.prototype.roundRect) {
      CanvasRenderingContext2D.prototype.roundRect = function (x, y, w, h, r) {
        this.moveTo(x + r, y);
        this.arcTo(x + w, y, x + w, y + h, r);
        this.arcTo(x + w, y + h, x, y + h, r);
        this.arcTo(x, y + h, x, y, r);
        this.arcTo(x, y, x + w, y, r);
        this.closePath();
        return this;
      };
    }

    desenharCertificado();
    if (btnAtualizar) btnAtualizar.addEventListener('click', desenharCertificado);
    if (nomeInput) nomeInput.addEventListener('input', desenharCertificado);
    if (btnDownload) {
      btnDownload.addEventListener('click', function () {
        const nome = (nomeInput && nomeInput.value.trim()) || 'participante';
        const safe = nome.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-zA-Z0-9]+/g, '-').toLowerCase();
        let urlDownload;
        try {
          urlDownload = certCanvas.toDataURL('image/png');
        } catch (err) {
          console.warn('Não foi possível exportar o canvas:', err);
          return;
        }
        const link = document.createElement('a');
        link.download = 'certificado-vis-sphura-' + safe + '.png';
        link.href = urlDownload;
        link.click();
      });
    }
  }

})();
