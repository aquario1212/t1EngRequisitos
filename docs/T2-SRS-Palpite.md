# Especificação de Requisitos de Software

**Projeto Palpite**  
**Versão:** 1.0  
**Preparado por:** Bernardo Behar, Bruno Flores, Eduardo Lopes, Gustavo Fernandes, Joaquim Behar e Vinicius Faraco  
**Curso:** Engenharia de Software  
**Disciplina:** 46506-04 Engenharia de Requisitos, Turma 310 (Prof. Azriel Majdenbaum)  
**Data:** 23/11/2026

---

## Histórico da Revisão

| Data | Versão | Descrição | Autor |
| :--- | :--- | :--- | :--- |
| 19/10/2026 | 0.1 | Entrevista com a cliente Belkis (base do T1) | Bernardo Behar, Bruno Flores, Joaquim Behar |
| 11/11/2026 | 0.5 | Documento de Visão e Escopo (T1), Party Mode e PRD no BMAD | Eduardo Lopes, Gustavo Fernandes, Vinicius Faraco |
| 23/11/2026 | 1.0 | SRS (T2): requisitos funcionais e não funcionais, User Stories, BDD, mockups e protótipo funcional | Grupo |

---

## Índice

1. Introdução
   1.1 Objetivo · 1.2 Escopo · 1.3 Definições, Acrônimos e Abreviações · 1.4 Referências · 1.5 Visão Geral
2. Descrição Geral
3. Requisitos Específicos
   3.1 Funcionalidade · 3.2 Utilidade · 3.3 Confiabilidade · 3.4 Desempenho · 3.5 Suportabilidade · 3.6 Restrições de Design · 3.7 Documentação do Usuário On-line e Ajuda · 3.8 Componentes Comprados · 3.9 Interfaces · 3.10 Requisitos de Licença · 3.11 Observações Legais · 3.12 Padrões Aplicáveis · 3.13 Segurança e Privacidade
4. User Stories com Critérios de Aceitação
5. BDD e Mockups das 5 User Stories Principais
6. Protótipo Funcional
7. Informações de Suporte (Matriz de Rastreabilidade e Pendências)

---

# 1. Introdução

## 1.1 Objetivo

Esta SRS descreve o comportamento externo do sistema **Palpite** na versão MVP: os requisitos funcionais, os requisitos não funcionais, as restrições de design e as interfaces necessárias para projetar, construir e testar o produto. O documento continua o T1 (Documento de Visão e Escopo) e transforma os casos de uso definidos lá em requisitos verificáveis, User Stories, cenários BDD e protótipos de tela.

## 1.2 Escopo

O Palpite é uma plataforma *FoodTech* B2B composta por:

- **Aplicativo Mobile**, usado pelo corredor (CPF) para cadastrar perfil e lista de compras, registrar refeições por voz, informar o treino semanal e consultar o relatório semanal validado;
- **Portal Web**, usado pela assessoria de corrida (CNPJ) para gerir o vínculo dos alunos e pela nutricionista para revisar, editar e validar os relatórios;
- **API de Análise Nutricional**, que cruza perfil, lista de compras (balizador), consumo relatado e treino com o **Guia Alimentar para a População Brasileira** e gera o relatório preliminar ("o palpite").

A SRS cobre os 10 casos de uso do MVP:

| ID | Caso de uso | Ator principal |
| :--- | :--- | :--- |
| UC01 | Vincular aluno à assessoria | Assessoria (CNPJ) |
| UC02 | Inativar vínculo do aluno | Assessoria (CNPJ) |
| UC03 | Cadastrar perfil | Corredor (CPF) |
| UC04 | Cadastrar lista de compras | Corredor (CPF) |
| UC05 | Registrar refeição por voz | Corredor (CPF) + serviço externo de transcrição |
| UC06 | Informar treino semanal | Corredor (CPF) — hipótese PV02 |
| UC07 | Revisar relatório semanal | Nutricionista |
| UC08 | Editar metas semanais | Nutricionista (estende UC07) |
| UC09 | Validar relatório semanal | Nutricionista |
| UC10 | Consultar relatório semanal | Corredor (CPF) |

**Fora do escopo do MVP:** integração com Strava e Google Maps, módulo de exames metabólicos ou laboratoriais, customização *white-label*, venda B2C sem vínculo com assessoria, módulo financeiro de cobrança automática, pegada de carbono e ranking entre alunos (descartados na análise crítica do PRD no T1).

## 1.3 Definições, Acrônimos e Abreviações

| Termo | Definição |
| :--- | :--- |
| **Assessoria** | Empresa de corrida (CNPJ) que assina o Palpite e autoriza seus alunos. |
| **Corredor / Aluno** | Pessoa física (CPF) vinculada a uma assessoria ativa; usuário do app. |
| **Nutricionista** | Profissional com registro no CRN que revisa, edita e valida os relatórios. |
| **Vínculo** | Associação entre um CPF e um CNPJ, com status *Ativo* ou *Inativo*. |
| **Lista de compras** | Itens de alimento e quantidades compradas no período; usada como balizador. |
| **Balizador** | Referência (quantidade comprada) usada para corrigir a imprecisão das medidas caseiras relatadas. |
| **Medida caseira** | Unidade informal de porção (concha, escumadeira, colher de sopa, unidade). |
| **Relatório semanal** | Documento com o comparativo do consumo da semana com o Guia Alimentar e as metas da semana seguinte. |
| **Palpite** | Versão preliminar do relatório gerada pela API, com status *Aguardando validação*. |
| **Ciclo semanal** | Período de segunda a domingo; o relatório é gerado no fechamento do ciclo. |
| **CFN / CRN** | Conselho Federal / Regional de Nutricionistas. |
| **LGPD** | Lei Geral de Proteção de Dados Pessoais (Lei nº 13.709/2018). |
| **STT** | *Speech-to-text*, serviço externo de transcrição de voz. |
| **MVP** | Produto Mínimo Viável. |
| **BDD** | *Behavior-Driven Development*; cenários escritos em Gherkin (Dado/Quando/Então). |
| **PVxx** | Ponto a validar com a cliente, herdado do T1. |

## 1.4 Referências

- Grupo Palpite. *Documento de Visão e Escopo — Projeto Palpite* (T1), v1.0, 11/11/2026 (`docs/T1-Relatorio-Final-Palpite.md`).
- Grupo Palpite. *PRD — Palpite (MVP)*, gerado com BMAD Method v6.12.4, 11/11/2026 (`_bmad-output/planning-artifacts/prd-palpite/prd.md`).
- Notas da entrevista com a cliente Belkis, 19/10/2026 (`docs/notas-entrevista-cliente.md`).
- Ministério da Saúde. *Guia Alimentar para a População Brasileira*, 2ª ed., 2014.
- NEPA/UNICAMP. *Tabela Brasileira de Composição de Alimentos (TACO)*, 4ª ed., 2011.
- Brasil. Lei nº 13.709/2018 (LGPD).
- CFN. Resolução nº 599/2018 (Código de Ética e de Conduta do Nutricionista).
- IEEE Std 830-1998 e gabarito de SRS do RUP (modelo fornecido pelo professor).

## 1.5 Visão Geral

A seção 2 descreve o contexto do produto. A seção 3 traz os requisitos funcionais (RF) e não funcionais (RNF), cada um com ID e caso de uso de origem. A seção 4 apresenta uma User Story por caso de uso, com critérios de aceitação. A seção 5 detalha as 5 User Stories principais com cenários BDD e mockups. A seção 6 descreve o protótipo funcional navegável e a seção 7, a matriz de rastreabilidade e as pendências com a cliente.

---

# 2. Descrição Geral

**Perspectiva do produto.** O Palpite é um produto novo, sob marca única (não *white-label*), hospedado em nuvem pela própria cliente. Ele depende de dois elementos externos: um serviço de transcrição de voz (STT) e a base de referência do Guia Alimentar e da tabela TACO.

**Funções do produto.**

1. Controlar o acesso ao app pelo vínculo CNPJ ↔ CPF (UC01, UC02).
2. Coletar perfil, lista de compras e treino do corredor (UC03, UC04, UC06).
3. Registrar refeições por voz em medidas caseiras (UC05).
4. Gerar o relatório semanal preliminar comparando consumo e Guia Alimentar, balizado pela lista de compras.
5. Permitir que a nutricionista revise, edite metas e valide o relatório (UC07, UC08, UC09).
6. Disponibilizar ao corredor apenas relatórios validados (UC10).

**Características dos usuários.**

| Usuário | Perfil | Interface |
| :--- | :--- | :--- |
| Corredor (CPF) | Corredor amador, rotina corrida, muitas vezes com orçamento restrito; uso de celular no dia a dia, sem conhecimento técnico de nutrição. | App Mobile |
| Nutricionista | Profissional com CRN; usa computador no consultório; precisa revisar muitos alunos por semana. | Portal Web |
| Gestor da assessoria (CNPJ) | Dono ou treinador da assessoria; administra a lista de alunos. | Portal Web |

**Restrições.** Nenhum relatório chega ao corredor sem validação da nutricionista (regra da cliente e do CFN). A assessoria não acessa dados alimentares nem de compras do aluno (LGPD). O MVP não integra Strava, Google Maps nem exames.

**Premissas e dependências.** Disponibilidade do serviço de STT em português do Brasil; base do Guia Alimentar e da TACO estruturada antes do lançamento; assessoria com assinatura ativa (a cobrança é tratada fora do sistema no MVP).

**Subconjuntos de requisitos.** Requisitos marcados com **[PV]** dependem de um ponto a validar com a cliente (seção 7.2) e podem mudar sem alterar o restante da especificação.

---

# 3. Requisitos Específicos

## 3.1 Funcionalidade

Prioridade: **Alta** = indispensável ao MVP; **Média** = desejável no MVP.

### 3.1.1 Acesso e vínculo CNPJ ↔ CPF

| ID | Requisito | UC | Prioridade |
| :--- | :--- | :--- | :--- |
| **RF01** | O sistema deve permitir login no app apenas a CPFs com vínculo *Ativo* em uma assessoria com assinatura ativa. | UC01, UC02 | Alta |
| **RF02** | O Portal Web deve permitir que o gestor da assessoria vincule um aluno informando nome, CPF e e-mail. | UC01 | Alta |
| **RF03** | O sistema deve validar os dígitos verificadores do CPF e impedir vínculo duplicado do mesmo CPF no mesmo CNPJ. | UC01 | Alta |
| **RF04** | O sistema deve enviar ao aluno recém-vinculado um convite por e-mail com o link de download do app e de primeiro acesso. | UC01 | Média |
| **RF05** | O Portal Web deve listar os alunos vinculados ao CNPJ com nome, CPF mascarado, status e data do vínculo, sem exibir dados alimentares ou de compras. | UC01, UC02 | Alta |
| **RF06** | O Portal Web deve permitir que o gestor inative o vínculo de um aluno, mediante confirmação. | UC02 | Alta |
| **RF07** | Ao inativar um vínculo, o sistema deve bloquear o envio de novos registros e a geração de novos relatórios, preservando o histórico do titular. **[PV]** | UC02 | Alta |

### 3.1.2 Perfil, lista de compras e treino

| ID | Requisito | UC | Prioridade |
| :--- | :--- | :--- | :--- |
| **RF08** | O app deve coletar no primeiro acesso: data de nascimento, gênero, altura (cm), peso (kg), objetivo e tipo de local onde costuma comprar (supermercado, atacarejo, feira, mercado de bairro). | UC03 | Alta |
| **RF09** | O app deve permitir declarar alergias, intolerâncias e condições clínicas conhecidas. **[PV03]** | UC03 | Média |
| **RF10** | O app deve permitir cadastrar a lista de compras do período com item, quantidade e unidade (kg, g, L, unidade, pacote). | UC04 | Alta |
| **RF11** | O app deve permitir reaproveitar a lista do período anterior e editar apenas os itens que mudaram. | UC04 | Média |
| **RF12** | O app deve permitir informar o treino da semana: número de treinos, distância total (km) ou duração total, e percepção de esforço (escala de 1 a 10). **[PV02]** | UC06 | Alta |

### 3.1.3 Registro de refeição por voz

| ID | Requisito | UC | Prioridade |
| :--- | :--- | :--- | :--- |
| **RF13** | O app deve gravar o relato de uma refeição por voz (até 60 segundos) e enviá-lo ao serviço de transcrição. | UC05 | Alta |
| **RF14** | O sistema deve identificar na transcrição os alimentos e as medidas caseiras e exibi-los em cartões para o corredor confirmar, editar ou remover antes de salvar. **[PV04]** | UC05 | Alta |
| **RF15** | O app deve permitir indicar o tipo de refeição (café da manhã, almoço, lanche, jantar), sugerindo o tipo pelo horário. | UC05 | Média |
| **RF16** | Quando a transcrição falhar ou vier vazia, o app deve informar o problema e oferecer nova gravação ou digitação do relato. | UC05 | Alta |
| **RF17** | Um alimento sem correspondência na base deve ser classificado pela categoria alimentar mais próxima e sinalizado para revisão da nutricionista. **[PV04]** | UC05, UC07 | Média |

### 3.1.4 Relatório semanal e validação

| ID | Requisito | UC | Prioridade |
| :--- | :--- | :--- | :--- |
| **RF18** | No fechamento do ciclo semanal, a API deve gerar o relatório preliminar com o comparativo do consumo com o Guia Alimentar (por grupo de alimentos e grau de processamento), balizado pela lista de compras e ajustado ao perfil e ao treino, e com metas sugeridas para a semana seguinte. O status inicial é *Aguardando validação*. | UC07 | Alta |
| **RF19** | O Portal Web deve exibir à nutricionista a fila de relatórios *Aguardando validação*, ordenada pela data de fechamento. | UC07 | Alta |
| **RF20** | A tela de revisão deve mostrar perfil, restrições, treino da semana, lista de compras, refeições registradas, comparativo com o Guia e alertas (itens não catalogados, menos de 3 dias com registro). | UC07 | Alta |
| **RF21** | Quando houver menos de 3 dias com registro na semana, o relatório preliminar deve usar a lista de compras como base principal e exibir o alerta "Baixa amostragem". | UC07, UC08 | Média |
| **RF22** | A nutricionista deve poder editar, incluir ou remover metas semanais e editar o texto das recomendações; o sistema guarda a versão gerada pela API e a versão editada. | UC08 | Alta |
| **RF23** | A nutricionista deve poder validar o relatório; o sistema registra nome, CRN, data e hora, muda o status para *Validado* e libera o relatório ao corredor. | UC09 | Alta |
| **RF24** | O sistema deve impedir a validação se o CRN da nutricionista não estiver cadastrado ou se o relatório tiver meta sem descrição. | UC09 | Alta |
| **RF25** | O app deve notificar o corredor (notificação *push*) quando o relatório da semana for validado. | UC09, UC10 | Média |
| **RF26** | O app deve exibir o relatório validado com o comparativo com o Guia, as metas da semana e a identificação da nutricionista responsável. | UC10 | Alta |
| **RF27** | O app nunca deve exibir conteúdo de relatório não validado; nesse caso mostra o status "Aguardando validação da nutricionista". | UC10 | Alta |
| **RF28** | O app deve permitir consultar os relatórios validados das semanas anteriores. | UC10 | Média |

## 3.2 Utilidade

| ID | Requisito | UC |
| :--- | :--- | :--- |
| **RNF01** | O registro de uma refeição por voz deve ser concluído com no máximo 3 toques a partir da tela inicial (gravar, parar, confirmar). | UC05 |
| **RNF02** | Uma nutricionista já treinada deve revisar e validar um relatório sem edições em até 5 minutos (meta sugerida no PRD, a confirmar com a cliente). | UC07, UC09 |
| **RNF03** | Textos para o corredor devem usar linguagem simples, sem termos técnicos sem explicação, e medidas caseiras em vez de gramas. | UC10 |
| **RNF04** | As telas devem seguir as diretrizes de acessibilidade WCAG 2.1 nível AA (contraste, tamanho de toque mínimo de 44 px, rótulos para leitores de tela). | Todos |

## 3.3 Confiabilidade

| ID | Requisito | UC |
| :--- | :--- | :--- |
| **RNF05** | App, Portal e API devem ter disponibilidade mensal de 99,5%, com manutenção programada fora do horário de 6h às 23h. | Todos |
| **RNF06** | Uma falha de transcrição não pode perder o relato: o áudio fica no aparelho até o envio ser concluído ou o corredor descartá-lo. | UC05 |
| **RNF07** | Registros confirmados pelo corredor não podem ser perdidos; o sistema deve ter backup diário com retenção mínima de 30 dias. | UC03 a UC06 |
| **RNF08** | Uma falha na geração do relatório preliminar de um aluno não pode impedir a geração dos demais; a falha deve ser registrada e reprocessada. | UC07 |

## 3.4 Desempenho

| ID | Requisito | UC |
| :--- | :--- | :--- |
| **RNF09** | A transcrição e a identificação dos itens devem retornar em até 5 segundos para áudios de até 30 segundos, em rede 4G. | UC05 |
| **RNF10** | As telas do Portal Web devem carregar em até 3 segundos com até 500 alunos por assessoria. | UC01, UC07 |
| **RNF11** | Todos os relatórios preliminares do ciclo devem estar disponíveis à nutricionista até as 8h da segunda-feira seguinte ao fechamento. | UC07 |

## 3.5 Suportabilidade

| ID | Requisito |
| :--- | :--- |
| **RNF12** | O app deve funcionar em Android 10 ou superior e iOS 15 ou superior. |
| **RNF13** | O Portal Web deve funcionar nas duas últimas versões de Chrome, Edge, Firefox e Safari. |
| **RNF14** | A base de alimentos (Guia Alimentar e TACO) deve poder ser atualizada sem nova versão do app. |

## 3.6 Restrições de Design

| ID | Restrição |
| :--- | :--- |
| **RD01** | Marca única *Palpite*; não há personalização visual por assessoria (não é *white-label*). |
| **RD02** | A análise nutricional deve usar como referência o Guia Alimentar para a População Brasileira e a tabela TACO. |
| **RD03** | Toda recomendação ao corredor passa por validação humana da nutricionista; não existe liberação automática por prazo. |
| **RD04** | O MVP não integra Strava, Google Maps nem módulos de exames; o treino é informado manualmente (UC06). |
| **RD05** | O app não exige pesar alimentos; o registro é feito em medidas caseiras. |

## 3.7 Documentação do Usuário On-line e Requisitos do Sistema de Ajuda

- **RNF15:** O app deve ter um tutorial de primeiro acesso (até 4 telas) mostrando como registrar uma refeição por voz e onde ver o relatório.
- **RNF16:** O Portal Web deve ter uma página de ajuda com o passo a passo de vínculo de alunos (assessoria) e de revisão e validação (nutricionista).

## 3.8 Componentes Comprados

- **Serviço de transcrição de voz (STT)** em nuvem, com suporte a português do Brasil, contratado por uso. O fornecedor deve oferecer contrato de tratamento de dados compatível com a LGPD.
- **Serviço de notificações *push*** das plataformas Android e iOS.
- **Serviço de envio de e-mail** transacional (convites de vínculo).

## 3.9 Interfaces

### 3.9.1 Interfaces com o Usuário

- **App Mobile (corredor):** tela inicial com botão de microfone em destaque; abas *Início*, *Compras*, *Treino* e *Relatório*. Mockups na seção 5.
- **Portal Web (assessoria):** menu lateral com *Alunos*; tabela de alunos com status e ações de vincular e inativar.
- **Portal Web (nutricionista):** fila de relatórios pendentes e tela de revisão com painel de dados à esquerda e metas editáveis à direita.

### 3.9.2 Interfaces de Hardware

- Microfone do celular para captura de áudio; o app deve pedir a permissão de microfone na primeira gravação.

### 3.9.3 Interfaces de Software

- **API do STT:** envia o áudio (formato AAC ou OPUS) e recebe o texto transcrito.
- **Base Guia Alimentar / TACO:** consultada pela API de Análise para classificar alimentos por grupo, grau de processamento e nutrientes.
- **Notificações *push*** e **e-mail** (seção 3.8).

### 3.9.4 Interfaces de Comunicações

- Toda comunicação entre app, Portal, API e serviços externos usa HTTPS com TLS 1.2 ou superior.

## 3.10 Requisitos de Licença

- O acesso é concedido por assinatura do CNPJ; cada CPF com vínculo ativo ocupa uma vaga do plano. Os limites de CPFs por plano estão em validação (PV05).

## 3.11 Observações Legais, sobre Direitos Autorais e Outras Observações

- O corredor deve aceitar os Termos de Uso e dar consentimento específico para o tratamento de dados de saúde e alimentação no primeiro acesso (LGPD, art. 11).
- Os relatórios devem trazer o aviso de que a orientação foi validada por nutricionista e não substitui consulta clínica individual.
- A marca *Palpite* pertence à cliente.

## 3.12 Padrões Aplicáveis

- LGPD (Lei nº 13.709/2018); Resolução CFN nº 599/2018; WCAG 2.1 AA; IEEE Std 830-1998 para a organização desta SRS.

## 3.13 Segurança e Privacidade

| ID | Requisito | UC |
| :--- | :--- | :--- |
| **RNF17** | Os dados de cada CNPJ devem ser isolados logicamente; um gestor só enxerga os alunos do seu CNPJ. | UC01, UC02 |
| **RNF18** | O gestor da assessoria não pode acessar perfil, lista de compras, refeições nem relatórios do aluno. | UC01, UC02 |
| **RNF19** | A nutricionista só acessa os alunos das assessorias a que está associada. **[PV01]** | UC07 a UC09 |
| **RNF20** | Dados de saúde e alimentação devem ser criptografados em repouso, e o áudio deve ser apagado após a transcrição confirmada. | UC03 a UC06 |
| **RNF21** | Toda edição e validação de relatório deve gerar registro de auditoria (usuário, data, hora e alteração). | UC08, UC09 |

---

# 4. User Stories com Critérios de Aceitação

Cada User Story corresponde a um caso de uso e segue o formato "Como &lt;papel&gt;, quero &lt;ação&gt;, para &lt;benefício&gt;". As marcadas com ★ são as 5 principais, detalhadas com BDD e mockup na seção 5.

### US01 ★ — Vincular aluno à assessoria (UC01)

**Como** gestor da assessoria, **quero** vincular o CPF de um aluno ao CNPJ da minha assessoria, **para** que ele tenha acesso ao app Palpite.

**Critérios de aceitação:**

1. O formulário pede nome, CPF e e-mail; os três são obrigatórios.
2. CPF com dígitos verificadores inválidos é recusado com a mensagem "CPF inválido".
3. CPF já ativo no mesmo CNPJ é recusado com a mensagem "Aluno já vinculado".
4. Após o vínculo, o aluno aparece na lista com status *Ativo* e recebe o convite por e-mail.
5. O aluno vinculado consegue fazer login no app.

**Requisitos:** RF01, RF02, RF03, RF04, RF05, RNF17.

### US02 — Inativar vínculo do aluno (UC02)

**Como** gestor da assessoria, **quero** inativar o vínculo de um aluno que saiu da assessoria, **para** que ele deixe de ocupar uma vaga do plano.

**Critérios de aceitação:**

1. A ação *Inativar* pede confirmação antes de concluir.
2. Após a inativação, o status do aluno passa a *Inativo* na lista.
3. O aluno inativo não consegue enviar novos registros e vê a mensagem "Seu vínculo com a assessoria está inativo".
4. O histórico de relatórios já validados do aluno é preservado. **[PV]**
5. O gestor não vê dados alimentares do aluno em nenhum momento.

**Requisitos:** RF05, RF06, RF07, RNF18.

### US03 — Cadastrar perfil (UC03)

**Como** corredor, **quero** cadastrar meus dados de perfil no primeiro acesso, **para** receber metas adequadas ao meu corpo, objetivo e rotina.

**Critérios de aceitação:**

1. O cadastro pede data de nascimento, gênero, altura, peso, objetivo e local de compra.
2. Altura fora de 100–250 cm ou peso fora de 30–250 kg é recusado com mensagem de correção.
3. O corredor pode declarar alergias, intolerâncias e condições clínicas (opcional). **[PV03]**
4. O corredor só segue para a tela inicial após aceitar os termos e o consentimento LGPD.
5. O perfil pode ser editado depois, em *Meu perfil*.

**Requisitos:** RF08, RF09, RNF20.

### US04 ★ — Cadastrar lista de compras (UC04)

**Como** corredor, **quero** informar os alimentos e as quantidades que comprei, **para** que o Palpite use minha compra real como base do relatório.

**Critérios de aceitação:**

1. Cada item tem nome, quantidade (maior que zero) e unidade.
2. O corredor pode adicionar, editar e remover itens.
3. A lista só é salva com pelo menos 1 item.
4. Na semana seguinte, o app oferece "Usar lista anterior" e permite editar só o que mudou.
5. A lista salva fica disponível para o relatório do ciclo em curso.

**Requisitos:** RF10, RF11.

### US05 ★ — Registrar refeição por voz (UC05)

**Como** corredor, **quero** falar o que comi em medidas caseiras, **para** registrar minha refeição sem digitar nem pesar comida.

**Critérios de aceitação:**

1. A gravação começa com um toque no microfone e termina com outro toque ou após 60 segundos.
2. Em até 5 segundos, o app mostra os alimentos identificados em cartões com a medida caseira.
3. O corredor pode editar ou remover um cartão antes de confirmar.
4. Falha na transcrição mostra a mensagem "Não entendi o áudio" com as opções *Gravar de novo* e *Digitar*.
5. Alimento não encontrado na base é marcado "será revisado pela nutricionista".
6. O registro completo leva no máximo 3 toques a partir da tela inicial.

**Requisitos:** RF13, RF14, RF15, RF16, RF17, RNF01, RNF06, RNF09.

### US06 — Informar treino semanal (UC06)

**Como** corredor, **quero** informar quantos treinos fiz e a distância da semana, **para** que as metas considerem meu gasto de energia. **[PV02]**

**Critérios de aceitação:**

1. O formulário pede número de treinos (0 a 14), distância total em km ou duração total, e percepção de esforço de 1 a 10.
2. O treino pode ser informado ou alterado até o fechamento do ciclo semanal.
3. Se o treino não for informado, o relatório é gerado com o alerta "Treino não informado".

**Requisitos:** RF12.

### US07 — Revisar relatório semanal (UC07)

**Como** nutricionista, **quero** ver os relatórios preliminares com os dados de apoio de cada aluno, **para** avaliar se o palpite da API está correto.

**Critérios de aceitação:**

1. A fila mostra os relatórios *Aguardando validação*, do mais antigo para o mais novo.
2. A tela de revisão mostra perfil, restrições, treino, lista de compras, refeições e comparativo com o Guia.
3. Itens não catalogados e semanas com menos de 3 dias de registro aparecem destacados como alertas.
4. A nutricionista só vê alunos das assessorias a que está associada.

**Requisitos:** RF18, RF19, RF20, RF21, RNF11, RNF19.

### US08 — Editar metas semanais (UC08, estende UC07)

**Como** nutricionista, **quero** ajustar as metas e recomendações sugeridas pela API, **para** adequar a orientação à realidade do aluno.

**Critérios de aceitação:**

1. A nutricionista pode editar, incluir e remover metas e editar o texto das recomendações.
2. O sistema guarda a versão original da API e a versão editada.
3. A edição fica registrada na auditoria com usuário, data e hora.

**Requisitos:** RF22, RNF21.

### US09 ★ — Validar relatório semanal (UC09)

**Como** nutricionista, **quero** validar o relatório revisado, **para** liberá-lo ao aluno com meu respaldo profissional.

**Critérios de aceitação:**

1. O botão *Validar e liberar* registra nome, CRN, data e hora.
2. O status muda de *Aguardando validação* para *Validado* e o relatório sai da fila.
3. O corredor recebe notificação de relatório disponível.
4. Sem CRN cadastrado ou com meta sem descrição, a validação é bloqueada com mensagem explicando o motivo.
5. Nenhum relatório é liberado sem esta ação (não existe liberação automática).

**Requisitos:** RF23, RF24, RF25, RD03, RNF21.

### US10 ★ — Consultar relatório semanal (UC10)

**Como** corredor, **quero** ver o relatório e as metas da minha semana, **para** saber o que ajustar na alimentação com o que já compro.

**Critérios de aceitação:**

1. O relatório mostra o comparativo com o Guia Alimentar, as metas da semana e o nome e CRN da nutricionista.
2. Se a semana ainda não foi validada, o app mostra só o status "Aguardando validação da nutricionista".
3. O corredor pode abrir relatórios validados de semanas anteriores.
4. As metas usam linguagem simples e medidas caseiras.

**Requisitos:** RF26, RF27, RF28, RNF03.

---

# 5. BDD e Mockups das 5 User Stories Principais

As 5 User Stories principais cobrem a cadeia de valor de ponta a ponta: a assessoria libera o acesso (US01), o corredor informa o que compra (US04) e o que come (US05), a nutricionista valida o relatório (US09) e o corredor recebe a orientação (US10). Os mockups são capturas de tela do protótipo funcional (seção 6), onde cada cenário pode ser executado.

<div class="page-break"></div>

## 5.1 US01 — Vincular aluno à assessoria

```gherkin
# language: pt
Funcionalidade: Vincular aluno à assessoria
  Como gestor da assessoria
  Quero vincular o CPF de um aluno ao CNPJ da minha assessoria
  Para que ele tenha acesso ao app Palpite

  Contexto:
    Dado que estou autenticado no Portal Web como gestor da assessoria "Corre POA"
    E que a assinatura da assessoria está ativa

  Cenário: Vínculo de um aluno novo
    Dado que o CPF "529.982.247-25" não está vinculado à "Corre POA"
    Quando eu informo o nome "Carlos Silva", o CPF "529.982.247-25" e o e-mail "carlos@email.com"
    E clico em "Vincular aluno"
    Então o aluno "Carlos Silva" aparece na lista com status "Ativo"
    E um convite de acesso é enviado para "carlos@email.com"

  Cenário: CPF inválido
    Quando eu informo o CPF "123.456.789-00"
    E clico em "Vincular aluno"
    Então vejo a mensagem "CPF inválido"
    E nenhum vínculo é criado

  Cenário: Aluno já vinculado
    Dado que o CPF "529.982.247-25" já está ativo na "Corre POA"
    Quando eu tento vincular o CPF "529.982.247-25" novamente
    Então vejo a mensagem "Aluno já vinculado"
    E a lista de alunos não muda
```

<figure><img src="t2-mockups/01-vincular-aluno.png" alt="Mockup US01 — Portal Web da assessoria: vincular aluno"><figcaption>Figura 1 — Portal Web da assessoria: formulário de vínculo e lista de alunos (sem dados alimentares, conforme RNF18).</figcaption></figure>

<div class="page-break"></div>

## 5.2 US04 — Cadastrar lista de compras

```gherkin
# language: pt
Funcionalidade: Cadastrar lista de compras
  Como corredor
  Quero informar os alimentos e as quantidades que comprei
  Para que o Palpite use minha compra real como base do relatório

  Contexto:
    Dado que estou autenticado no app com vínculo ativo
    E que meu perfil está cadastrado

  Cenário: Cadastro da lista da semana
    Dado que estou na aba "Compras"
    Quando eu adiciono "Arroz" com quantidade 5 e unidade "kg"
    E adiciono "Feijão" com quantidade 2 e unidade "kg"
    E adiciono "Banana" com quantidade 12 e unidade "unidade"
    E toco em "Salvar lista"
    Então vejo a mensagem "Lista da semana salva"
    E a lista com 3 itens fica disponível para o relatório da semana

  Cenário: Reaproveitar a lista anterior
    Dado que salvei uma lista na semana passada
    Quando eu toco em "Usar lista anterior"
    E altero a quantidade de "Banana" para 6
    E toco em "Salvar lista"
    Então a lista da semana é salva com os itens da semana passada e a banana atualizada

  Cenário: Quantidade inválida
    Quando eu adiciono "Ovos" com quantidade 0
    Então vejo a mensagem "Informe uma quantidade maior que zero"
    E o item não é adicionado à lista
```

<figure><img src="t2-mockups/02-lista-compras.png" alt="Mockup US04 — App: lista de compras"><figcaption>Figura 2 — App do corredor: lista de compras com itens, quantidades e unidades.</figcaption></figure>

<div class="page-break"></div>

## 5.3 US05 — Registrar refeição por voz

```gherkin
# language: pt
Funcionalidade: Registrar refeição por voz
  Como corredor
  Quero falar o que comi em medidas caseiras
  Para registrar minha refeição sem digitar nem pesar comida

  Contexto:
    Dado que estou autenticado no app com vínculo ativo
    E que permiti o uso do microfone

  Cenário: Registro do almoço por voz
    Dado que estou na tela inicial às 12h30
    Quando eu toco no microfone e digo "duas escumadeiras de arroz, uma concha de feijão e dois ovos"
    E toco para parar a gravação
    Então em até 5 segundos vejo os cartões "Arroz — 2 escumadeiras", "Feijão — 1 concha" e "Ovo — 2 unidades"
    E a refeição aparece sugerida como "Almoço"
    Quando eu toco em "Confirmar"
    Então a refeição é salva no registro do dia

  Cenário: Corrigir um item antes de salvar
    Dado que a transcrição identificou "Ovo — 3 unidades"
    Quando eu edito o cartão para "2 unidades"
    E toco em "Confirmar"
    Então a refeição é salva com "Ovo — 2 unidades"

  Cenário: Áudio incompreensível
    Dado que gravei um áudio com muito ruído
    Quando o serviço de transcrição não reconhece nenhum alimento
    Então vejo a mensagem "Não entendi o áudio"
    E vejo as opções "Gravar de novo" e "Digitar"
    E nada é salvo no registro do dia

  Cenário: Alimento não catalogado
    Quando eu digo "um prato de arroz carreteiro"
    Então o cartão "Arroz carreteiro" aparece com o aviso "será revisado pela nutricionista"
    E o item é classificado na categoria alimentar mais próxima
```

<figure><img src="t2-mockups/03-registro-voz.png" alt="Mockup US05 — App: registro por voz e confirmação"><figcaption>Figura 3 — App do corredor: gravação (à esquerda) e confirmação dos itens transcritos em cartões (à direita).</figcaption></figure>

<div class="page-break"></div>

## 5.4 US09 — Validar relatório semanal

```gherkin
# language: pt
Funcionalidade: Validar relatório semanal
  Como nutricionista
  Quero validar o relatório revisado
  Para liberá-lo ao aluno com meu respaldo profissional

  Contexto:
    Dado que estou autenticada no Portal Web como "Dra. Camila Souza" com CRN "2-12345"
    E que o relatório de "Carlos Silva" da semana 16/11 a 22/11 está "Aguardando validação"

  Cenário: Validação do relatório
    Dado que revisei os dados e as metas do relatório
    Quando eu clico em "Validar e liberar"
    Então o status do relatório muda para "Validado"
    E o relatório registra "Dra. Camila Souza", o CRN "2-12345", a data e a hora
    E o relatório sai da fila de pendentes
    E "Carlos Silva" recebe a notificação "Seu relatório da semana está pronto"

  Cenário: Validação após editar uma meta
    Dado que alterei a meta "Incluir 1 fruta no lanche da tarde" para "Incluir 1 banana antes do treino"
    Quando eu clico em "Validar e liberar"
    Então o relatório é liberado com a meta editada
    E a auditoria registra a versão original da API e a versão editada

  Cenário: Meta sem descrição
    Dado que adicionei uma meta sem descrição
    Quando eu clico em "Validar e liberar"
    Então vejo a mensagem "Preencha a descrição de todas as metas antes de validar"
    E o status continua "Aguardando validação"
```

<figure><img src="t2-mockups/04-validar-relatorio.png" alt="Mockup US09 — Portal Web da nutricionista: revisar e validar"><figcaption>Figura 4 — Portal Web da nutricionista: dados de apoio e alertas à esquerda, metas editáveis e validação à direita.</figcaption></figure>

<div class="page-break"></div>

## 5.5 US10 — Consultar relatório semanal

```gherkin
# language: pt
Funcionalidade: Consultar relatório semanal
  Como corredor
  Quero ver o relatório e as metas da minha semana
  Para saber o que ajustar na alimentação com o que já compro

  Contexto:
    Dado que estou autenticado no app com vínculo ativo

  Cenário: Relatório validado disponível
    Dado que o relatório da semana 16/11 a 22/11 foi validado pela "Dra. Camila Souza"
    Quando eu abro a aba "Relatório"
    Então vejo o comparativo do meu consumo com o Guia Alimentar
    E vejo as metas da semana
    E vejo "Validado por Dra. Camila Souza — CRN 2-12345"

  Cenário: Relatório ainda não validado
    Dado que o relatório da semana ainda está "Aguardando validação"
    Quando eu abro a aba "Relatório"
    Então vejo a mensagem "Aguardando validação da nutricionista"
    E não vejo nenhum conteúdo do relatório preliminar

  Cenário: Consultar uma semana anterior
    Dado que tenho relatórios validados de semanas anteriores
    Quando eu seleciono a semana 09/11 a 15/11
    Então vejo o relatório validado daquela semana
```

<figure><img src="t2-mockups/05-relatorio-semanal.png" alt="Mockup US10 — App: relatório semanal"><figcaption>Figura 5 — App do corredor: relatório validado (à esquerda) e estado "Aguardando validação" (à direita).</figcaption></figure>

<div class="page-break"></div>

# 6. Protótipo Funcional

No lugar de um protótipo estático, o grupo construiu um **protótipo funcional navegável** em HTML: `docs/t2-prototipo/index.html`. É um arquivo único, sem instalação, sem dependências externas e sem servidor. Os dados de exemplo ficam em memória, e as figuras da seção 5 são capturas de tela dele.

## 6.1 Como abrir

1. O protótipo vai **anexado a este PDF**, no arquivo `Palpite-prototipo.html`. Para abri-lo, use o painel de anexos (ícone de clipe) do Adobe Acrobat Reader ou a barra lateral do Preview, no Mac. Salve o anexo e abra-o com dois cliques no Chrome, Edge, Firefox ou Safari. O mesmo arquivo está no repositório do grupo, em `docs/t2-prototipo/index.html`.
2. Escolha o perfil na barra superior: **Corredor (app)**, **Nutricionista (portal)** ou **Assessoria (portal)**. O app do corredor aparece em uma moldura de celular; os portais, em uma janela de navegador.
3. O painel à direita mostra a User Story da tela atual e os cenários BDD que podem ser testados nela.
4. **Reiniciar dados** volta aos dados de exemplo.

## 6.2 Mapa de navegação

| Perfil | Tela | Navega para |
| :--- | :--- | :--- |
| Corredor | Início (microfone) | Gravação → Confirmar refeição (ou "Não entendi o áudio" → Gravar de novo / Digitar); abas Compras, Treino e Relatório |
| Corredor | Confirmar refeição | Confirmar → Início (refeição somada ao dia); Gravar de novo → Início |
| Corredor | Lista de compras | Usar lista anterior; adicionar e remover itens; Salvar lista |
| Corredor | Treino da semana | Salvar treino |
| Corredor | Relatório semanal | Semana 16/11 a 22/11 (aguardando ou validado) ↔ semana anterior 09/11 a 15/11 |
| Assessoria | Alunos vinculados | Vincular aluno; buscar; Inativar (com confirmação) |
| Nutricionista | Relatórios pendentes | Revisar → tela de revisão do aluno |
| Nutricionista | Revisar relatório | Editar, adicionar e remover metas; Ver alterações (versão da API); Validar e liberar → fila; Voltar à fila |
| Nutricionista | Validados | Lista com responsável, data e hora, e indicação de edição |

**Fluxo integrado:** como Nutricionista, valide o relatório de Carlos Silva. Ao voltar para o perfil Corredor, a aba **Relatório** recebe a notificação e passa de "Aguardando validação da nutricionista" para o relatório liberado, com as metas editadas e o nome e o CRN da nutricionista.

## 6.3 Correspondência das telas com User Stories e cenários BDD

| Tela do protótipo | User Story | Cenários BDD (seção 5) | Como reproduzir |
| :--- | :--- | :--- | :--- |
| Assessoria — Alunos vinculados (Fig. 1) | US01 (e US02) | Vínculo de um aluno novo · CPF inválido · Aluno já vinculado | Vincular `529.982.247-25`; tentar `123.456.789-00`; repetir o primeiro CPF; clicar em Inativar |
| Corredor — Lista de compras (Fig. 2) | US04 | Cadastro da lista da semana · Reaproveitar a lista anterior · Quantidade inválida | Adicionar itens e Salvar lista; Usar lista anterior; adicionar item com quantidade 0 |
| Corredor — Início e Confirmar refeição (Fig. 3) | US05 | Registro do almoço por voz · Corrigir um item · Áudio incompreensível · Alimento não catalogado | Escolher o exemplo de áudio e tocar no microfone duas vezes; ✎ para corrigir; exemplos "ruído" e "prato regional" |
| Nutricionista — Revisar relatório (Fig. 4) | US09 (com US07 e US08) | Validação do relatório · Validação após editar uma meta · Meta sem descrição | Revisar Carlos Silva; editar uma meta e Validar e liberar; + Adicionar meta vazia e validar |
| Corredor — Relatório semanal (Fig. 5) | US10 | Relatório ainda não validado · Relatório validado disponível · Consultar uma semana anterior | Abrir a aba antes e depois da validação; tocar na semana para alternar |

As figuras da seção 5 são geradas pelo próprio protótipo (`index.html#shot=01` a `#shot=05`), por isso mockups e protótipo são sempre iguais.

---

# 7. Informações de Suporte

## 7.1 Matriz de Rastreabilidade

| UC | User Story | Requisitos funcionais | Requisitos não funcionais / restrições | BDD + mockup |
| :--- | :--- | :--- | :--- | :--- |
| UC01 Vincular aluno à assessoria | US01 ★ | RF01, RF02, RF03, RF04, RF05 | RNF10, RNF17, RNF18 | Seção 5.1, Fig. 1 |
| UC02 Inativar vínculo do aluno | US02 | RF01, RF05, RF06, RF07 | RNF17, RNF18 | — |
| UC03 Cadastrar perfil | US03 | RF08, RF09 | RNF07, RNF20 | — |
| UC04 Cadastrar lista de compras | US04 ★ | RF10, RF11 | RNF07 | Seção 5.2, Fig. 2 |
| UC05 Registrar refeição por voz | US05 ★ | RF13, RF14, RF15, RF16, RF17 | RNF01, RNF06, RNF09, RNF20, RD05 | Seção 5.3, Fig. 3 |
| UC06 Informar treino semanal | US06 | RF12 | RD04 | — |
| UC07 Revisar relatório semanal | US07 | RF17, RF18, RF19, RF20, RF21 | RNF02, RNF08, RNF11, RNF19 | — |
| UC08 Editar metas semanais | US08 | RF21, RF22 | RNF21 | — |
| UC09 Validar relatório semanal | US09 ★ | RF23, RF24, RF25 | RNF02, RNF21, RD03 | Seção 5.4, Fig. 4 |
| UC10 Consultar relatório semanal | US10 ★ | RF25, RF26, RF27, RF28 | RNF03 | Seção 5.5, Fig. 5 |

## 7.2 Pendências com a Cliente (herdadas do T1)

| ID | Ponto a validar | Requisitos afetados |
| :--- | :--- | :--- |
| PV01 | Quem fornece e custeia a nutricionista (operação Palpite ou assessoria). | RNF19 |
| PV02 | Quem informa o treino semanal sem Strava (corredor no app ou treinador no portal). Esta SRS assume o corredor. | RF12, US06 |
| PV03 | Inclusão de alergias e condições clínicas no cadastro. | RF09, US03 |
| PV04 | Confirmação visual pós-áudio e tratamento de semanas com poucos registros e itens não catalogados. | RF14, RF17, RF21 |
| PV05 | Limite de CPFs por plano e prazo (SLA) de validação da nutricionista. | RNF11, seção 3.10 |

Além desses, a preservação do histórico do CPF inativado (RF07) é uma interpretação do grupo, registrada no T1, ainda a confirmar.
