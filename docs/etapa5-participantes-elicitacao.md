# Etapa 5 – Definição dos Participantes da Elicitação (BMAD Method)

Este documento registra a execução da **Seção 5** e a evidência exigida no **Item 10.2** do T1 de Engenharia de Requisitos.

---

## 1. Orientação Enviada ao BMAD

> *"Analise o caso apresentado e proponha os agentes e/ou personas que deveriam participar de uma sessão de elicitação de requisitos. Para cada participante, indique seu papel, interesses relacionados ao sistema e contribuição esperada. Não inicie a elicitação antes que o grupo analise a proposta."*

---

## 2. Composição Inicialmente Sugerida pela IA

### 2.1. Agentes Nativos do BMAD (Papéis do Método)
1. 📊 **Mary (`bmad-agent-analyst`)** – *Business Analyst*: Análise de regras de negócio B2B2C, vínculo CNPJ-CPF, conformidade com o Guia Alimentar Brasileiro e identificação de lacunas.
2. 📋 **John (`bmad-agent-pm`)** – *Product Manager*: Recorte do MVP (exclusão de Strava, Maps e exames metabólicos), priorização de valor e métricas de sucesso.
3. 🎨 **Sally (`bmad-agent-ux-designer`)** – *UX Designer*: Experiência de uso no app mobile (baixa fricção, *speech-to-text*, medidas caseiras) e usabilidade do Portal Web da nutricionista.
4. 🏗️ **Winston (`bmad-agent-architect`)** – *System Architect*: Requisitos não funcionais (segurança, LGPD para dados sensíveis de saúde, arquitetura multi-tenant por CNPJ/CPF e processamento de voz).
5. 💻 **Amelia (`bmad-agent-dev`)** – *Senior Software Engineer*: Implementação de código, testes automatizados e estrutura de banco de dados.

### 2.2. Personas de Stakeholders Simulados (Domínio do Problema)
1. 🥗 **Belkis (`belkis-cliente`)** – *Idealizadora / Cliente (Engenheira de Alimentos)*
2. 🩺 **Dra. Camila (`camila-nutri`)** – *Nutricionista Parceira / Validadora (Usuária do Portal Web)*
3. 🏃‍♂️ **Carlos (`carlos-corredor`)** – *Corredor de Rua / Aluno da Assessoria (Usuário Final do App)*
4. 🎽 **Rodrigo (`rodrigo-assessoria`)** – *Dono / Treinador de Assessoria de Corrida (Cliente Pagador - CNPJ)*

---

## 3. Análise Crítica e Alterações Realizadas pelo Grupo

O grupo analisou criticamente a proposta inicial e realizou três intervenções principais:

1. **Exclusão da Agente `bmad-agent-dev` (Amelia – Senior Software Engineer):**
   - **Motivo:** O papel da Amelia no método BMAD é voltado à codificação, estrutura de diretórios e disciplina *test-first (red-green-refactor)*. Manter uma desenvolvedora focada em implementação durante a elicitação de requisitos desviaria o foco do entendimento do problema para decisões prematuras de código. Os aspectos técnicos de alto nível e requisitos não funcionais já estão cobertos pelo Arquiteto de Sistemas (**Winston**).
2. **Refinamento da Persona `carlos-corredor` (Corredor de Rua com Orçamento Restrito):**
   - **Motivo:** Nas notas da entrevista, a cliente destacou tanto o público de **assessorias de corrida** quanto o **foco social / restrição orçamentária** (pessoas que não seguem dietas tradicionais porque a lista da nutricionista é cara ou fora da rotina). O grupo refinou a persona do Carlos para unir esses dois pontos: um corredor amador vinculado a uma assessoria, mas com orçamento familiar controlado (compras em atacarejo) e baixa tolerância a aplicativos burocráticos.
3. **Decisão Consciente de Não Incluir Persona de "Médico":**
   - **Motivo:** Embora o termo *"Médico"* e *"Exames metabólicos"* tenham sido citados na entrevista preliminar (linhas 79 e 85 das notas), a própria cliente definiu que **exames metabólicos não entram no MVP**. Portanto, incluir um médico na sessão geraria requisitos fora do escopo inicial; o respaldo profissional de saúde no MVP cabe exclusivamente à **Nutricionista (Dra. Camila)**.

---

## 4. Composição Final Utilizada e Incorporação ao Ambiente BMAD

Para diferenciar e incorporar formalmente os participantes no **BMAD Method v6.12.4**, o grupo utilizou o mecanismo oficial de customização (`bmad-customize`), registrando as personas e o grupo `palpite-elicitacao` no arquivo versionado [`_bmad/custom/bmad-party-mode.toml`](../_bmad/custom/bmad-party-mode.toml) e validando via script `resolve_party.py`.

### Participantes Finais da Sessão (`palpite-elicitacao`):

| Tipo | Código no BMAD | Nome | Papel |
| :--- | :--- | :--- | :--- |
| **Agente BMAD** | `bmad-agent-analyst` | 📊 **Mary** | Analista de Negócios (Regras de negócio, lacunas e domínio) |
| **Agente BMAD** | `bmad-agent-pm` | 📋 **John** | Gerente de Produto (Escopo do MVP, valor e priorização) |
| **Agente BMAD** | `bmad-agent-ux-designer` | 🎨 **Sally** | UX Designer (Jornada mobile por voz e Portal Web da Nutri) |
| **Agente BMAD** | `bmad-agent-architect` | 🏗️ **Winston** | Arquiteto de Sistemas (RNFs, LGPD, precisão de IA/voz, acesso CNPJ/CPF) |
| **Persona (Stakeholder)** | `belkis-cliente` | 🥗 **Belkis** | Idealizadora / Cliente (Visão do Palpite, Guia Alimentar e modelo B2B) |
| **Persona (Stakeholder)** | `camila-nutri` | 🩺 **Dra. Camila** | Nutricionista Validadora (Ética CFN, validação e edição de relatórios) |
| **Persona (Stakeholder)** | `carlos-corredor` | 🏃‍♂️ **Carlos** | Corredor de Rua / Aluno (Orçamento restrito, rotina corrida, uso de áudio) |
| **Persona (Stakeholder)** | `rodrigo-assessoria` | 🎽 **Rodrigo** | Dono de Assessoria de Corrida (Contratante CNPJ, gestão de alunos e treinos) |
