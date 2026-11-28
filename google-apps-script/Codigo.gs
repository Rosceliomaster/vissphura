/**
 * VIS SPHURA — Força & Forja Diária
 * Google Apps Script — gravação automática de cadastros e aceite
 * Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861
 * A Uracan é creditada como autora do projeto/site, não como patrocinadora.
 *
 * Como usar:
 * 1) Crie uma Planilha Google.
 * 2) Aba Extensões > Apps Script, apague o conteúdo e cole este código.
 * 3) Salve, Implantar > Nova implantação > App da Web.
 *    Executar como: Eu | Quem pode acessar: Qualquer pessoa.
 * 4) Copie a URL /exec se quiser usar este endpoint como integração futura.
 *    No fluxo atual, a inscrição oficial acontece pelo Google Forms.
 * 5) Cadastros com modalidade "corrida" são gravados em Cadastros_Corrida.
 */

const SHEET_NAME = 'Cadastros_Aceite';
const SHEET_CORRIDA = 'Cadastros_Corrida';

const CABECALHO_TREINO = [
  'Data_Hora_Cadastro',
  'Nome_Completo',
  'WhatsApp',
  'Cidade_UF',
  'Nivel_Inicial',
  'Aceite_Regras',
  'Status_Grupo',
  'Origem_Projeto'
];

const CABECALHO_CORRIDA = [
  'Data_Hora_Cadastro',
  'Nome_Completo',
  'WhatsApp',
  'E-mail',
  'Nivel_Corrida',
  'App_Principal',
  'Aceite_Regras',
  'Status_Grupo',
  'Origem_Projeto'
];

function obterOuCriarAba(ss, nome, cabecalho) {
  let sheet = ss.getSheetByName(nome);
  if (!sheet) {
    sheet = ss.insertSheet(nome);
    sheet.appendRow(cabecalho);
  }
  return sheet;
}

function doPost(e) {
  try {
    const ss = SpreadsheetApp.getActiveSpreadsheet();

    // Lê dados enviados via JSON ou form-data
    let data = {};
    if (e.postData && e.postData.contents) {
      try {
        data = JSON.parse(e.postData.contents);
      } catch (err) {
        data = e.parameter || {};
      }
    } else {
      data = e.parameter || {};
    }

    // A frente de corrida grava em aba própria, sem misturar com o treino diário.
    const modalidade = String(data.modalidade || '').toLowerCase().trim();
    const ehCorrida = modalidade === 'corrida';
    const sheet = ehCorrida
      ? obterOuCriarAba(ss, SHEET_CORRIDA, CABECALHO_CORRIDA)
      : obterOuCriarAba(ss, SHEET_NAME, CABECALHO_TREINO);

    const nomeCompleto = String(data.nome_completo || data.nome || '').trim();
    const whatsapp = String(data.whatsapp || '').trim();
    const cidadeUf = String(data.cidade_uf || data.cidade || '').trim();
    const nivelInicial = String(data.nivel_inicial || data.nivel || 'Iniciante').trim();
    const email = String(data.email || '').trim();
    const nivelCorrida = String(data.nivel_corrida || 'Iniciante Caminhada/Trote').trim();
    const appPrincipal = String(data.app_principal || 'Google Fit').trim();
    const aceiteMarcado =
      data.aceite_regras === true ||
      String(data.aceite_regras || '').toLowerCase() === 'sim' ||
      String(data.aceite_regras || '').toLowerCase() === 'true' ||
      String(data.aceite_regras || '').toLowerCase() === 'on';

    if (!nomeCompleto || !whatsapp || !aceiteMarcado) {
      return ContentService
        .createTextOutput(JSON.stringify({
          ok: false,
          error: 'Nome completo, WhatsApp e aceite obrigatório das regras são exigidos.'
        }))
        .setMimeType(ContentService.MimeType.JSON);
    }

    const agora = Utilities.formatDate(
      new Date(),
      Session.getScriptTimeZone() || 'America/Sao_Paulo',
      'dd/MM/yyyy HH:mm:ss'
    );

    if (ehCorrida) {
      sheet.appendRow([
        agora,
        nomeCompleto,
        whatsapp,
        email,
        nivelCorrida,
        appPrincipal,
        'SIM',
        'Aguardando Entrada no Grupo Vis a Vis Corrida',
        'VIS SPHURA - Vis a Vis Corrida | Criação: Uracan Marketing Multimídia'
      ]);
    } else {
      sheet.appendRow([
        agora,
        nomeCompleto,
        whatsapp,
        cidadeUf,
        nivelInicial,
        'SIM',
        'Aguardando Entrada no Grupo',
        'VIS SPHURA - Força & Forja Diária | Criação: Uracan Marketing Multimídia'
      ]);
    }

    return ContentService
      .createTextOutput(JSON.stringify({
        ok: true,
        message: 'Cadastro e aceite registrados com sucesso.'
      }))
      .setMimeType(ContentService.MimeType.JSON);

  } catch (error) {
    return ContentService
      .createTextOutput(JSON.stringify({
        ok: false,
        error: error.message
      }))
      .setMimeType(ContentService.MimeType.JSON);
  }
}

function doGet() {
  return ContentService
    .createTextOutput(JSON.stringify({
      ok: true,
      projeto: 'VIS SPHURA — Força & Forja Diária',
      contato: 'Organização VIS SPHURA — 11 98002-7861',
      criacao: 'Uracan Marketing Multimídia — Fone: 11 98002-7861'
    }))
    .setMimeType(ContentService.MimeType.JSON);
}

/**
 * OPCIONAL: cria as abas de controle do ciclo e de premiação.
 * Rode uma vez pelo editor do Apps Script (função inicializarAbas).
 * A aba Cadastros_Aceite é criada automaticamente pelo doPost.
 */
function inicializarAbas() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();

  if (!ss.getSheetByName('Controle_30_Dias')) {
    const ctrl = ss.insertSheet('Controle_30_Dias');
    const cabecalho = ['Nome_Completo', 'WhatsApp'];
    for (let d = 1; d <= 30; d++) cabecalho.push('D' + String(d).padStart(2, '0'));
    cabecalho.push(
      'Total_Dias',
      'Marco_1_Dia',
      'Marco_1_Semana',
      'Marco_15_Dias',
      'Marco_1_Mes',
      'Certificado_Liberado',
      'Medalha_Eletronica',
      'Medalha_Fisica'
    );
    ctrl.appendRow(cabecalho);
    // Fórmulas de exemplo para a linha 2 (ajuste quando copiar os inscritos)
    const linha = 2;
    ctrl.getRange(linha, 33, 1, 1).setFormula('=COUNTIF(C2:AF2,"SIM")');
  }

  obterOuCriarAba(ss, SHEET_CORRIDA, CABECALHO_CORRIDA);

  if (!ss.getSheetByName('Premiacao_Certificados')) {
    const prem = ss.insertSheet('Premiacao_Certificados');
    prem.appendRow([
      'Nome_Completo',
      'WhatsApp',
      'Ciclo_Concluido',
      'Certificado_Emitido',
      'Medalha_Eletronica_Enviada',
      'Medalha_Fisica_Solicitada',
      'Status_Envio',
      'Premio'
    ]);
  }
}
