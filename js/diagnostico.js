/* ============================================================
   VIS SPHURA — Diagnóstico de Forja
   Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861
   ============================================================ */

(function () {
  'use strict';

  const $ = (id) => document.getElementById(id);
  if (!$('btnCalcular')) return;

  /* Repertório detalhado por modalidade e biotipo. */
  const REPERTORIO = {
    musculacao: {
      titulo: 'Musculação',
      treinos: {
        ecto: [
          { dia: 'Seg (A - Peito/Tríceps)', ex: 'Supino reto, Supino inclinado halteres, Tríceps pulley, Paralela/Banco', series: '3–4', reps: '6–10', descanso: '90–120s' },
          { dia: 'Ter (B - Costas/Bíceps)', ex: 'Pulley frente, Remada curvada, Remada baixa, Rosca direta barra', series: '3–4', reps: '6–10', descanso: '90–120s' },
          { dia: 'Qua', ex: 'Recuperação ativa / Mobilidade leve (15–20 min)', series: '1', reps: 'Leve', descanso: '—' },
          { dia: 'Qui (C - Pernas/Ombros)', ex: 'Agachamento livre ou Leg press, Cadeira extensora, Desenvolvimento, Elevação lateral', series: '3–4', reps: '6–10', descanso: '90–120s' },
          { dia: 'Sex (D - Upper/Core)', ex: 'Supino inclinado máquina, Pulley costas, Rosca alternada, Abdominal infra', series: '3', reps: '8–12', descanso: '75–90s' }
        ],
        meso: [
          { dia: 'Seg (A - Peito/Ombros/Tríceps)', ex: 'Supino reto, Supino inclinado, Elevação lateral, Tríceps pulley', series: '3–4', reps: '8–12', descanso: '60–90s' },
          { dia: 'Ter (B - Costas/Bíceps)', ex: 'Pulley frente, Remada baixa, Remada unilateral, Rosca direta', series: '3–4', reps: '8–12', descanso: '60–90s' },
          { dia: 'Qua (C - Pernas/Core)', ex: 'Agachamento, Leg press, Mesa flexora, Prancha abdominal', series: '3–4', reps: '10–12', descanso: '60–90s' },
          { dia: 'Qui (D - Empurrar/Puxar)', ex: 'Desenvolvimento, Crucifixo/Peck deck, Pulley triângulo, Rosca martelo', series: '3', reps: '10–12', descanso: '60s' },
          { dia: 'Sex (E - Inferiores/Cond.)', ex: 'Afundo/Búlgaro, Stiff/Elevação pélvica, Panturrilha em pé, Abdominal', series: '3–4', reps: '10–15', descanso: '60s' }
        ],
        endo: [
          { dia: 'Seg (Circuito A - Full/Upper)', ex: 'Supino inclinado, Pulley frente, Desenvolvimento, Remada baixa, Abdominal', series: '3–4', reps: '12–15', descanso: '30–45s' },
          { dia: 'Ter (Circuito B - Lower/Metab.)', ex: 'Agachamento/Leg press, Cadeira flexora, Elevação lateral, Rosca direta', series: '3–4', reps: '12–15', descanso: '30–45s' },
          { dia: 'Qua (Aeróbico + Core)', ex: 'Esteira/Bike ritmo constante + Prancha e Infra', series: '1', reps: '30–40 min', descanso: '30s' },
          { dia: 'Qui (Circuito C - Força/Dens.)', ex: 'Supino reto, Remada curvada, Tríceps pulley, Rosca alternada', series: '3–4', reps: '12–15', descanso: '30–45s' },
          { dia: 'Sex (Circuito D - Pernas/Final)', ex: 'Leg press, Extensora, Panturrilha, Abdominal bicicleta', series: '3–4', reps: '15', descanso: '30–45s' }
        ]
      }
    },
    calistenia: {
      titulo: 'Calistenia',
      treinos: {
        ecto: [
          { dia: 'Seg (Força Empurrar)', ex: 'Flexão tradicional, Flexão declinada, Paralela/Banco, Isometria prancha', series: '3–4', reps: '6–10 / 20–30s', descanso: '90s' },
          { dia: 'Ter (Força Puxar)', ex: 'Barra fixa ou Australiana, Remada na mesa/argola, Isometria pendurado', series: '3–4', reps: '5–10 / 20s', descanso: '90s' },
          { dia: 'Qua', ex: 'Descanso ou mobilidade articular leve', series: '1', reps: '15 min', descanso: '—' },
          { dia: 'Qui (Pernas/Estabilidade)', ex: 'Agachamento búlgaro, Afundo, Wall sit (cadeira na parede)', series: '3–4', reps: '8–12 / 30s', descanso: '90s' },
          { dia: 'Sex (Core/Controle)', ex: 'Flexão diamante/fechada, Hollow hold, Prancha lateral', series: '3', reps: '8–12 / 25s', descanso: '75s' }
        ],
        meso: [
          { dia: 'Seg (Empurrar + Core)', ex: 'Flexão padrão, Flexão ombros/pike, Paralela, Prancha abdominal', series: '3–4', reps: '10–15 / 30–45s', descanso: '60s' },
          { dia: 'Ter (Puxar + Braços)', ex: 'Barra fixa/Australiana, Flexão fechada, Isometria barra/prancha', series: '3–4', reps: '8–14 / 30s', descanso: '60s' },
          { dia: 'Qua (Inferiores)', ex: 'Agachamento livre, Afundo alternado, Panturrilha unilateral, Wall sit', series: '3–4', reps: '12–18 / 40s', descanso: '60s' },
          { dia: 'Qui (Circuito Técnico)', ex: 'Flexão declinada, Australiana, Agachamento salto controlado, Prancha', series: '3', reps: '10–15', descanso: '45–60s' },
          { dia: 'Sex (Resistência + Mobil.)', ex: 'Flexões variadas, Afundo, Mountain climber, Alongamento dinâmico', series: '3', reps: '12–15', descanso: '60s' }
        ],
        endo: [
          { dia: 'Seg (Bloco Metabólico A)', ex: 'Flexão inclinada/padrão, Agachamento livre, Mountain climber, Prancha', series: '4', reps: '12–20 / 30s', descanso: '30–45s' },
          { dia: 'Ter (Bloco Metabólico B)', ex: 'Australiana/Remada, Afundo, Burpee adaptado, Wall sit', series: '4', reps: '12–18 / 30s', descanso: '30–45s' },
          { dia: 'Qua (Cardio + Core)', ex: 'Polichinelos/Corrida no lugar + Prancha e Abdominal infra', series: '4', reps: '40s / 20s', descanso: '30s' },
          { dia: 'Qui (Bloco Metabólico C)', ex: 'Flexão fechada, Agachamento sumô, Escalador, Prancha lateral', series: '4', reps: '12–20 / 30s', descanso: '30–45s' },
          { dia: 'Sex (Circuito Final)', ex: 'Agachamento, Flexão, Afundo, Prancha frontal', series: '3–4', reps: '15 / 30s', descanso: '30–45s' }
        ]
      }
    },
    aerobico: {
      titulo: 'Aeróbico',
      treinos: {
        ecto: [
          { dia: 'Seg (Base Curta)', ex: 'Corrida leve ou Bicicleta/Spinning em ritmo conversável', series: '1', reps: '20–25 min', descanso: '—' },
          { dia: 'Ter', ex: 'Descanso ou mobilidade leve', series: '1', reps: '15 min', descanso: '—' },
          { dia: 'Qua (Ritmo Controlado)', ex: 'Bicicleta, Dança ou Trote leve com cadência estável', series: '1', reps: '25–30 min', descanso: '—' },
          { dia: 'Qui', ex: 'Descanso ativo / alongamento', series: '1', reps: '15 min', descanso: '—' },
          { dia: 'Sex (Estímulo Curto)', ex: 'Fartlek leve ou Spinning com pequenas subidas (6 blocos de 30s)', series: '1', reps: '20–25 min', descanso: '1 min' }
        ],
        meso: [
          { dia: 'Seg (Aeróbico Contínuo)', ex: 'Corrida, Bicicleta ou Dança em ritmo moderado', series: '1', reps: '30–40 min', descanso: '—' },
          { dia: 'Ter (Intervalado)', ex: 'Tiros de corrida ou Spinning: 1 min forte / 1 min30 leve', series: '8–10x', reps: '25–30 min', descanso: '1m30' },
          { dia: 'Qua (Ritmo Livre)', ex: 'Dança aeróbica ou Bicicleta ritmo constante', series: '1', reps: '35 min', descanso: '—' },
          { dia: 'Qui (Subida / Cadência)', ex: 'Spinning com carga moderada ou corrida em leve aclive', series: '1', reps: '30–35 min', descanso: '—' },
          { dia: 'Sex (Tempo / Consistência)', ex: 'Corrida progressiva ou ritmo contínuo moderado', series: '1', reps: '30–40 min', descanso: '—' }
        ],
        endo: [
          { dia: 'Seg (Base Metabólica)', ex: 'Caminhada rápida/trote, Bicicleta ou Dança ritmo constante', series: '1', reps: '40–50 min', descanso: '—' },
          { dia: 'Ter (HIIT Adaptado)', ex: 'Bike/Esteira: 30s estímulo intenso / 45s recuperação', series: '10–12x', reps: '30 min', descanso: '45s' },
          { dia: 'Qua (Cardio Contínuo)', ex: 'Dança ou Bicicleta ritmo moderado-alto', series: '1', reps: '40–45 min', descanso: '—' },
          { dia: 'Qui (Intervalado Resistência)', ex: 'Corrida/Spinning: 1 min moderado-forte / 1 min leve', series: '10x', reps: '30–35 min', descanso: '1 min' },
          { dia: 'Sex (Volume Aeróbico)', ex: 'Sessão contínua moderada (caminhada/trote/bike/dança)', series: '1', reps: '45–50 min', descanso: '—' }
        ]
      }
    }
  };

  const NOMES_BIOTIPO = { ecto: 'Ectomorfo', meso: 'Mesomorfo', endo: 'Endomorfo' };
  const FOCOS = [
    'Base e adaptação',
    'Volume progressivo',
    'Densidade e intensidade',
    'Consolidação do ciclo'
  ];

  function esc(texto) {
    return String(texto == null ? '' : texto)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  function somenteDigitos(v) { return String(v || '').replace(/\D/g, ''); }

  function mascaraWhatsapp(valor) {
    const d = somenteDigitos(valor).slice(0, 11);
    if (d.length <= 2) return d.length ? '(' + d : '';
    if (d.length <= 6) return '(' + d.slice(0, 2) + ') ' + d.slice(2);
    const corte = d.length > 10 ? 7 : 6;
    return '(' + d.slice(0, 2) + ') ' + d.slice(2, corte) + '-' + d.slice(corte);
  }

  function chaveAtual() {
    const nome = $('diagNome').value.trim().toLowerCase().replace(/\s+/g, '-');
    const tel = somenteDigitos($('diagWhatsapp').value);
    return 'vis_sphura_diag_' + nome + '_' + tel;
  }

  function carregarHistorico(chave) {
    try { return JSON.parse(localStorage.getItem(chave) || '[]'); }
    catch (e) { return []; }
  }

  function salvarHistorico(chave, historico) { localStorage.setItem(chave, JSON.stringify(historico)); }

  function mostrarStatus(texto, erro) {
    const el = $('diagStatus');
    el.textContent = texto;
    el.classList.toggle('is-erro', Boolean(erro));
    el.hidden = false;
  }

  function dispararDownload(conteudo, nomeArquivo, mime) {
    const blob = new Blob([conteudo], { type: mime });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = nomeArquivo;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  }

  function csvEsc(valor) { return '"' + String(valor == null ? '' : valor).replace(/"/g, '""') + '"'; }

  function exportarCSV() {
    const chave = chaveAtual();
    const hist = carregarHistorico(chave);
    if (!hist.length) { mostrarStatus('Nenhum ciclo salvo para exportar.', true); return; }
    const linhas = [[
      'Ciclo', 'Data', 'Atleta', 'WhatsApp', 'Biotipo', 'Modalidade', 'Nivel',
      'Frequencia_Anterior', 'PSE_Anterior', 'Desconforto_Anterior',
      'Semana', 'Dia_Bloco', 'Exercicios', 'Series_Tempo', 'Reps_Ritmo', 'Descanso'
    ].map(csvEsc).join(';')];
    hist.forEach(function (h) {
      const feedback = h.feedback || {};
      const plano = h.planoCompleto;
      const meta = [
        'Ciclo ' + String(h.ciclo).padStart(2, '0'),
        h.criadoEm, $('diagNome').value.trim(), h.whatsapp || $('diagWhatsapp').value.trim(),
        h.biotipo, h.modalidadeTitulo, h.nivel,
        feedback.frequencia || 'Inicial', feedback.pse != null ? feedback.pse : '-',
        feedback.dor === 'sim' ? 'Sim' : (feedback.dor ? 'Não' : '-')
      ];
      if (!plano || !plano.semanas) {
        linhas.push(meta.concat(['—', '—', '—', '—', '—', '—']).map(csvEsc).join(';'));
        return;
      }
      plano.semanas.forEach(function (s) {
        s.blocos.forEach(function (b) {
          linhas.push(meta.concat([
            'Semana ' + s.numero, b.dia, b.ex, b.series, b.reps, b.descanso
          ]).map(csvEsc).join(';'));
        });
      });
    });
    const digits = somenteDigitos($('diagWhatsapp').value) || 'participante';
    dispararDownload('\ufeff' + linhas.join('\n'), 'vissphura-forja-' + digits + '.csv', 'text/csv;charset=utf-8');
    mostrarStatus('CSV exportado com ' + hist.length + ' ciclo(s).', false);
  }

  function limparHistorico() {
    localStorage.removeItem(chaveAtual());
    $('diagHistorico').hidden = true;
    ['resultado', 'feedback', 'planilha'].forEach(function (id) { $(id).hidden = true; });
    planoAtual = null;
    biotipoAtual = null;
    mostrarStatus('Histórico apagado deste navegador.', false);
  }

  function validarImportacao(parsed) {
    let brutos = [];
    if (Array.isArray(parsed)) brutos = parsed;
    else if (parsed && Array.isArray(parsed.ciclos)) brutos = parsed.ciclos;
    else if (parsed && typeof parsed === 'object') {
      Object.keys(parsed).forEach(function (k) {
        const v = parsed[k];
        if (Array.isArray(v)) brutos = brutos.concat(v);
      });
    }
    const validos = brutos.filter(function (item) {
      return item && typeof item === 'object' && item.plano && Array.isArray(item.plano.semanas);
    });
    if (!validos.length) return { ok: false, erro: 'Nenhum ciclo compatível encontrado no arquivo.' };
    return { ok: true, ciclos: validos };
  }

  function calcularBiotipo(d) {
    const pontos = { ecto: 0, meso: 0, endo: 0 };
    const alturaM = d.altura / 100;
    const imc = d.peso / (alturaM * alturaM);
    const cinturaAltura = d.cintura / d.altura;

    if (imc < 20) pontos.ecto += 2;
    else if (imc < 25) pontos.meso += 2;
    else pontos.endo += 2;

    if (cinturaAltura < 0.42) pontos.ecto += 1;
    else if (cinturaAltura <= 0.52) pontos.meso += 1;
    else pontos.endo += 2;

    if (d.dedos === 'folga') pontos.ecto += 2;
    else if (d.dedos === 'tocam') pontos.meso += 2;
    else if (d.dedos === 'alcancam') pontos.endo += 2;
    else if (d.punho) {
      const limite = d.sexo === 'feminino' ? 16 : 18;
      if (d.punho < limite) pontos.ecto += 2;
      else if (d.punho <= limite + 2) pontos.meso += 2;
      else pontos.endo += 2;
    } else pontos.meso += 1;

    ['q1', 'q2', 'q3'].forEach(function (q) { if (d[q]) pontos[d[q]] += 2; });

    const ordem = ['ecto', 'meso', 'endo'].sort(function (a, b) { return pontos[b] - pontos[a]; });
    const predominante = ordem[0];
    const segundo = ordem[1];
    const temSecundario = pontos[segundo] > 0 && pontos[predominante] - pontos[segundo] <= 2;
    const total = pontos.ecto + pontos.meso + pontos.endo || 1;
    const percentual = {
      ecto: Math.round((pontos.ecto / total) * 100),
      meso: Math.round((pontos.meso / total) * 100),
      endo: Math.round((pontos.endo / total) * 100)
    };
    const rotulo = temSecundario
      ? NOMES_BIOTIPO[segundo].replace('omorfo', '-') + NOMES_BIOTIPO[predominante]
      : NOMES_BIOTIPO[predominante];

    const diretrizes = {
      ecto: 'Foco em eficiência energética: movimentos compostos, controle da execução, descanso adequado e nutrição consistente. Evite excesso de cardio longo.',
      meso: 'Boa responsividade: combine força, tônus e condicionamento com progressão gradual e variação periódica para manter a evolução.',
      endo: 'Foco em densidade e constância: pausas mais enxutas, boa frequência semanal e progressão gradual sem saltos bruscos de volume.'
    };

    return {
      predominante: predominante,
      secundario: temSecundario ? segundo : null,
      rotulo: rotulo,
      pontos: pontos,
      percentual: percentual,
      imc: imc,
      cinturaAltura: cinturaAltura,
      diretriz: diretrizes[predominante]
    };
  }

  function escalarSeries(texto, fator) {
    const match = String(texto).match(/(\d+)/);
    if (!match) return texto;
    const atual = parseInt(match[1], 10);
    const novo = Math.max(1, Math.round(atual * fator));
    return String(texto).replace(String(atual), String(novo));
  }

  function gerarPlano(config) {
    const base = REPERTORIO[config.modalidade];
    const blocosBase = base.treinos[config.biotipo] || base.treinos.meso;
    const ajuste = config.ajuste || {};
    let fator = 1;
    let nota = 'Ciclo inicial estruturado para adaptação e consistência.';

    if (config.nivel === 'iniciante') fator *= 0.9;
    if (config.nivel === 'avancado') fator *= 1.1;

    if (ajuste.frequencia === 'baixa' || ajuste.pse >= 8 || ajuste.dor === 'sim') {
      fator *= 0.8;
      nota = 'Ajuste de proteção/consolidação (~-20% de volume) por frequência menor, esforço elevado ou desconforto articular.';
    } else if (ajuste.frequencia === 'alta' && ajuste.pse <= 6) {
      fator *= 1.15;
      nota = 'Progressão aplicada (+15% de volume): boa frequência e percepção de esforço controlada.';
    } else if (ajuste.frequencia) {
      fator *= 1.05;
      nota = 'Manutenção com progressão moderada (+5%) e renovação de estímulos para evitar platô.';
    }

    const semanas = [1, 2, 3, 4].map(function (num) {
      const fatorSemana = fator * (1 + (num - 1) * 0.04);
      return {
        numero: num,
        foco: FOCOS[num - 1],
        blocos: blocosBase.map(function (b) {
          return {
            dia: b.dia,
            ex: b.ex,
            series: escalarSeries(b.series, fatorSemana),
            reps: b.reps,
            descanso: b.descanso
          };
        })
      };
    });

    return {
      ciclo: config.ciclo || 1,
      modalidade: config.modalidade,
      modalidadeTitulo: base.titulo,
      nivel: config.nivel,
      biotipo: config.biotipo,
      blocos: blocosBase,
      semanas: semanas,
      ajuste: ajuste,
      nota: nota,
      criadoEm: new Date().toLocaleString('pt-BR')
    };
  }

  function renderResultado(b) {
    const barras = ['ecto', 'meso', 'endo'].map(function (e) {
      return '<div class="diag-barra"><span>' + NOMES_BIOTIPO[e] + ' · ' + b.percentual[e] + '%</span>' +
        '<div class="diag-barra__trilha"><div class="diag-barra__preenchimento" style="width:' +
        b.percentual[e] + '%"></div></div></div>';
    }).join('');
    $('diagResultado').innerHTML =
      '<div class="diag-resultado-topo"><div><div class="diag-biotipo">' + esc(b.rotulo) + '</div>' +
      '<div class="diag-secundario">IMC ' + b.imc.toFixed(1) + ' · Cintura/Altura ' + b.cinturaAltura.toFixed(2) + '</div></div>' +
      '<div class="diag-barras">' + barras + '</div></div>' +
      '<p class="diag-diretriz"><strong>Diretriz:</strong> ' + esc(b.diretriz) + '</p>';
    $('resultado').hidden = false;
    $('feedback').hidden = false;
  }

  function renderFicha(plano, nome, whatsapp, biotipo) {
    const cabecalhoImpressao = '<div class="print-only-header">' +
      '<div class="print-brand">' +
      '<img src="assets/logo-vis-sphura.png" alt="VIS SPHURA" class="print-logo">' +
      '<div><span class="print-kicker">VIS SPHURA · Força &amp; Forja Diária</span>' +
      '<h2>FICHA DE TREINO — CICLO ' + String(plano.ciclo).padStart(2, '0') +
      ' (MÊS ' + plano.ciclo + ')</h2></div></div>' +
      '<div class="print-meta">' +
      '<div><strong>Atleta:</strong> <span class="print-capitalize">' + esc(nome) + '</span></div>' +
      '<div><strong>Biotipo:</strong> ' + esc(biotipo) + ' · <strong>Modalidade:</strong> ' + esc(plano.modalidadeTitulo) + '</div>' +
      '<div><strong>Nível:</strong> <span class="print-capitalize">' + esc(plano.nivel) + '</span> · <strong>Emitido em:</strong> ' +
      esc(new Date().toLocaleDateString('pt-BR')) + '</div></div></div>';

    const rodapeImpressao = '<footer class="print-only-footer">' +
      '<span><strong>Site:</strong> https://vissphura.vercel.app</span>' +
      '<span>·</span>' +
      '<span><strong>WhatsApp:</strong> 11 98002-7861</span>' +
      '</footer>';

    const cabecalho = '<div class="plan-secao"><h2>Ficha do atleta — Ciclo ' + plano.ciclo + '</h2>' +
      '<p><strong>Nome:</strong> ' + esc(nome) + ' &nbsp; | &nbsp; <strong>WhatsApp:</strong> ' + esc(whatsapp) +
      ' &nbsp; | &nbsp; <strong>Biotipo:</strong> ' + esc(biotipo) + ' &nbsp; | &nbsp; <strong>Modalidade:</strong> ' +
      esc(plano.modalidadeTitulo) + ' &nbsp; | &nbsp; <strong>Nível:</strong> ' + esc(plano.nivel) +
      ' &nbsp; | &nbsp; <strong>Gerado em:</strong> ' + esc(plano.criadoEm) + '</p>' +
      '<p><strong>Ajuste do ciclo:</strong> ' + esc(plano.nota) + '</p></div>';

    const semanas = plano.semanas.map(function (s) {
      const linhas = s.blocos.map(function (b) {
        return '<tr><td>' + esc(b.dia) + '</td><td>' + esc(b.ex) + '</td><td>' + esc(b.series) +
          '</td><td>' + esc(b.reps) + '</td><td>' + esc(b.descanso) +
          '</td><td class="plan-linha-vazia">Carga / tempo: ____________ &nbsp; OK: ___</td></tr>';
      }).join('');
      return '<div class="plan-secao"><h3>Semana ' + s.numero + ' — ' + esc(s.foco) + '</h3>' +
        '<table class="plan-tabela"><thead><tr><th>Dia / Bloco</th><th>Exercícios / Estímulo</th><th>Séries</th>' +
        '<th>Reps / Tempo</th><th>Descanso</th><th>Registro do aluno</th></tr></thead><tbody>' +
        linhas + '</tbody></table></div>';
    }).join('');

    let dias = '';
    for (let d = 1; d <= 30; d++) {
      dias += '<div class="plan-dia"><strong>D' + String(d).padStart(2, '0') +
        '</strong><span class="plan-dia__marca" aria-hidden="true"></span></div>';
    }

    const fechamento = '<div class="plan-secao print-fechamento"><h3>Fechamento do ciclo — preencher para reformular o próximo mês</h3>' +
      '<p>Frequência estimada: ____% &nbsp; | &nbsp; PSE médio (1–10): ____ &nbsp; | &nbsp; ' +
      'Dor/limitação: ( ) Não &nbsp; ( ) Sim: ________________</p>' +
      '<div class="plan-anotacoes">Carga/tempo registrado, evolução, dificuldades e ajustes desejados:</div></div>';

    return cabecalhoImpressao + cabecalho + semanas + '<div class="plan-secao"><h3>Controle mensal — 30 dias</h3>' +
      '<div class="plan-checklist">' + dias + '</div>' +
      '<h4>Anotações e feedback do ciclo</h4>' +
      '<div class="plan-anotacoes">O que evoluiu? O que travou? Onde houve desconforto? O que ajustar no próximo ciclo?</div></div>' +
      fechamento + rodapeImpressao;
  }

  let planoAtual = null;
  let biotipoAtual = null;

  function renderPlano(plano) {
    planoAtual = plano;
    $('diagPlano').innerHTML = renderFicha(
      plano, $('diagNome').value.trim(), $('diagWhatsapp').value.trim(),
      NOMES_BIOTIPO[plano.biotipo]
    );
    $('planilha').hidden = false;
    $('diagTabs').innerHTML = plano.semanas.map(function (s, i) {
      return '<button type="button" class="diag-tab' + (i === 0 ? ' is-ativo' : '') +
        '" data-semana="' + i + '">Semana ' + s.numero + '</button>';
    }).join('');
    document.querySelectorAll('.diag-tab').forEach(function (btn) {
      btn.addEventListener('click', function () {
        document.querySelectorAll('.diag-tab').forEach(function (b) { b.classList.remove('is-ativo'); });
        btn.classList.add('is-ativo');
        const s = plano.semanas[Number(btn.dataset.semana)];
        const secoes = $('diagPlano').querySelectorAll('.plan-secao');
        if (secoes[s.numero]) secoes[s.numero].scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    });
  }

  function lerFormulario() {
    return {
      nome: $('diagNome').value.trim(),
      whatsapp: $('diagWhatsapp').value.trim(),
      modalidade: $('diagModalidade').value,
      nivel: $('diagNivel').value,
      sexo: $('diagSexo').value,
      idade: Number($('diagIdade').value),
      altura: Number($('diagAltura').value),
      peso: Number($('diagPeso').value),
      punho: Number($('diagPunho').value) || 0,
      dedos: $('diagDedos').value,
      cintura: Number($('diagCintura').value),
      q1: (document.querySelector('input[name="q1"]:checked') || {}).value,
      q2: (document.querySelector('input[name="q2"]:checked') || {}).value,
      q3: (document.querySelector('input[name="q3"]:checked') || {}).value
    };
  }

  function validar(d) {
    const erros = [];
    if (d.nome.length < 3) erros.push('informe o nome completo');
    if (somenteDigitos(d.whatsapp).length < 10) erros.push('informe o WhatsApp com DDD');
    if (!d.modalidade || !d.nivel) erros.push('selecione modalidade e nível');
    if (!d.idade || d.idade < 12 || d.idade > 100) erros.push('informe uma idade válida');
    if (!d.altura || d.altura < 120 || d.altura > 230) erros.push('informe a altura em cm');
    if (!d.peso || d.peso < 30 || d.peso > 250) erros.push('informe o peso em kg');
    if (!d.cintura || d.cintura < 50 || d.cintura > 200) erros.push('informe a cintura em cm');
    if (!d.q1 || !d.q2 || !d.q3) erros.push('responda as 3 perguntas objetivas');
    return erros;
  }

  function feedbackAtual() {
    return {
      frequencia: $('diagFrequencia').value,
      pse: Number($('diagPSE').value),
      dor: $('diagDor').value,
      regiao: $('diagRegiao').value.trim()
    };
  }

  function mostrarHistorico() {
    const hist = carregarHistorico(chaveAtual());
    const box = $('diagHistorico');
    if (!hist.length) {
      box.innerHTML = 'Nenhum ciclo salvo para este nome/WhatsApp neste navegador.';
      box.hidden = false;
      return;
    }
    box.innerHTML = '<strong>Linha do tempo — ' + hist.length + ' ciclo(s) registrado(s):</strong><ul class="diag-historico-lista">' +
      hist.map(function (h, i) {
        return '<li><span>Ciclo ' + h.ciclo + ' — ' + esc(h.modalidadeTitulo) + ' — ' + esc(h.biotipo) +
          ' — ' + esc(h.criadoEm) + '</span> <button type="button" class="btn btn--ghost btn--sm" data-ciclo="' +
          i + '">Abrir Ficha</button></li>';
      }).join('') + '</ul><p>Selecione qualquer ciclo para revisar ou imprimir a ficha correspondente.</p>';

    box.querySelectorAll('[data-ciclo]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        const registro = hist[Number(btn.dataset.ciclo)];
        if (!registro) return;
        if (registro.diagnostico) biotipoAtual = registro.diagnostico;
        if (registro.modalidade) $('diagModalidade').value = registro.modalidade;
        if (registro.nivel) $('diagNivel').value = registro.nivel;
        const plano = registro.planoCompleto || gerarPlano({
          biotipo: registro.biotipoKey || (registro.diagnostico && registro.diagnostico.predominante) || 'meso',
          modalidade: registro.modalidade,
          nivel: registro.nivel,
          ciclo: registro.ciclo,
          ajuste: registro.feedback || {}
        });
        renderPlano(plano);
        $('planilha').scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    });
    box.hidden = false;
  }

  $('diagWhatsapp').addEventListener('input', function () {
    this.value = mascaraWhatsApp(this.value);
  });
  function exportarJSON() {
    const dados = {};
    for (let i = 0; i < localStorage.length; i++) {
      const k = localStorage.key(i);
      if (k && k.indexOf('vis_sphura_diag_') === 0) dados[k] = JSON.parse(localStorage.getItem(k));
    }
    const nome = ($('diagNome').value.trim() || 'participante')
      .toLowerCase().replace(/\s+/g, '-');
    dispararDownload(JSON.stringify(dados, null, 2),
      'ficha-vis-sphura-' + nome + '.json', 'application/json;charset=utf-8');
    mostrarStatus('Cópia de segurança salva no seu dispositivo.', false);
  }

  function carregarUltimoCiclo() {
    if (!biotipoAtual) {
      $('diagErro').textContent = 'Calcule o biotipo antes de abrir sua ficha salva.';
      return;
    }
    const hist = carregarHistorico(chaveAtual());
    if (!hist.length) {
      $('diagErro').textContent = 'Nenhuma ficha salva para este nome e WhatsApp neste navegador.';
      return;
    }
    const ultimo = hist[hist.length - 1];
    const d = lerFormulario();
    if (ultimo.diagnostico) biotipoAtual = ultimo.diagnostico;
    if (ultimo.modalidade) $('diagModalidade').value = ultimo.modalidade;
    if (ultimo.nivel) $('diagNivel').value = ultimo.nivel;
    renderPlano(ultimo.planoCompleto || gerarPlano({
      biotipo: ultimo.biotipoKey || (ultimo.diagnostico && ultimo.diagnostico.predominante) || 'meso',
      modalidade: ultimo.modalidade || d.modalidade,
      nivel: ultimo.nivel || d.nivel,
      ciclo: ultimo.ciclo,
      ajuste: ultimo.feedback || {}
    }));
    mostrarHistorico();
    $('planilha').scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  function salvarPdf() {
    const tituloOriginal = document.title;
    const nome = ($('diagNome').value.trim() || 'Participante').replace(/\s+/g, '-');
    document.title = 'Ficha-VIS-SPHURA-' + nome;
    window.print();
    setTimeout(function () { document.title = tituloOriginal; }, 500);
  }

  $('btnBuscarHistorico').addEventListener('click', carregarUltimoCiclo);

  $('btnCalcular').addEventListener('click', function () {
    const d = lerFormulario();
    const erros = validar(d);
    $('diagErro').textContent = erros.length ? 'Revise: ' + erros.join(', ') + '.' : '';
    if (erros.length) return;
    biotipoAtual = calcularBiotipo(d);
    renderResultado(biotipoAtual);
    renderPlano(gerarPlano({
      biotipo: biotipoAtual.predominante, modalidade: d.modalidade,
      nivel: d.nivel, ciclo: 1, ajuste: {}
    }));
    $('planilha').scrollIntoView({ behavior: 'smooth', block: 'start' });
  });

  $('btnProximoCiclo').addEventListener('click', function () {
    if (!biotipoAtual) { $('diagErro').textContent = 'Calcule o biotipo antes de gerar o próximo ciclo.'; return; }
    const d = lerFormulario();
    const hist = carregarHistorico(chaveAtual());
    const ciclo = (hist.length ? hist[hist.length - 1].ciclo : (planoAtual ? planoAtual.ciclo : 1)) + 1;
    renderPlano(gerarPlano({
      biotipo: biotipoAtual.predominante, modalidade: d.modalidade,
      nivel: d.nivel, ciclo: ciclo, ajuste: feedbackAtual()
    }));
    $('planilha').scrollIntoView({ behavior: 'smooth', block: 'start' });
  });

  $('btnSalvarCiclo').addEventListener('click', function () {
    if (!planoAtual) { $('diagErro').textContent = 'Gere um plano antes de salvar.'; return; }
    const chave = chaveAtual();
    const hist = carregarHistorico(chave);
    hist.push({
      ciclo: planoAtual.ciclo, criadoEm: planoAtual.criadoEm,
      modalidade: planoAtual.modalidade, modalidadeTitulo: planoAtual.modalidadeTitulo,
      biotipo: NOMES_BIOTIPO[planoAtual.biotipo], biotipoKey: planoAtual.biotipo,
      nivel: planoAtual.nivel, feedback: feedbackAtual(),
      diagnostico: biotipoAtual, planoCompleto: planoAtual,
      whatsapp: $('diagWhatsapp').value.trim()
    });
    salvarHistorico(chave, hist);
    $('diagErro').textContent = '';
    mostrarHistorico();
    $('btnSalvarCiclo').textContent = 'Ciclo salvo ✓';
    setTimeout(function () { $('btnSalvarCiclo').textContent = 'Salvar ciclo no histórico'; }, 2500);
  });

  $('btnLimpar').addEventListener('click', function () {
    ['diagNome', 'diagWhatsapp', 'diagIdade', 'diagAltura', 'diagPeso', 'diagPunho',
     'diagCintura', 'diagRegiao'].forEach(function (id) { $(id).value = ''; });
    document.querySelectorAll('input[name="q1"], input[name="q2"], input[name="q3"]').forEach(function (r) {
      r.checked = false;
    });
    ['resultado', 'feedback', 'planilha', 'diagHistorico'].forEach(function (id) { $(id).hidden = true; });
    $('diagErro').textContent = '';
    planoAtual = null;
    biotipoAtual = null;
  });

  $('btnNovoCiclo').addEventListener('click', function () {
    ['resultado', 'feedback', 'planilha'].forEach(function (id) { $(id).hidden = true; });
    planoAtual = null;
  });

  $('btnSalvarBackup').addEventListener('click', exportarJSON);
  $('btnSalvarPdf').addEventListener('click', salvarPdf);
  $('btnExportarCSV').addEventListener('click', exportarCSV);

  let confirmandoApagar = false;
  $('btnApagarMemoria').addEventListener('click', function () {
    if (!confirmandoApagar) {
      confirmandoApagar = true;
      this.textContent = 'Confirmar exclusão?';
      this.classList.add('diag-confirmar');
      return;
    }
    confirmandoApagar = false;
    this.textContent = '\uD83D\uDDD1 Apagar memória';
    this.classList.remove('diag-confirmar');
    limparHistorico();
  });

  $('fileImportar').addEventListener('change', function (e) {
    const arquivo = e.target.files && e.target.files[0];
    if (!arquivo) return;
    const leitor = new FileReader();
    leitor.onload = function () {
      try {
        const dados = JSON.parse(leitor.result);
        const resultado = validarImportacao(dados);
        if (!resultado.ok) { mostrarStatus(resultado.erro, true); return; }
        const normalizados = resultado.ciclos.map(function (h) {
          return {
            ciclo: h.ciclo || 1,
            criadoEm: h.criadoEm || h.criado_em || new Date().toLocaleString('pt-BR'),
            modalidade: h.modalidade || 'musculacao',
            modalidadeTitulo: h.modalidadeTitulo || (REPERTORIO[h.modalidade] || {}).titulo || 'Treino',
            biotipo: h.biotipo || 'Mesomorfo',
            biotipoKey: h.biotipoKey || null,
            nivel: h.nivel || 'iniciante',
            feedback: h.feedback || h.ajuste || {},
            diagnostico: h.diagnostico || null,
            planoCompleto: h.planoCompleto || h.plano || null,
            whatsapp: h.whatsapp || somenteDigitos($('diagWhatsapp').value)
          };
        });
        const chave = chaveAtual();
        const merge = carregarHistorico(chave).concat(normalizados)
          .sort(function (a, b) { return a.ciclo - b.ciclo; });
        salvarHistorico(chave, merge);
        mostrarStatus(normalizados.length + ' ciclo(s) restaurado(s) com sucesso.', false);
        mostrarHistorico();
      } catch (err) {
        mostrarStatus('Não foi possível ler o arquivo JSON. Verifique se ele está íntegro.', true);
      }
    };
    leitor.readAsText(arquivo);
  });

})();
