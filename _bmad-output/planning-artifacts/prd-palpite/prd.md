---
title: "Product Requirements Document (PRD) – Palpite (MVP)"
project: "Palpite"
status: "final"
created: "2026-11-11"
updated: "2026-11-11"
workflow: "bmad-prd"
language: "pt-br"
---

# Product Requirements Document (PRD) – Palpite (MVP)

## 1. Visão Geral e Propósito do Produto
O **Palpite** é uma plataforma *FoodTech* (Aplicativo Mobile + Portal Web + API de Análise Nutricional) voltada à orientação alimentar acessível, baseada no perfil de compra, orçamento e rotina do consumidor, utilizando como referencial técnico oficial o **Guia Alimentar para a População Brasileira** (Ministério da Saúde) e tabelas nacionais de composição de alimentos.

Em seu **Produto Mínimo Viável (MVP)**, o sistema opera no modelo **B2B2C por assinatura**, comercializado para **Assessorias de Corrida (CNPJ)**. Os alunos corredores (**CPF**) vinculados a uma assessoria ativa utilizam o aplicativo móvel para registrar seu perfil, sua lista de compras e suas refeições (com suporte a voz / *speech-to-text* em medidas caseiras). A API do Palpite cruza esses dados com o desgaste dos treinos e gera um **relatório e metas semanais preliminares**, os quais são obrigatoriamente revisados, editados quando necessário e validados por uma **Nutricionista** em um Portal Web antes de serem disponibilizados ao corredor.

---

## 2. Objetivos e Métricas de Sucesso do MVP
- **Objetivo de Negócio:** Viabilizar a contratação por assinatura B2B por assessorias de corrida de rua, oferecendo acompanhamento nutricional acessível e integrado à rotina dos alunos.
- **Objetivo do Usuário (Corredor):** Melhorar a alimentação e o rendimento esportivo aproveitando os alimentos que já compra em sua rotina e dentro do seu orçamento, sem necessidade de pesar alimentos.
- **Objetivo Técnico/Profissional (Nutricionista):** Validar relatórios semanais pré-estruturados com agilidade e respaldo ético (CFN), mitigando a imprecisão de medidas caseiras por meio do balizador de compras da semana/mês.
- **Métricas de Sucesso Sugeridas `[ASSUMPTION]`:**
  - Taxa de adesão semanal dos corredores cadastrados (meta: >= 70% de alunos ativos enviando registros semanais).
  - Tempo médio de revisão e validação do relatório semanal pela nutricionista no Portal Web (meta: <= 5 minutos por aluno).
  - Retenção mensal das assessorias contratantes (CNPJ).

---

## 3. Escopo do MVP vs. Fora de Escopo

### 3.1. Dentro do Escopo (MVP)
- Cadastro e controle de acesso restrito vinculando **CNPJ (Assessoria)** a **CPFs autorizados (Alunos)** sob a marca única *Palpite* (não *white-label*).
- Onboarding e Perfil do Corredor no App Mobile (dados antropométricos, nascimento, gênero, objetivo, local de compra, lista de compras e restrições alimentares `[ASSUMPTION]`).
- Registro alimentar simplificado com suporte a transcrição de voz (*speech-to-text*) em medidas caseiras.
- Balizamento nutricional cruzando **Quantidade × Compra de Alimentos**, consumo relatado, carga de treino semanal e **Guia Alimentar Brasileiro**.
- Geração de **Relatório Semanal e Metas Semanais Preliminares** pela API.
- **Portal Web (Nutricionista e CNPJ):** revisão, edição e validação obrigatória do relatório semanal pela nutricionista antes da liberação ao aluno; gestão de vínculo de alunos pela assessoria.

### 3.2. Fora do Escopo do MVP (Restrições Explícitas)
- Customização *white-label* (cores/marcas próprias por assessoria).
- Integração automática via API com **Strava** e **Google Maps**.
- Módulo de **exames metabólicos / laboratoriais** e prontuário médico.
- Venda avulsa aberta ao público geral (B2C direto sem vínculo com CNPJ de assessoria).

---

## 4. Jornadas de Usuário (User Journeys)

### UJ-01: Onboarding e Registro Semanal pelo Corredor (Carlos)
1. **Acesso:** Carlos (CPF previamente autorizado pelo CNPJ da sua assessoria) baixa o app *Palpite* e realiza o primeiro acesso.
2. **Cadastro de Perfil e Compras:** Informa altura, peso, data de nascimento, gênero, objetivo, onde costuma fazer compras (ex.: atacarejo/feira), sua lista de compras habitual com quantidades e eventuais alergias/restrições `[ASSUMPTION]`.
3. **Registro por Voz no Dia a Dia:** Após as refeições, Carlos toca no botão de microfone e diz o que comeu em medidas caseiras (ex.: *"duas escumadeiras de arroz, uma concha de feijão, dois ovos e uma banana"*).
4. **Confirmação Rápida `[ASSUMPTION]`:** O app transcreve o áudio e apresenta cartões visuais com os alimentos e medidas estimadas; Carlos confirma com um toque e informa no fechamento semanal seu volume de treino realizado.
5. **Recebimento do Relatório Validado:** Ao final do ciclo semanal, após validação da nutricionista, Carlos recebe no app seu relatório comparativo (o que consumiu vs. o que o Guia Brasileiro recomenda para seu perfil/treino) e metas práticas dentro do seu orçamento.

### UJ-02: Revisão, Edição e Validação no Portal Web (Dra. Camila – Nutricionista)
1. **Fila de Relatórios:** Dra. Camila acessa o Portal Web e visualiza os relatórios semanais gerados pela API com status `Aguardando Validação`.
2. **Análise Assistida:** Visualiza o perfil do aluno, a carga de treino da semana, o balizador da Lista de Compras e o comparativo com o Guia Alimentar Brasileiro (incluindo alertas para itens aproximados `[ASSUMPTION]`).
3. **Edição e Validação:** Ajusta recomendações ou metas semanais se necessário e clica em **Validar Relatório**, vinculando seu CRN e liberando a visualização no app do aluno.

### UJ-03: Gestão de Alunos Vinculados (Rodrigo – Gestor CNPJ da Assessoria)
1. **Acesso ao Portal CNPJ:** Rodrigo acessa o Portal Web com a conta da assessoria.
2. **Gestão de CPFs:** Cadastra novos CPFs de alunos matriculados ou inativa CPFs de alunos desligados/inadimplentes.
3. **Acompanhamento Geral `[ASSUMPTION]`:** Visualiza indicadores agregados de adesão da turma e eventuais alertas de atenção nutricional emitidos pela nutricionista, sem acessar dados íntimos de orçamento ou prontuário alimentar individual (protegidos pela LGPD).

---

## 5. Requisitos Funcionais (FRs)

### Módulo 1: Autenticação, Assinatura B2B e Vínculo CNPJ ↔ CPF
- **FR-01 (Controle de Acesso Vinculado):** O sistema deve permitir o login no aplicativo móvel apenas para usuários cujo CPF esteja cadastrado e com status `Ativo` sob o CNPJ de uma assessoria de corrida assinante.
- **FR-02 (Gestão de CPFs pelo CNPJ):** O Portal Web deve permitir que o administrador da assessoria (CNPJ) inclua, consulte e inative CPFs de alunos vinculados à sua assessoria.
- **FR-03 (Preservação de Histórico do CPF) `[ASSUMPTION]`:** Caso um CPF seja inativado por um CNPJ, seu acesso a novos relatórios deve ser suspenso, mas seu histórico e perfil devem permanecer preservados sob titularidade do usuário para eventual reativação ou migração de assessoria.
- **FR-04 (Checkout Self-Service de Faturamento B2B via Cartão/Pix) `[ASSUMPTION]`:** O Portal Web deve possuir um módulo financeiro automatizado com cobrança recorrente por faixa de CPFs ativos e emissão automática de nota fiscal.

### Módulo 2: Perfil do Consumidor, Compras e Treino
- **FR-05 (Cadastro de Perfil do Corredor):** O aplicativo deve coletar no cadastro inicial: nome, CPF, data de nascimento, gênero, altura, peso, objetivo nutricional/esportivo e tipo de estabelecimento onde realiza compras.
- **FR-06 (Cadastro de Alergias e Restrições Clínicas) `[ASSUMPTION]`:** O cadastro inicial do corredor deve incluir campos obrigatórios para declaração de alergias alimentares, intolerâncias (ex.: lactose, glúten) e condições clínicas conhecidas (ex.: diabetes, hipertensão).
- **FR-07 (Registro de Lista de Compras e Orçamento):** O aplicativo deve permitir que o usuário informe e atualize sua lista de compras de alimentos (itens e quantidades compradas no período) como base do seu hábito e disponibilidade financeira.
- **FR-08 (Informação de Volume/Gasto de Treino Semanal no MVP) `[ASSUMPTION]`:** Na ausência de integração com o Strava no MVP, o sistema deve permitir o registro manual simplificado da carga de treino semanal (frequência, duração/distância e percepção de esforço) para estimativa do gasto calórico semanal.

### Módulo 3: Registro Alimentar por Voz (*Speech-to-Text*) e Processamento da API
- **FR-09 (Entrada de Refeições por Voz):** O aplicativo deve disponibilizar captura de áudio com conversão *speech-to-text* para que o usuário relate os alimentos consumidos e respectivas medidas caseiras.
- **FR-10 (Confirmação Visual de Medidas Caseiras) `[ASSUMPTION]`:** Após a transcrição do áudio, o aplicativo deve exibir os alimentos e medidas caseiras identificados pela IA para confirmação rápida ou edição simples pelo usuário antes do envio à API.
- **FR-11 (Motor de Comparação com o Guia Alimentar Brasileiro):** A API deve processar os registros da semana, balizados pela quantidade declarada na Lista de Compras e pelo perfil/gasto calórico do usuário, comparando o consumo real com as diretrizes do **Guia Alimentar para a População Brasileira** e tabelas oficiais de nutrientes.
- **FR-12 (Cálculo de Índice de Pegada Ecológica e Carbono da Cesta de Compras) `[ASSUMPTION]`:** O relatório semanal deve exibir um score numérico de emissão de CO₂ equivalente para cada item da lista de compras do corredor.

### Módulo 4: Relatório Semanal e Validação pela Nutricionista (Portal Web)
- **FR-13 (Geração do Relatório Semanal Preliminar – "O Palpite"):** Ao final de cada ciclo semanal, a API deve consolidar a análise nutricional e sugerir metas semanais ajustadas à rotina e à lista de compras do aluno, salvando o documento com status `Aguardando Validação`.
- **FR-14 (Edição e Validação Obrigatória pela Nutricionista):** O Portal Web deve permitir que a nutricionista revise o relatório preliminar, edite qualquer texto, recomendação ou meta semanal e aprove o documento (`Validado`), registrando sua identificação profissional (CRN).
- **FR-15 (Liberação de Prévia Automática após 24h sem Validação) `[ASSUMPTION]`:** Caso a nutricionista não valide o relatório em até 24 horas após o fechamento da semana, o sistema deve liberar automaticamente a versão preliminar gerada pela IA para o aluno com um aviso de "Prévia não revisada".
- **FR-16 (Visualização do Relatório e Metas no App):** Após a validação da nutricionista, o aplicativo deve notificar o corredor e exibir o relatório semanal consolidado e as metas da nova semana.
- **FR-17 (Ranking Gamificado de Nutrição entre Corredores da Assessoria) `[ASSUMPTION]`:** O aplicativo deve exibir um placar semanal comparando a pontuação alimentar de todos os corredores do mesmo CNPJ para incentivar competição saudável.

---

## 6. Requisitos Não Funcionais (NFRs)

- **NFR-01 (Privacidade e Conformidade com a LGPD) `[ASSUMPTION]`:** Dados antropométricos, de saúde, alimentação e orçamento são classificados como dados pessoais sensíveis. O gestor do CNPJ tem acesso restrito ao vínculo cadastral e indicadores gerais, sendo vedado o acesso aos registros alimentares detalhados sem consentimento específico.
- **NFR-02 (Isolamento de Dados Multi-Tenant):** O sistema deve garantir isolamento lógico estrito entre diferentes CNPJs cadastrados.
- **NFR-03 (Desempenho do Speech-to-Text) `[ASSUMPTION]`:** A transcrição do áudio de refeição e extração inicial dos itens deve retornar ao usuário em até 5 segundos em condições normais de rede móvel.
- **NFR-04 (Usabilidade e Baixa Fricção):** O registro diário por voz não deve alterar a rotina do usuário, exigindo no máximo 3 interações na tela principal do aplicativo.
- **NFR-05 (Conformidade Ética / CFN):** Todo relatório disponibilizado ao usuário final deve conter a identificação da nutricionista responsável pela validação e referenciar o Guia Alimentar para a População Brasileira.
