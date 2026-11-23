// Gera apresentacao/Palpite-Apresentacao.pptx
// Uso: NODE_PATH=<pasta com node_modules> node apresentacao/src/build.js
// Requer: pptxgenjs, react, react-dom, react-icons, sharp. Rode antes diagramas.py.
const path = require("path");
const pptxgen = require("pptxgenjs");
const React = require("react");
const { renderToStaticMarkup } = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");

const ROOT = path.resolve(__dirname, "..");
const IMG = (f) => path.join(ROOT, "img", f);
const OUT = path.join(ROOT, "Palpite-Apresentacao.pptx");
const SKILL = process.env.PPTX_SKILL; // pasta da skill pptx (para apply_theme.js), opcional

const THEME = {
  name: "Palpite",
  headFontFace: "Arial",
  bodyFontFace: "Arial",
  colors: {
    dk1: "1D2A24", lt1: "FFFFFF", dk2: "1F5C3F", lt2: "E6F0E9",
    accent1: "1F5C3F", accent2: "E8772E", accent3: "5B6B63", accent4: "8FBF9F",
    accent5: "2E7D4F", accent6: "C9DCCF", hlink: "1F5C3F", folHlink: "5B6B63",
  },
};
const HEX = THEME.colors;

async function icon(Comp, color) {
  const svg = renderToStaticMarkup(React.createElement(Comp, { size: 256, color: "#" + color }));
  const buf = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9"; // 10 x 5.625 in
  pres.title = "Palpite - Visão e Escopo";
  pres.author = "Grupo Palpite - Engenharia de Requisitos PUCRS";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  const C = pres.SchemeColor;

  pres.defineSlideMaster({
    title: "TITULO",
    background: { color: C.text2 },
    objects: [],
  });
  pres.defineSlideMaster({
    title: "CONTEUDO",
    background: { color: C.background1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.22, w: 8.4, h: 0.62,
        fontSize: 30, bold: true, color: C.text2, valign: "middle", align: "left", margin: 0 }, text: "" } },
    ],
    slideNumber: { x: 9.0, y: 0.32, w: 0.5, h: 0.4, fontSize: 11, color: C.accent3, align: "right" },
  });

  const icons = {
    mic: await icon(fa.FaMicrophone, HEX.dk2),
    report: await icon(fa.FaClipboardList, HEX.dk2),
    check: await icon(fa.FaUserCheck, HEX.dk2),
    yes: await icon(fa.FaCheck, "FFFFFF"),
    no: await icon(fa.FaTimes, "FFFFFF"),
  };

  // ---------- Slide 1: título, problema e visão ----------
  pres.addSection({ title: "Abertura" });
  let s = pres.addSlide({ masterName: "TITULO", sectionTitle: "Abertura" });
  s.addText("Palpite", { x: 0.6, y: 0.45, w: 5.6, h: 0.9, fontSize: 54, bold: true, color: C.background1,
    fontFace: THEME.headFontFace, margin: 0, isTextBox: true, objectName: "Titulo" });
  s.addText("Orientação nutricional acessível para corredores de rua", { x: 0.6, y: 1.35, w: 6.0, h: 0.45,
    fontSize: 17, color: C.accent6, margin: 0, isTextBox: true, objectName: "Subtitulo" });
  const blocks = [
    ["PROBLEMA", "Corredores de assessorias treinam sem orientação alimentar: não conhecem os nutrientes do que já compram, e dietas com nutricionista são caras e fora da rotina.", 2.05],
    ["VISÃO", "Um app ligado a um portal web que transforma compras e relatos por voz em relatórios semanais pelo Guia Alimentar Brasileiro, validados por nutricionista e vendidos às assessorias (CNPJ).", 3.3],
  ];
  for (const [label, body, y] of blocks) {
    s.addText(label, { x: 0.6, y, w: 5.6, h: 0.3, fontSize: 12, bold: true, color: C.accent2, charSpacing: 2,
      margin: 0, isTextBox: true, objectName: "Rotulo " + label });
    s.addText(body, { x: 0.6, y: y + 0.32, w: 5.8, h: 0.85, fontSize: 14, color: C.background1, margin: 0,
      valign: "top", isTextBox: true, objectName: "Texto " + label });
  }
  s.addText("Bernardo Behar · Bruno Flores · Eduardo Lopes · Gustavo Fernandes · Joaquim Behar · Vinicius Faraco\nEngenharia de Requisitos · Turma 310 · Prof. Azriel · PUCRS 2026/2",
    { x: 0.6, y: 4.75, w: 8.8, h: 0.55, fontSize: 10, color: C.accent6, margin: 0, isTextBox: true, objectName: "Grupo" });
  const pillars = [[icons.mic, "Registro alimentar por voz"], [icons.report, "Relatório semanal pelo Guia Alimentar"], [icons.check, "Validado por nutricionista"]];
  pillars.forEach(([img, label], i) => {
    const y = 0.6 + i * 1.3;
    s.addShape(pres.shapes.OVAL, { x: 6.9, y, w: 0.85, h: 0.85, fill: { color: C.background2 }, line: { type: "none" }, objectName: "Circulo " + (i + 1) });
    s.addImage({ data: img, x: 7.1, y: y + 0.2, w: 0.45, h: 0.45, altText: label, objectName: "Icone " + (i + 1) });
    s.addText(label, { x: 7.95, y, w: 1.65, h: 0.85, fontSize: 12, bold: true, color: C.background1, valign: "middle",
      margin: 0, isTextBox: true, objectName: "Pilar " + (i + 1) });
  });
  s.addNotes(
    "Abertura (cerca de 1 min). O Palpite nasceu da pesquisa de mestrado da cliente Belkis, engenheira de alimentos, sobre como o perfil de compra de alimentos afeta a saúde. " +
    "Problema: muitos corredores de rua ligados a assessorias treinam sem alimentação adequada, não por falta de dinheiro, mas por não saberem o que os alimentos que já compram oferecem; e listas de nutricionista costumam ser caras e fora da rotina. " +
    "Visão: um app mobile para o corredor e um portal web para nutricionista e assessoria. O corredor relata por voz o que comeu, em medidas caseiras; o sistema cruza isso com a lista de compras e o Guia Alimentar Brasileiro e gera um relatório semanal, que a nutricionista revisa e valida antes de chegar ao aluno. " +
    "O modelo é B2B por assinatura: quem paga é a assessoria (CNPJ), que vincula seus alunos (CPF).");

  // ---------- Slides de diagrama ----------
  pres.addSection({ title: "Diagramas" });
  const diagram = (title, file, ratio, caption, notes, alt) => {
    const sl = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Diagramas" });
    sl.addText(title, { placeholder: "title" });
    const maxW = 9.0, maxH = caption ? 4.2 : 4.45;
    let w = maxW, h = w / ratio;
    if (h > maxH) { h = maxH; w = h * ratio; }
    sl.addImage({ path: IMG(file), x: (10 - w) / 2, y: 0.98, w, h, altText: alt, objectName: "Diagrama" });
    if (caption) sl.addText(caption, { x: 0.5, y: 5.2, w: 9.0, h: 0.28, fontSize: 11, italic: true, color: C.accent3,
      margin: 0, isTextBox: true, objectName: "Legenda" });
    sl.addNotes(notes);
  };
  diagram("Background: o que a cliente trouxe", "background-mapa-mental.png", 3320 / 1520,
    "Mapa mental da seção 1.1: entrevista com a cliente Belkis + sessão de Party Mode (BMAD)",
    "Background (cerca de 1 min). Este mapa mental resume a entrevista com a cliente e a sessão de Party Mode do BMAD. " +
    "À esquerda, o núcleo do negócio: objetivos (alinhar treino e nutrição, foco em baixa renda, sem mudar a rotina), stakeholders (corredor no app; nutricionista e assessoria no portal; a cliente; CFN e ANPD como reguladores), as funcionalidades e as regras de domínio, com destaque para o balizador quantidade × compra e para a validação obrigatória da nutricionista. " +
    "À direita, as restrições: não é white-label, LGPD e ética do CFN; as integrações (só a API de voz entra no MVP). " +
    "Em laranja, o que ainda precisamos validar com a cliente: quem custeia a nutricionista, como entra o dado de treino sem Strava e se alergias entram no cadastro.",
    "Mapa mental do Palpite com sete ramos: objetivos, stakeholders, funcionalidades, domínio e regras, restrições, integrações e dúvidas a validar");
  diagram("Casos de uso: 10 ações, 4 atores", "casos-de-uso.png", 3320 / 1600, null,
    "Casos de uso (cerca de 1,5 min). Refizemos o diagrama com uma ação por caso de uso, por isso são 10. " +
    "A assessoria (CNPJ) vincula alunos (UC01) e inativa vínculos (UC02): é o controle de acesso do modelo B2B. " +
    "O corredor (CPF) cadastra o perfil (UC03) e a lista de compras (UC04), registra refeições por voz (UC05), que dependem do serviço externo de transcrição, informa o treino da semana (UC06) e consulta o relatório validado (UC10). " +
    "A nutricionista revisa o relatório semanal gerado pelo sistema (UC07), pode editar as metas semanais (UC08, que estende a revisão, porque só acontece quando ela precisa ajustar algo) e valida o relatório (UC09); só depois disso o corredor o recebe.",
    "Diagrama UML de casos de uso do Palpite: Assessoria liga-se a UC01 e UC02; Corredor a UC03, UC04, UC05, UC06 e UC10; Nutricionista a UC07, UC08 e UC09; UC08 estende UC07; UC05 usa o serviço externo de transcrição de voz");
  diagram("Contexto de trabalho: fluxos do Palpite", "contexto-de-trabalho.png", 3320 / 1520,
    "Origem do dado de treino ainda em validação com a cliente (PV02)",
    "Contexto de trabalho (cerca de 1 min). Aqui o Palpite é uma caixa preta e mostramos só o que troca com quem está fora dele. " +
    "A assessoria envia os CPFs dos alunos e recebe o status do vínculo. O corredor envia perfil, compras e áudio e recebe o relatório validado. " +
    "O Palpite manda o relatório preliminar para a nutricionista e recebe de volta a edição e a validação. O serviço de transcrição recebe o áudio e devolve o texto. " +
    "Ponto em aberto: de onde vem o dado de treino (o próprio corredor ou a assessoria) ainda será validado com a cliente, a pendência PV02.",
    "Diagrama de contexto: Assessoria, Corredor, Nutricionista e Serviço de transcrição trocam fluxos de entrada e saída com o Palpite");

  // ---------- Slide 5: escopo e próximos passos ----------
  pres.addSection({ title: "Fechamento" });
  s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Fechamento" });
  s.addText("Escopo do MVP e próximos passos", { placeholder: "title" });
  const cols = [
    ["O MVP é", icons.yes, C.accent1, ["App (corredor) + Portal Web", "Assinatura B2B: CNPJ vincula CPFs", "Registro alimentar por voz", "Relatório validado pela nutricionista"]],
    ["O MVP não é", icons.no, C.accent2, ["White-label", "App B2C aberto ao público", "Integração com Strava ou Maps", "Exames ou pesagem de alimentos"]],
  ];
  cols.forEach(([head, img, color, items], i) => {
    const x = 0.5 + i * 2.8;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.0, w: 2.6, h: 2.55, rectRadius: 0.12, fill: { color: C.background2 },
      line: { type: "none" }, objectName: "Cartao " + head });
    s.addShape(pres.shapes.OVAL, { x: x + 0.2, y: 1.15, w: 0.42, h: 0.42, fill: { color }, line: { type: "none" }, objectName: "Circulo " + head });
    s.addImage({ data: img, x: x + 0.3, y: 1.25, w: 0.22, h: 0.22, altText: head, objectName: "Icone " + head });
    s.addText(head, { x: x + 0.75, y: 1.15, w: 1.75, h: 0.42, fontSize: 18, bold: true, color: C.text2, valign: "middle",
      margin: 0, isTextBox: true, objectName: "Titulo " + head });
    s.addText(items.map((t, k) => ({ text: t, options: { breakLine: k < items.length - 1 } })),
      { x: x + 0.15, y: 1.7, w: 2.35, h: 1.95, fontSize: 13, color: C.text1, valign: "top", paraSpaceAfter: 9,
        margin: 0, isTextBox: true, objectName: "Itens " + head });
  });
  s.addText("PRÓXIMOS PASSOS · T2", { x: 0.5, y: 3.8, w: 5.4, h: 0.28, fontSize: 12, bold: true, color: C.accent2,
    charSpacing: 2, margin: 0, isTextBox: true, objectName: "Rotulo passos" });
  const steps = ["SRS", "User Stories e critérios de aceitação", "BDD + mockups\n(5 US)", "Protótipo funcional (HTML)"];
  steps.forEach((t, i) => {
    const x = 0.5 + i * 1.37;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 4.15, w: 1.27, h: 0.95, rectRadius: 0.1, fill: { color: C.text2 },
      line: { type: "none" }, objectName: "Passo " + (i + 1) });
    s.addText([{ text: String(i + 1), options: { fontSize: 16, bold: true, color: C.accent2, breakLine: true } },
      { text: t, options: { fontSize: 11, bold: true, color: C.background1 } }],
      { x: x + 0.1, y: 4.21, w: 1.07, h: 0.83, valign: "top", margin: 0, isTextBox: true, objectName: "Texto passo " + (i + 1) });
  });
  // prévias dos mockups do T2
  s.addImage({ path: IMG("mockup-01-vincular-aluno.png"), x: 6.25, y: 1.0, w: 3.25, h: 3.25 / 1.6,
    altText: "Mockup do Portal Web: tela Alunos vinculados da assessoria", objectName: "Mockup portal" });
  s.addImage({ path: IMG("mockup-02-lista-compras.png"), x: 6.25, y: 3.2, w: 2.05 * 0.55, h: 2.05,
    altText: "Mockup do app: tela Lista de compras", objectName: "Mockup app" });
  s.addText("Prévia dos mockups do T2: Portal da assessoria (UC01) e lista de compras no app (UC04)",
    { x: 7.5, y: 3.95, w: 2.0, h: 1.3, fontSize: 11, italic: true, color: C.accent3, valign: "bottom", margin: 0,
      isTextBox: true, objectName: "Legenda mockups" });
  s.addNotes(
    "Escopo e próximos passos (cerca de 1 min). O MVP é: app para o corredor e portal web para nutricionista e assessoria, vendido por assinatura B2B em que o CNPJ vincula os CPFs, com registro alimentar por voz e relatório semanal sempre validado pela nutricionista. " +
    "O MVP não é: white-label (a cliente corrigiu isso na entrevista), app aberto ao público sem assessoria, integração com Strava ou Google Maps, nem estrutura para exames médicos; também não exige pesar alimentos. " +
    "Próximos passos, no T2: escrever o SRS, as user stories com critérios de aceitação, os cenários BDD e mockups das 5 user stories principais, e um protótipo funcional em HTML, que substitui o Figma e roda no navegador; os mockups finais serão capturas de tela desse protótipo. " +
    "À direita, uma prévia dos primeiros mockups: a tela do portal em que a assessoria vincula alunos e a lista de compras no app. Obrigado, ficamos à disposição para perguntas.");

  await pres.writeFile({ fileName: OUT });
  if (SKILL) {
    const { applyTheme } = require(path.join(SKILL, "scripts", "apply_theme.js"));
    await applyTheme(OUT, THEME);
  }
  console.log("ok", OUT);
})();
