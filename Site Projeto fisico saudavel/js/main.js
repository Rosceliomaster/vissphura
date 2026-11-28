/* ============================================================
   VIS SPHURA — Força & Forja Diária
   JavaScript compartilhado (sem dependências)
   Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861
   ============================================================ */

(function () {
  'use strict';

  /* ------------------------------------------------------------
     CONFIGURAÇÕES — EDITE AQUI ANTES DE PUBLICAR
     ------------------------------------------------------------
     1) GOOGLE_SCRIPT_URL: cole a URL do App da Web gerada no
        Google Apps Script (termina em /exec). Veja o arquivo
        google-apps-script/Codigo.gs e o README.md.
     2) WHATSAPP_GROUP_URL: cole o link real do grupo/comunidade.
        Enquanto não for configurado, o botão de confirmação
        direciona para a organização via wa.me.
     ------------------------------------------------------------ */
  const GOOGLE_SCRIPT_URL = 'COLE_AQUI_A_URL_DO_APP_DA_WEB_EXEC';
  const WHATSAPP_GROUP_URL = 'COLE_AQUI_O_LINK_DO_GRUPO_WHATSAPP';

  const CONTATO_WHATSAPP = 'https://wa.me/5511980027861';
  const CONTATO_TEXTO = 'Ol%C3%A1!%20Quero%20entrar%20no%20grupo%20VIS%20SPHURA';

  const isPlaceholder = (v) => !v || /COLE_AQUI|SUA_URL|SEU_LINK/i.test(v);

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

  /* ============================================================
     FORMULÁRIO DE CADASTRO (página Cadastro)
     ============================================================ */
  const form = document.getElementById('formCadastro');
  if (form) {
    const campos = {
      nomeCompleto: document.getElementById('nomeCompleto'),
      whatsapp: document.getElementById('whatsapp'),
      cidadeUf: document.getElementById('cidadeUf'),
      nivelInicial: document.getElementById('nivelInicial'),
      aceiteRegras: document.getElementById('aceiteRegras')
    };
    const erros = {
      nomeCompleto: document.getElementById('err-nome'),
      whatsapp: document.getElementById('err-whatsapp'),
      cidadeUf: document.getElementById('err-cidade'),
      nivelInicial: document.getElementById('err-nivel'),
      aceiteRegras: document.getElementById('err-aceite')
    };
    const aceiteBox = document.getElementById('aceiteBox');
    const btnSubmit = form.querySelector('button[type="submit"]');
    const modal = document.getElementById('modalSucesso');
    const btnGrupo = document.getElementById('btnGrupo');
    const btnFecharModal = document.getElementById('btnFecharModal');
    const modalDemo = document.getElementById('modalDemo');
    let ultimoFoco = null;

    /* Máscara de WhatsApp enquanto digita */
    function mascaraWhatsApp(valor) {
      const d = valor.replace(/\D/g, '').slice(0, 11);
      if (d.length <= 2) return d.length ? '(' + d : '';
      if (d.length <= 6) return '(' + d.slice(0, 2) + ') ' + d.slice(2);
      const divisor = d.length > 10 ? 7 : 6;
      return '(' + d.slice(0, 2) + ') ' + d.slice(2, divisor) + '-' + d.slice(divisor);
    }
    campos.whatsapp.addEventListener('input', function () {
      campos.whatsapp.value = mascaraWhatsApp(campos.whatsapp.value);
    });

    function setErro(campo, mensagem) {
      const input = campos[campo];
      const alvo = erros[campo];
      if (alvo) alvo.textContent = mensagem;
      if (input) input.classList.toggle('is-invalid', Boolean(mensagem));
      if (campo === 'aceiteRegras' && aceiteBox) aceiteBox.classList.toggle('is-invalid', Boolean(mensagem));
    }

    function validar() {
      let ok = true;
      let primeiroInvalido = null;

      const nome = campos.nomeCompleto.value.trim();
      if (nome.length < 3 || nome.split(/\s+/).length < 2) {
        setErro('nomeCompleto', 'Informe nome e sobrenome.');
        ok = false; primeiroInvalido = primeiroInvalido || campos.nomeCompleto;
      } else setErro('nomeCompleto', '');

      const digits = campos.whatsapp.value.replace(/\D/g, '');
      if (digits.length < 10 || digits.length > 11) {
        setErro('whatsapp', 'Digite um WhatsApp com DDD (10 ou 11 dígitos).');
        ok = false; primeiroInvalido = primeiroInvalido || campos.whatsapp;
      } else setErro('whatsapp', '');

      if (campos.cidadeUf.value.trim().length < 3) {
        setErro('cidadeUf', 'Informe cidade e UF (ex.: São Paulo/SP).');
        ok = false; primeiroInvalido = primeiroInvalido || campos.cidadeUf;
      } else setErro('cidadeUf', '');

      if (!campos.nivelInicial.value) {
        setErro('nivelInicial', 'Selecione seu nível atual.');
        ok = false; primeiroInvalido = primeiroInvalido || campos.nivelInicial;
      } else setErro('nivelInicial', '');

      if (!campos.aceiteRegras.checked) {
        setErro('aceiteRegras', 'É preciso aceitar as regras para se inscrever.');
        ok = false; primeiroInvalido = primeiroInvalido || campos.aceiteRegras;
      } else setErro('aceiteRegras', '');

      if (primeiroInvalido) primeiroInvalido.focus();
      return ok;
    }

    // limpa o erro assim que o usuário corrige o campo
    Object.keys(campos).forEach(function (chave) {
      campos[chave].addEventListener(chave === 'nivelInicial' ? 'change' : 'input', function () {
        setErro(chave, '');
      });
    });

    function abrirModal() {
      const usaLinkReal = !isPlaceholder(WHATSAPP_GROUP_URL);
      if (btnGrupo) {
        if (usaLinkReal) {
          btnGrupo.href = WHATSAPP_GROUP_URL;
          btnGrupo.textContent = 'Entrar no grupo do WhatsApp →';
        } else {
          btnGrupo.href = CONTATO_WHATSAPP + '?text=' + CONTATO_TEXTO;
          btnGrupo.textContent = 'Falar com a organização no WhatsApp →';
        }
      }
      if (modalDemo) {
        modalDemo.textContent = usaLinkReal
          ? ''
          : 'Modo demonstração: configure a URL do Apps Script e o link real do grupo em js/main.js antes de publicar.';
      }
      if (modal) {
        modal.classList.add('is-open');
        modal.setAttribute('aria-hidden', 'false');
      }
      if (btnFecharModal) btnFecharModal.focus();
    }

    function fecharModal() {
      if (!modal) return;
      modal.classList.remove('is-open');
      modal.setAttribute('aria-hidden', 'true');
      if (ultimoFoco) ultimoFoco.focus();
    }

    if (btnFecharModal) btnFecharModal.addEventListener('click', fecharModal);
    if (modal) {
      modal.addEventListener('click', function (e) { if (e.target === modal) fecharModal(); });
    }
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && modal && modal.classList.contains('is-open')) fecharModal();
    });

    // Envio
    form.addEventListener('submit', async function (e) {
      e.preventDefault();
      if (!validar()) return;

      ultimoFoco = document.activeElement;
      const textoOriginal = btnSubmit ? btnSubmit.textContent : '';
      if (btnSubmit) {
        btnSubmit.disabled = true;
        btnSubmit.textContent = 'Registrando sua inscrição...';
      }

      const payload = {
        nome_completo: campos.nomeCompleto.value.trim(),
        whatsapp: campos.whatsapp.value.trim(),
        cidade_uf: campos.cidadeUf.value.trim(),
        nivel_inicial: campos.nivelInicial.value,
        aceite_regras: campos.aceiteRegras.checked ? 'SIM' : 'NAO',
        data_hora_local: new Date().toISOString()
      };

      if (!isPlaceholder(GOOGLE_SCRIPT_URL)) {
        try {
          /* mode: 'no-cors' evita bloqueio do navegador em requisições
             diretas ao Google Apps Script. A resposta não pode ser lida,
             por isso a confirmação é exibida localmente. */
          await fetch(GOOGLE_SCRIPT_URL, {
            method: 'POST',
            mode: 'no-cors',
            headers: { 'Content-Type': 'text/plain;charset=utf-8' },
            body: JSON.stringify(payload)
          });
        } catch (err) {
          console.warn('Não foi possível gravar no Apps Script:', err);
        }
      } else {
        console.info('VIS SPHURA: URL do Apps Script não configurada — inscrição em modo demonstração.');
      }

      if (btnSubmit) {
        btnSubmit.disabled = false;
        btnSubmit.textContent = textoOriginal;
      }
      form.reset();
      setErro('aceiteRegras', '');
      abrirModal();
    });
  }
})();
