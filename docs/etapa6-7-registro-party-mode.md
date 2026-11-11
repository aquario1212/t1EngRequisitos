# Etapas 6 e 7 – Registro Completo da Sessão de Party Mode e Encerramento

Este documento registra na íntegra a sessão de elicitação conduzida pelo grupo no **BMAD Method (`bmad-party-mode`)**, atendendo às **Seções 6, 7, 10.3, 10.4 e 10.5** do T1 de Engenharia de Requisitos.

---

## 1. Identificação da Sessão
- **Grupo / Sala no BMAD:** `palpite-elicitacao` (*Sessão de Elicitação - Projeto Palpite*)
- **Agentes BMAD Participantes:** 📊 Mary (*Business Analyst*), 📋 John (*Product Manager*), 🎨 Sally (*UX Designer*), 🏗️ Winston (*System Architect*)
- **Personas (Stakeholders Simulados):** 🥗 Belkis (*Cliente / Idealizadora*), 🩺 Dra. Camila (*Nutricionista Validadora*), 🏃‍♂️ Carlos (*Corredor de Rua*), 🎽 Rodrigo (*Dono de Assessoria de Corrida - CNPJ*)

---

## 2. Histórico Completo das Rodadas e Intervenções do Grupo

### Abertura da Sala
- 🥗 **Belkis:** Apresentou a visão do **Palpite** para ajudar corredores de rua a se alimentarem melhor com base no **Guia Alimentar para a População Brasileira**, respeitando a rotina e o orçamento do aluno, vendido por assinatura B2B para assessorias de corrida (CNPJ vinculado a CPFs) e com validação de relatórios semanais por nutricionista em Portal Web.
- 🏃‍♂️ **Carlos:** Destacou que faz compras em atacarejo, tem orçamento restrito e quer apenas enviar áudio (*speech-to-text*) dizendo o que comeu em medidas caseiras sem pesar alimentos.
- 🩺 **Dra. Camila:** Questionou a precisão de medidas caseiras faladas por áudio para assinar com seu CRN e perguntou como saberá o gasto calórico sem integração com o Strava no MVP.
- 🎽 **Rodrigo:** Questionou quem custeia a nutricionista validadora e como funcionará o controle de CPFs vinculados ao CNPJ da assessoria.

---

### Rodada 1 – Regras de Negócio B2B (CNPJ ↔ CPF), Papel da Nutricionista e Dados de Treino

> **🗣️ Intervenção de Vinicius Faraco (Engenheiro de Requisitos – Grupo):**
> *"Na entrevista com a Belkis, ficou definido que o app não é white-label, mas restringe o acesso vinculando o CPF do aluno ao CNPJ da assessoria, e que todo relatório semanal precisa ser validado por uma nutricionista no Portal Web. Queremos confrontar a visão do Rodrigo (Assessoria), da Dra. Camila (Nutri) e da Mary (Analista): 1) Essa nutricionista pertence à assessoria ou ao Palpite? 2) O que acontece com o histórico do aluno (CPF) se ele sair da assessoria ou ficar inadimplente? 3) Sem integração com o Strava no MVP, como exatamente o dado de treino/gasto calórico entra no sistema?"*

- 🎽 **Rodrigo:** Afirmou que assessorias de corrida geralmente não possuem nutricionista na folha de pagamento; logo, espera que o Palpite forneça a validação nutricional na assinatura ou permita cadastrar parceiros. Exigiu funcionalidade no Portal CNPJ para ativar/inativar imediatamente CPFs de alunos inadimplentes ou desligados.
- 🥗 **Belkis:** Esclareceu que a proposta B2B visa entregar a solução completa à assessoria, mas reconheceu que o modelo exato de alocação da nutricionista (equipe interna do Palpite vs. nutricionista da assessoria) não foi detalhado na entrevista inicial.
- 📊 **Mary:** Separou **Fato da Entrevista** (vínculo CNPJ-CPF e validação no Portal Web pela nutricionista) de **Hipótese/Pendência de Validação** (quem custeia/aloca a nutricionista). Pontuou que, pela LGPD, o histórico pertence ao CPF (titular) mesmo quando desvinculado de um CNPJ.
- 🏃‍♂️ **Carlos & 🩺 Dra. Camila & 📋 John:** Debateram como suprir a ausência do Strava no MVP, definindo como alternativa simples o registro da frequência/volume semanal de treino pelo aluno no check-in semanal ou classificação de faixa de treino pelo treinador no Portal.

---

### Rodada 2 – Usabilidade, Entrada por Voz (*Speech-to-Text*) e o Desafio da Imprecisão

> **🗣️ Intervenção de Gustavo Fernandes (Engenheiro de Requisitos – Grupo):**
> *"Carlos quer mandar áudio dizendo 'comi duas escumadeiras de arroz e corri 8km' sem pesar comida, mas a Dra. Camila apontou o risco técnico de validar medidas imprecisas. Perguntamos para Sally (UX), Winston (Arquiteto), Belkis e Dra. Camila: como desenhamos esse fluxo de entrada (lista de compras + relato por voz) para que continue simples para o Carlos, mas dê dados suficientes baseados no Guia Alimentar Brasileiro para a nutricionista validar sem levar meia hora por aluno?"*

- 🥗 **Belkis:** Relembrou o ponto-chave da entrevista: o **balizador é Quantidade × Compra de Alimentos** na semana/mês, cruzado com o Guia Alimentar Brasileiro.
- 🩺 **Dra. Camila:** Concordou que cruzar a **Lista de Compras** (teto real de estoque/hábito) com uma **Tabela Padronizada de Medidas Caseiras** reduz drasticamente a margem de erro, desde que no Portal Web ela receba os dados já transcritos e consolidados em tabela, sem precisar ouvir áudios.
- 🎨 **Sally:** Propôs um fluxo de **confirmação rápida pós-áudio** no app do corredor (cartões visuais com alimento e medida caseira estimada para confirmar com 1 toque) e uma tela de **Relatório Semanal Pré-Calculado** no Portal Web da nutricionista.
- 🏗️ **Winston:** Estruturou o pipeline técnico: *Speech-to-Text* → Mapeamento para Tabela de Medidas Caseiras e Guia Alimentar Brasileiro → Cruzamento com Lista de Compras + Perfil/Treino → Geração do relatório preliminar → Edição/Validação com registro de CRN.

---

### Rodada 3 – Casos de Exceção e Fluxos Alternativos

> **🗣️ Intervenção de Eduardo Lopes (Engenheiro de Requisitos – Grupo):**
> *"Queremos explorar as exceções desse fluxo: 1) E se o áudio do Carlos estiver com ruído ou mencionar um alimento regional/prato pronto que não consta diretamente na base do Guia Alimentar Brasileiro? 2) E se a Dra. Camila identificar uma restrição grave (ex.: alergia, diabetes, hipertensão ou déficit calórico perigoso) e reprovar o relatório gerado pela API? 3) O que acontece se o Carlos esquecer de registrar refeições na semana ou se a nutricionista atrasar a validação semanal?"*

- 🏗️ **Winston:** Definiu a exceção **E1 (Falha no áudio ou prato não catalogado)**: baixa confiança na transcrição solicita regravação ou edição rápida; pratos compostos/regionais são aproximados pela categoria do Guia Alimentar (`in natura`, processado, ultraprocessado) com flag `[Item Aproximado]` para a nutricionista.
- 🩺 **Dra. Camila:** Apontou uma **lacuna crítica da entrevista**: o cadastro inicial listado na entrevista não mencionava **alergias, intolerâncias ou patologias**. Exigiu poder editar/reprovar recomendações da API e emitir **Alerta Clínico/Nutricional**.
- 🎽 **Rodrigo & 🏃‍♂️ Carlos & 📋 John:** Definiram a exceção **E2 (Baixa amostragem na semana)**: se o corredor registrar poucos dias na semana, o relatório semanal se apoia prioritariamente na Lista de Compras e sinaliza "Baixa Amostragem Diária" à nutricionista. E na exceção **E3 (Atraso da nutricionista)**: nenhum relatório é liberado ao aluno sem validação profissional; permanece em status `Aguardando Validação` com alerta de SLA após 48h.

---

### Rodada 4 – Requisitos Não Funcionais (LGPD, Segurança, Desempenho e Conformidade CFN)

> **🗣️ Intervenção de Bruno Flores (Engenheiro de Requisitos – Grupo):**
> *"Winston (Arquiteto) e Mary (Analista): estamos lidando com dados pessoais (CPF, data de nascimento), hábitos de consumo/orçamento (lista de compras e local de compra) e dados sensíveis de saúde (peso, altura, alimentação). Quais são os Requisitos Não Funcionais essenciais para o MVP em termos de LGPD, segurança no isolamento entre diferentes CNPJs, usabilidade/desempenho da transcrição de voz e conformidade com o Conselho Federal de Nutricionistas (CFN)?"*

- 🏗️ **Winston:** Especificou **RNF01 (LGPD e Sigilo)** — o CNPJ contratante vê apenas vínculo e status geral, nunca o detalhe clínico/orçamentário íntimo do aluno; **RNF02 (Isolamento Multi-Tenant RBAC)** entre diferentes CNPJs; e **RNF03 (Desempenho)** — transcrição de voz e identificação de medidas em até 5 segundos.
- 🎨 **Sally:** Especificou **RNF04 (Usabilidade)** — até 3 toques para registrar refeição por voz no app e até 5 minutos por aluno para revisão semanal no Portal Web.
- 🩺 **Dra. Camila:** Especificou **RNF05 (Conformidade CFN)** — proibição de liberação automática sem validação humana e identificação obrigatória do nome/CRN da nutricionista validadora em cada relatório.

---

### Rodada 5 – Verificação Final e Encerramento da Sessão (Etapa 7 do PDF)

> **🗣️ Intervenção de Bernardo Behar e Joaquim Behar (Engenheiros de Requisitos – Grupo):**
> *"Antes de encerrarmos a sessão de elicitação, queremos fazer a verificação final com todos os participantes: 1) Quais informações discutidas aqui foram apenas hipóteses/suposições da mesa e precisam ser validadas com a cliente Belkis na vida real? 2) Ficou alguma dúvida em aberto, conflito não resolvido ou exceção importante que não exploramos?"*

- 📊 **Mary (Business Analyst):** Consolidou a matriz de rastreabilidade separando o que veio da entrevista real da Belkis do que foi construído na sessão e o que permanece como pendência de validação.
- 📋 **John (Product Manager):** Confirmou que o escopo do MVP está fechado e coerente, mantendo fora do escopo Strava, Google Maps, exames metabólicos e customização white-label.
- 🩺 **Dra. Camila, 🏃‍♂️ Carlos e 🎽 Rodrigo:** Confirmaram que seus conflitos principais foram endereçados ou transformados em pendências explícitas para decisão de negócio da cliente.

---

## 3. Quadro Consolidado de Encerramento (Pendências, Hipóteses e Conflitos)

| ID | Tipo | Descrição da Questão / Pendência | Origem | Status após o Party Mode |
| :--- | :--- | :--- | :--- | :--- |
| **PV01** | **Pendência de Negócio (Conflito CNPJ x Custo)** | Quem fornece e remunera a nutricionista validadora? Ela faz parte da equipe do *Palpite* (inclusa na assinatura B2B) ou é contratada/cadastrada pela Assessoria de Corrida (CNPJ)? | Surgida no Party Mode (Rodrigo vs. Belkis) | **Pendente de validação com a cliente** |
| **PV02** | **Pendência Funcional (Lacuna do MVP sem Strava)** | Como o gasto calórico / volume de treino semanal será informado no MVP (já que a integração com Strava ficou fora do escopo): pelo corredor no app ou pelo treinador no Portal CNPJ? | Confronto Entrevista x Party Mode | **Hipótese adotada no MVP:** Informado pelo corredor no check-in semanal (a validar com a cliente) |
| **PV03** | **Lacuna Crítica de Saúde / Segurança** | O cadastro inicial descrito na entrevista (*altura, peso, nascimento, gênero, objetivo, onde compra, lista de compra*) não contemplava **alergias, intolerâncias alimentares e condições clínicas pré-existentes**. | Identificada pela persona Dra. Camila e pelo grupo | **Hipótese incluída como requisito essencial de segurança** (a confirmar com a cliente) |
| **PV04** | **Premissa de UX / Mitigação de Imprecisão** | Tela de confirmação visual rápida pós-áudio (*speech-to-text*) convertendo medidas caseiras para porções padronizadas antes de salvar o registro diário. | Proposta pela agente Sally (UX) | **Mantida como hipótese de design** para resolver o desafio de precisão citado pela cliente |
| **PV05** | **Pendência Comercial / Regras de Assinatura** | Qual o limite de CPFs ativos por CNPJ em cada plano de assinatura e qual o SLA máximo (ex.: 48h) para a nutricionista validar o relatório semanal? | Surgida na Rodada 1 e Rodada 3 | **Pendente de validação com a cliente** |
