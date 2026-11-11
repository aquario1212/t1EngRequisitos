# Documento de Visão e Escopo

**Projeto Palpite**  
**Preparado por:** Bernardo Behar, Bruno Flores, Eduardo Lopes, Gustavo Fernandes, Joaquim Behar e Vinicius Faraco  
**Curso:** Engenharia de Software  
**Turma:** 310 (Prof. Azriel)  
**Data de criação:** 19/10/2026 – 11/11/2026  

---

## Sumário
1. **Requisitos de Negócio**
   - 1.1. Background `[Mapa Mental – Item 9.5]`
   - 1.2. Oportunidades
   - 1.3. Questões preparadas para a reunião com o cliente `[Item 9.1]` e Métricas de Sucesso
   - 1.4. Declaração de Visão `[Visão Caroli]`
   - 1.5. Pressupostos e Dependências `[LGPD, CFN, Guia Alimentar]`
2. **Escopo e Limitações** `[Propósito / É / Não É / Faz / Não Faz – Item 9.2]`
   - 2.1. Principais Funcionalidades `[Diagrama e Detalhamento de 5 Casos de Uso – Item 9.4]`
   - 2.2. Escopo Inicial
3. **Contexto**
   - 3.1. Perfil dos Stakeholders `[Item 9.3]`
   - 3.2. Considerações sobre a Implantação
4. **Análise Crítica do PRD e Evidências do BMAD**
   - 4.1. Análise Crítica do PRD `[Item 9.6]`
   - 4.2. Evidências da Utilização do BMAD e Rastreabilidade `[Seções 10 e 11]`
   - Anexo A — Registro da Sessão de Party Mode (Por Rodadas) `[Itens 10.2 a 10.5]`
   - Anexo B — PRD Completo Gerado pelo BMAD `[Item 10.6]`

---

## Histórico de Revisões

| Nome | Data | Motivo da Mudança | Versão |
| :--- | :--- | :--- | :--- |
| Bernardo Behar, Bruno Flores, Joaquim Behar | 19/10/2026 | Roteiro e entrevista presencial com a cliente Belkis | 0.1 |
| Gustavo Fernandes, Vinicius Faraco | 11/11/2026 | Configuração do BMAD, condução do Party Mode e geração/análise do PRD | 0.2 |
| Eduardo Lopes, Vinicius Faraco | 11/11/2026 | Modelagem (Diagrama e Casos de Uso, Mapa Mental, Visão e Stakeholders) | 0.3 |
| Eduardo Lopes, Gustavo Fernandes, Vinicius Faraco | 11/11/2026 | Revisão geral e consolidação do documento final | 1.0 |

---

# 1. Requisitos de Negócio

## 1.1. Background `[Mapa Mental – Item 9.5]`
O projeto **Palpite** surgiu a partir da pesquisa de mestrado em Gestão de Negócios da cliente **Belkis** (Engenheira de Alimentos) sobre como o perfil de compra de alimentos impacta a saúde e o meio ambiente. Observou-se que muitos consumidores — especialmente de baixa renda ou com orçamento restrito — não possuem uma boa nutrição não apenas por falta de recursos financeiros, mas por desconhecimento sobre os nutrientes do que já compram ou porque listas passadas por nutricionistas costumam ser caras e fora da rotina.

Para o recorte inicial do produto (MVP), a cliente escolheu focar em **corredores de rua** vinculados a **assessorias de corrida**, que muitas vezes treinam sem alimentação adequada. O sistema utiliza o **Guia Alimentar para a População Brasileira** (governo federal) como base técnica, cruzando o perfil da pessoa, sua lista/quantidade de compras e o gasto calórico dos treinos para gerar relatórios semanais validados por uma nutricionista.

O mapa mental abaixo organiza visualmente as informações obtidas na elicitação (contemplando objetivos, stakeholders, funcionalidades, conceitos do domínio, regras de negócio, restrições, requisitos não funcionais, integrações, exceções e dúvidas):

```mermaid
flowchart LR
    Root["Palpite (FoodTech B2B2C)"]
    B1["Objetivos: alinhar treino e nutrição; foco baixa renda; não mudar rotina"]
    B2["Stakeholders: Corredor (App), Nutricionista, Assessoria CNPJ (Portal), Belkis, CFN/ANPD"]
    B3["Funcionalidades: login CNPJ↔CPF, perfil, lista compras, voz (speech-to-text), relatório semanal"]
    B4["Domínio e Regras: Guia Alimentar Gov; balizador Qtd×Compra; validação obrigatória da Nutri"]
    B5["Restrições e RNFs: não é white-label; sigilo LGPD; ética CFN; baixa fricção no app"]
    B6["Integrações e Exceções: API de Voz (MVP); fora do MVP: Strava/Maps/Exames; falha de áudio"]
    B7["Dúvidas a validar: quem custeia a nutri, entrada de treino sem Strava e alergias no cadastro"]

    Root --- B1
    Root --- B2
    Root --- B3
    Root --- B4
    Root --- B5
    Root --- B6
    Root --- B7
```

## 1.2. Oportunidades
Corredores de rua amadores frequentemente recebem planilhas de treino em plataformas esportivas, mas carecem de orientação alimentar prática e acessível. O **Palpite** atua no modelo **B2B por assinatura**, vendido para **Assessorias de Corrida (CNPJ)** cuidarem da nutrição de seus alunos (**CPF**).

O diferencial do produto está em **não exigir mudanças na rotina** nem compras caras: o aluno relata o que comeu por comando de voz (*speech-to-text*) em medidas caseiras, o sistema usa a **quantidade × lista de compras** como balizador para compensar a falta de precisão das medidas e uma **nutricionista** edita e valida o relatório semanal no Portal Web antes de entregá-lo ao aluno.

## 1.3. Questões preparadas para a reunião com o cliente `[Item 9.1]` e Métricas de Sucesso

### Roteiro de questões para a entrevista (Item 9.1)
**Conjunto de questões preparado antes da entrevista:**
1. Qual é o problema central que o projeto (*Palpite*) pretende resolver e qual foi a motivação para criá-lo?
2. Quem são os usuários diretos do sistema e qual é o perfil socioeconômico e de rotina deles?
3. Como o produto será comercializado (B2C direto ao consumidor ou B2B para empresas) e como funcionará o modelo de receita/assinatura?
4. Quais dados o usuário precisará informar no cadastro inicial e no acompanhamento semanal?
5. Qual base técnica ou referencial nutricional será utilizado para analisar a alimentação e gerar recomendações?
6. Quais funcionalidades e integrações fazem parte do MVP e o que fica fora do escopo inicial?

**Questões adicionais surgidas durante a entrevista:**
7. *Sobre o modelo White-Label vs. Acesso Restrito:* Inicialmente foi citado o termo *white-label* para as assessorias. Cada assessoria terá um app próprio ou será um único app *Palpite*? *(Esclarecido na entrevista: não será white-label; a cliente colocará no ar com a marca Palpite, mas cada CNPJ estará ligado aos CPFs dos alunos cadastrados).*
8. *Sobre a precisão das medidas e validação profissional:* Como passar credibilidade para uma análise baseada em medidas caseiras faladas por áudio (*speech-to-text*)? *(Esclarecido: usar a quantidade × compra de alimentos como balizador e exigir que o relatório semanal passe pela validação e eventual edição de uma nutricionista no Portal Web).*
9. *Sobre treinos e exames clínicos:* Como o gasto calórico dos treinos e exames laboratoriais entram no sistema? *(Esclarecido: o gasto calórico do treino entra como balizador semanal, mas integrações com Strava/Maps e estrutura para exames metabólicos não entram no MVP).*

### Métricas de Sucesso
Ainda não foram acordadas metas numéricas com a cliente na entrevista. Como indicadores a validar com a cliente, o grupo sugere investigar: (a) taxa de adesão semanal dos alunos vinculados no registro de compras e refeições por voz; (b) tempo gasto pela nutricionista para revisar e validar cada relatório semanal no portal; e (c) retenção das assessorias de corrida assinantes (CNPJ).

## 1.4. Declaração de Visão `[Visão Caroli]`

> **Para** corredores de rua atendidos por assessorias de corrida (com foco em pessoas de rotina corrida e orçamento restrito),  
> **Cujo** rendimento no treino e saúde são prejudicados pela falta de conhecimento nutricional sobre o que compram e pela dificuldade de seguir dietas caras,  
> **O Palpite** é um aplicativo móvel integrado a um portal web para nutricionistas e assessorias,  
> **Que** analisa o perfil do consumidor, sua lista de compras e relatos por voz com base no Guia Alimentar Brasileiro, emitindo relatórios e metas semanais validados por uma nutricionista sem mudar a rotina da pessoa,  
> **Diferentemente de** dietas tradicionais desconectadas do orçamento ou aplicativos que exigem pesagem rigorosa sem acompanhamento profissional vinculado à assessoria,  
> **O nosso produto** oferece orientação nutricional prática, acessível e validada, comercializada por assinatura para o CNPJ das assessorias de corrida.

## 1.5. Pressupostos e Dependências `[LGPD, CFN, Guia Alimentar]`
- **LGPD (Lei Geral de Proteção de Dados):** O sistema trata CPF, dados antropométricos (altura, peso, nascimento, gênero), hábitos de compra/orçamento e alimentação. Na sessão do BMAD, estabeleceu-se como premissa para validação que a assessoria (CNPJ) gerencia apenas o vínculo ativo/inativo do CPF, sem acessar os detalhes alimentares e financeiros íntimos do aluno, que ficam restritos ao próprio aluno e à nutricionista.
- **CFN (Conselho Federal de Nutricionistas):** Conforme relatado pela cliente (*"tem que ter uma nutricionista"* / *"USER -> API - Valida -> nutri"*), o relatório gerado pela API deve ser validado (e editado quando necessário) por uma nutricionista no Portal Web antes de chegar ao aluno.
- **Guia Alimentar para a População Brasileira:** Dependência da base oficial de alimentação e nutrientes do governo federal para comparação com o perfil do usuário.
- **Tecnologia Speech-to-Text:** Dependência de serviço de reconhecimento de voz para transcrição do relato alimentar e medidas caseiras.

---

# 2. Escopo e Limitações `[Visão do Produto – Item 9.2]`

| Elemento | Descrição |
| :--- | :--- |
| **Propósito** | Resolver a inadequação alimentar de corredores de rua por meio de orientação nutricional acessível, baseada no perfil de compra, orçamento, rotina e no Guia Alimentar Brasileiro, com validação de nutricionista. |
| **É** | Uma plataforma *FoodTech* composta por Aplicativo Mobile (para o corredor) e Portal Web (para nutricionista e CNPJ da assessoria), comercializada por assinatura B2B para assessorias de corrida. |
| **Não é** | **Não é um serviço white-label** (retificado pela cliente na entrevista); não é um app B2C aberto a usuários sem vínculo com assessoria cadastrada; não substitui a validação humana da nutricionista. |
| **Faz** | Vincula CPFs de alunos ao CNPJ da assessoria; coleta perfil (altura, peso, nascimento, gênero, objetivo, onde compra e lista de compras); registra alimentação por voz (*speech-to-text*); compara consumo com o Guia Brasileiro usando a compra como balizador; gera relatório e metas semanais que a nutricionista edita e valida no portal. |
| **Não faz** | **Fora do escopo do MVP:** não realiza integração com **Strava** nem **Google Maps**; não possui estrutura para **exames metabólicos/médicos**; não exige pesar alimentos nem altera a rotina do usuário. |

## 2.1. Principais Funcionalidades `[Diagrama de Casos de Uso – Item 9.4]`
- **Controle de acesso CNPJ ↔ CPF:** Vincular e limitar o acesso ao aplicativo apenas aos alunos (CPFs) cadastrados por uma assessoria de corrida assinante (CNPJ).
- **Cadastro de perfil e lista de compras:** Coletar altura, peso, data de nascimento, gênero, objetivo, onde compra e a lista/quantidade de compras de alimentos.
- **Registro alimentar por voz e treino:** Permitir que o corredor informe o que comeu e as medidas caseiras por áudio (*speech-to-text*), além das informações semanais de treino/gasto calórico.
- **Análise pelo Guia Brasileiro e geração de relatório semanal:** Cruzar perfil, compras (balizador) e consumo com o Guia Alimentar Brasileiro para gerar o "palpite" (relatório preliminar e metas semanais).
- **Edição e validação pela nutricionista no Portal Web:** Permitir que a nutricionista revise, edite e valide o relatório semanal antes de disponibilizá-lo ao aluno no aplicativo.

```mermaid
flowchart LR
    Assessoria(["Gestor Assessoria (CNPJ)"])
    Corredor(["Corredor / Aluno (CPF)"])
    Nutri(["Nutricionista"])

    subgraph Palpite ["Palpite (App Mobile + Portal Web)"]
        UC01(["UC01: Gerenciar vínculo de alunos (CNPJ ↔ CPF)"])
        UC02(["UC02: Cadastrar perfil e lista de compras"])
        UC03(["UC03: Registrar alimentação por voz e treino"])
        UC04(["UC04: Revisar, editar e validar relatório semanal"])
        UC05(["UC05: Consultar relatório semanal e metas"])
    end

    Assessoria --- UC01
    Corredor --- UC02
    Corredor --- UC03
    Corredor --- UC05
    Nutri --- UC04
```

### Detalhamento dos 5 Casos de Uso Selecionados (Item 9.4)

#### UC01 — Gerenciar vínculo de alunos (CNPJ ↔ CPF)
- **Nome:** UC01 — Gerenciar vínculo de alunos (CNPJ ↔ CPF)
- **Objetivo:** Permitir que a assessoria de corrida (CNPJ) cadastre, autorize ou inative os CPFs dos alunos que têm acesso ao aplicativo.
- **Atores envolvidos:** Gestor da assessoria de corrida (CNPJ).
- **Pré-condições:** Assessoria com assinatura ativa e gestor autenticado no Portal Web.
- **Fluxo principal:** O gestor acessa o Portal Web, informa os dados/CPF dos alunos da assessoria e ativa o vínculo; o sistema valida o CPF, registra a associação ao CNPJ e libera o acesso do aluno no aplicativo móvel.
- **Fluxos alternativos e/ou de exceção:**
  - *Alternativo (Inativação de aluno):* Se o aluno sair da assessoria ou ficar inadimplente, o gestor inativa o vínculo do CPF; o sistema suspende o acesso a novos relatórios, preservando o histórico do titular (hipótese discutida no BMAD).
  - *Exceção (CPF inválido ou duplicado):* Se o CPF informado for inválido ou já estiver ativo no CNPJ, o sistema impede o cadastro e informa o erro.
- **Pós-condições:** Vínculo CNPJ ↔ CPF registrado e permissão de acesso atualizada.

#### UC02 — Cadastrar perfil e lista de compras
- **Nome:** UC02 — Cadastrar perfil e lista de compras
- **Objetivo:** Coletar os dados pessoais, antropométricos, hábitos de compra e a lista/quantidade de compras de alimentos do corredor.
- **Atores envolvidos:** Corredor / Aluno (CPF).
- **Pré-condições:** CPF previamente vinculado e ativo em uma assessoria assinante (UC01).
- **Fluxo principal:** O corredor realiza login no aplicativo móvel e informa altura, peso, data de nascimento, gênero, objetivo, onde costuma comprar e sua lista de compras de alimentos com quantidades (além de eventuais alergias/restrições, hipótese levantada no BMAD para validação). O sistema valida e salva os dados como balizador semanal.
- **Fluxos alternativos e/ou de exceção:**
  - *Alternativo (Atualização semanal da lista):* Em semanas seguintes, o corredor reaproveita a lista anterior e edita apenas os itens/quantidades que mudaram.
  - *Exceção (Campos obrigatórios ausentes ou inválidos):* Se faltar informação essencial (como peso, altura ou lista de compras), o sistema solicita o preenchimento antes de concluir.
- **Pós-condições:** Perfil do consumidor e lista de compras armazenados para o cálculo nutricional.

#### UC03 — Registrar alimentação por voz e treino
- **Nome:** UC03 — Registrar alimentação por voz e treino
- **Objetivo:** Permitir que o corredor registre rapidamente o que comeu (em medidas caseiras) por comando de voz (*speech-to-text*) e informe sua rotina semanal de treino sem alterar sua rotina.
- **Atores envolvidos:** Corredor / Aluno (CPF) e serviço de *Speech-to-Text*.
- **Pré-condições:** Corredor autenticado no app com perfil e lista de compras cadastrados (UC02).
- **Fluxo principal:** O corredor aciona a gravação de voz no app e fala o que consumiu e as medidas caseiras; o serviço de *speech-to-text* transcreve o áudio e identifica os alimentos na base do Guia Alimentar Brasileiro; o corredor confirma rapidamente os itens identificados (hipótese de UX do BMAD) e informa a carga semanal de treino; o sistema salva os registros da semana.
- **Fluxos alternativos e/ou de exceção:**
  - *Alternativo (Correção rápida pós-áudio):* Caso algum item transcrito esteja incorreto, o usuário ajusta o item ou regrava antes de salvar.
  - *Exceção (Áudio incompreensível ou alimento não catalogado):* Se o áudio apresentar ruído excessivo, o sistema solicita nova gravação. Se o alimento falado for um prato regional/composto sem item exato na tabela, é aproximado pelo grupo do Guia Alimentar Brasileiro e sinalizado para revisão da nutricionista.
- **Pós-condições:** Consumo alimentar e dados de treino da semana registrados para análise da API.

#### UC04 — Revisar, editar e validar relatório semanal
- **Nome:** UC04 — Revisar, editar e validar relatório semanal
- **Objetivo:** Processar o relatório preliminar pela API e permitir que a nutricionista revise, edite e valide o relatório e as metas semanais no Portal Web.
- **Atores envolvidos:** Nutricionista.
- **Pré-condições:** Fechamento semanal dos dados do corredor; nutricionista autenticada no Portal Web.
- **Fluxo principal:** A API cruza o perfil do corredor, o gasto calórico de treino, a quantidade × lista de compras (balizador) e os relatos por voz com o **Guia Alimentar para a População Brasileira**, gerando um relatório semanal preliminar ("palpite" do que consome vs. deveria consumir). A nutricionista acessa o Portal Web, analisa os dados, edita as recomendações/metas semanais se necessário e confirma a validação.
- **Fluxos alternativos e/ou de exceção:**
  - *Alternativo (Validação sem necessidade de edição):* Se a análise preliminar da API estiver adequada, a nutricionista aprova diretamente o relatório.
  - *Exceção (Baixa amostragem na semana ou risco nutricional):* Se o aluno registrou poucos dias na semana (hipótese do BMAD) ou apresenta restrição/déficit calórico incompatível com o treino, a nutricionista baseia a orientação na lista de compras declarada, reescreve a meta e adiciona um alerta nutricional.
- **Pós-condições:** Relatório semanal validado pela nutricionista e liberado para visualização no app do aluno.

#### UC05 — Consultar relatório semanal e metas
- **Nome:** UC05 — Consultar relatório semanal e metas
- **Objetivo:** Permitir que o corredor consulte no aplicativo sua análise nutricional semanal validada e as metas para a próxima semana.
- **Atores envolvidos:** Corredor / Aluno (CPF).
- **Pré-condições:** Relatório semanal validado pela nutricionista no Portal Web (UC04).
- **Fluxo principal:** O corredor abre o aplicativo móvel, seleciona o relatório da semana e visualiza o comparativo entre o que consumiu e o recomendado pelo Guia Alimentar Brasileiro para seu perfil/treino, além das metas semanais editadas e validadas pela nutricionista.
- **Fluxos alternativos e/ou de exceção:**
  - *Exceção (Relatório ainda pendente de validação):* Caso a nutricionista ainda não tenha concluído a validação da semana, o aplicativo exibe o status de "Aguardando validação da nutricionista", não liberando o relatório bruto da API sem revisão humana.
- **Pós-condições:** Corredor ciente das orientações e metas semanais ajustadas ao seu orçamento e rotina.

## 2.2. Escopo Inicial
A versão inicial (**MVP**) contempla exclusivamente o foco em **treino e nutrição para assessorias de corrida**:
- Login restrito por vínculo entre o CNPJ da assessoria e o CPF do aluno (sem *white-label*);
- Cadastro no aplicativo (altura, peso, nascimento, gênero, objetivo, onde compra e lista de compras);
- Registro alimentar usando *speech-to-text* e cálculo balizado por Quantidade × Compra de alimentos e pelo Guia Alimentar Brasileiro;
- Portal Web para a nutricionista editar e validar os relatórios semanais e para o CNPJ gerenciar seus alunos.

Ficam **fora do escopo inicial (MVP)**: integração com Strava e Google Maps, estrutura para exames metabólicos/médicos e customização *white-label*.

---

# 3. Contexto

## 3.1. Perfil dos Stakeholders `[Item 9.3]`

A tabela abaixo apresenta os stakeholders diretos e indiretos do projeto, contemplando seu **papel**, **relação com o sistema**, **principais interesses/necessidades (valores e expectativas)**, **funcionalidades de interesse** e **restrições**:

| Stakeholder (Papel e Relação com o Sistema) | Valores mais importantes (Principais Interesses) | Expectativas (Necessidades) | Funcionalidades e Recursos mais importantes | Restrições |
| :--- | :--- | :--- | :--- | :--- |
| **Corredor de Rua / Aluno (CPF)**<br>*Papel:* Usuário final direto.<br>*Relação:* Utiliza o App Mobile para cadastrar perfil, compras, áudios e ver relatórios. | Praticidade no dia a dia; respeito ao seu orçamento (foco baixa renda) e manutenção da sua rotina. | Melhorar a alimentação e o rendimento na corrida aproveitando os alimentos que já compra. | App mobile; cadastro de perfil e lista de compras; registro por voz (*speech-to-text*); visualização de relatório e metas semanais. | Não exigir pesagem de comida nem listas caras; acesso depende de vínculo ativo com o CNPJ da assessoria. |
| **Nutricionista**<br>*Papel:* Validadora técnica e clínica.<br>*Relação:* Utiliza o Portal Web para revisar, editar e validar os relatórios semanais gerados pela API. | Credibilidade técnica e segurança ética (CFN) ao validar análises baseadas em medidas caseiras. | Receber dados pré-processados (balizados pela lista de compras e Guia Brasileiro) para revisar com agilidade. | Portal Web com relatório semanal preliminar ("palpite"), comparativo nutricional e ferramenta de edição e validação. | Nenhum relatório pode ir ao aluno sem sua validação; precisa conhecer alergias/restrições do aluno. |
| **Gestor / Treinador da Assessoria de Corrida (CNPJ)**<br>*Papel:* Cliente pagante (B2B) e administrador de alunos.<br>*Relação:* Contrata a assinatura e gerencia no Portal Web os CPFs vinculados. | Evolução esportiva, saúde e retenção dos alunos na assessoria; controle simples de acessos. | Oferecer suporte nutricional integrado ao treino dos seus alunos por um custo de assinatura viável. | Painel no Portal Web para cadastrar/inativar CPFs vinculados ao CNPJ e acompanhar adesão geral. | Acesso restrito aos CPFs do seu CNPJ; não deve visualizar dados íntimos/financeiros do aluno (LGPD). |
| **Idealizadora / Equipe Palpite (Belkis)**<br>*Papel:* Cliente do projeto e gestora do produto.<br>*Relação:* Opera e disponibiliza a plataforma no ar. | Impacto nutricional e social aliado à viabilidade comercial B2B junto às assessorias. | Validar o MVP superando o desafio da imprecisão nas medidas de comida informadas pelo usuário. | Motor da API cruzando perfil, quantidade × compra de alimentos, gasto de treino e Guia Alimentar Brasileiro. | Escopo enxuto de MVP: marca própria (não é *white-label*), sem Strava/Maps e sem exames metabólicos. |
| **Órgãos Reguladores e Referenciais (CFN, Ministério da Saúde, ANPD)**<br>*Papel:* Stakeholders indiretos / reguladores.<br>*Relação:* Não operam o sistema, mas definem normas legais e técnicas que o impactam. | Conformidade ética profissional, proteção de dados sensíveis e promoção da saúde pública. | Que o sistema proteja os dados dos usuários (LGPD) e mantenha a supervisão obrigatória de nutricionista (CFN). | Uso do Guia Alimentar para a População Brasileira, validação profissional no Portal Web e controle de privacidade. | Proibição de prescrição dietética automatizada sem validação de nutricionista habilitada. |

## 3.2. Considerações sobre a Implantação
A solução será disponibilizada em nuvem sob a marca única **Palpite** (colocada no ar pela própria cliente), dividida em duas frentes de acesso:
1. **Aplicativo Mobile:** utilizado pelos corredores cadastrados (CPF).
2. **Portal Web:** utilizado pelas nutricionistas (para editar e validar relatórios semanais) e pelas assessorias de corrida (CNPJ, para administrar o vínculo dos alunos).

Para a implantação do MVP, é necessário estruturar a base de dados do Guia Alimentar Brasileiro, o serviço de transcrição de voz (*speech-to-text*) e o controle de permissões que liga cada CNPJ aos seus respectivos CPFs. Permanecem para validação com a cliente se as nutricionistas serão fornecidas pela própria operação do Palpite ou cadastradas por cada assessoria, e como será inserido o gasto calórico de treino no MVP sem o Strava.

---

# 4. Análise Crítica do PRD e Evidências do BMAD

## 4.1. Análise Crítica do PRD `[Item 9.6]`
Após a sessão de elicitação, o grupo executou o workflow `bmad-prd` (reproduzido integralmente no **Anexo B**). Como o fato de uma informação constar no PRD gerado pelo BMAD não significa que foi validada pela cliente, o grupo analisou criticamente os requisitos acrescentados pela IA (`[ASSUMPTION]`):

| Exemplo Acrescentado pelo BMAD no PRD | Decisão do Grupo | Justificativa |
| :--- | :--- | :--- |
| **FR-06 — Campos de alergias, intolerâncias e patologias no cadastro inicial:** não foram citados na entrevista (que listou apenas altura, peso, nascimento, gênero, objetivo, onde compra e lista de compra). | **Manter como hipótese / ponto a validar com a cliente** | A sessão do BMAD evidenciou que a nutricionista não pode validar recomendações alimentares com segurança sem saber se o corredor possui alergias, intolerâncias ou condições clínicas como diabetes e hipertensão. |
| **FR-08 — Registro manual simplificado da carga de treino semanal no MVP:** premissa criada pelo BMAD para suprir a ausência do Strava. | **Manter como premissa para validar com a cliente** | Na entrevista, a cliente afirmou que é importante saber o gasto calórico do treino, mas excluiu a integração com o Strava do MVP. É necessário validar com a cliente se esse dado será inserido pelo aluno no app ou pelo treinador no portal. |
| **FR-10 e NFR-01 — Confirmação visual rápida pós-áudio e sigilo LGPD perante o CNPJ:** detalhamentos de UX e privacidade adicionados no PRD. | **Manter como hipóteses/premissas para validação** | A confirmação pós-áudio ajuda a resolver o desafio da imprecisão relatado pela cliente sem exigir digitação; o sigilo do diário alimentar perante o dono da assessoria decorre da proteção a dados sensíveis na LGPD. |
| **FR-15 — Liberação automática de "prévia do relatório" após 24h sem validação da nutricionista:** o BMAD sugeriu entregar o relatório bruto da IA ao aluno com aviso de "prévia não revisada" caso a nutricionista demorasse mais de 24h. | **Modificar** | **Justificativa:** Viola diretamente a regra informada pela cliente na entrevista (*"USER -> API - Valida -> nutri"* / *"tem que ter uma nutricionista"*) e fere as normas do CFN ao liberar recomendação nutricional de IA sem supervisão humana. **Como ficou:** Nenhum relatório é liberado ao aluno sem a validação da nutricionista no Portal Web. |
| **FR-04 — Checkout self-service B2B com cobrança recorrente e emissão automática de nota fiscal:** módulo financeiro completo sugerido pelo BMAD. | **Modificar** | **Justificativa:** Adiciona complexidade desnecessária ao MVP, cujo foco é validar treino e nutrição junto às assessorias. **Como ficou:** No MVP, o Portal Web realiza apenas o controle administrativo de ativação do CNPJ e vínculo de CPFs. |
| **FR-12 — Cálculo de índice de pegada de carbono (CO₂) por item da lista de compras no relatório semanal:** adicionado pelo BMAD a partir da menção ao mestrado da cliente. | **Descartar (do MVP)** | **Justificativa:** Embora o impacto ambiental tenha sido mencionado no contexto acadêmico inicial, a cliente delimitou explicitamente na entrevista que *"inicialmente, no MVP, a ideia é pegar treino e nutrição"* para assessorias de corrida. |
| **FR-17 — Ranking gamificado de nutrição entre corredores da mesma assessoria:** placar comparativo sugerido pela IA. | **Descartar** | **Justificativa:** Nunca foi solicitado pela cliente e contraria o propósito inclusivo/foco baixa renda do projeto, pois exporia desigualdades socioeconômicas de compra entre os alunos da assessoria. |

## 4.2. Evidências da Utilização do BMAD e Rastreabilidade `[Seções 10 e 11]`

1. **Identificação do ambiente utilizado (Item 10.1):** Google Antigravity IDE integrado ao repositório do grupo, executando o **BMAD Method `v6.12.4`** (módulos `core` e `bmm` configurados em `pt-br` em `_bmad/config.toml`). Foram utilizados os recursos `bmad-help`, `bmad-customize`, `bmad-party-mode` e `bmad-prd`.
2. **Composição da sessão e incorporação de personas (Item 10.2 e Seção 5):**
   - **Diferenciação e incorporação:** Os **agentes do BMAD** (`bmad-agent-analyst`, `bmad-agent-pm`, `bmad-agent-ux-designer`, `bmad-agent-architect`, `bmad-agent-dev`) possuem papéis próprios do método. Já as **personas de stakeholders simulados** (`belkis-cliente`, `camila-nutri`, `carlos-corredor`, `rodrigo-assessoria`) foram criadas e incorporadas ao ambiente pelo grupo por meio do arquivo de customização `_bmad/custom/bmad-party-mode.toml` (grupo `palpite-elicitacao`), validado via script `resolve_party.py`.
   - **Composição inicial vs. alterações e justificativa:** O BMAD sugeriu inicialmente os 5 agentes nativos + 4 personas (turno `02` do Anexo A). O grupo analisou criticamente a proposta (turno `03` do Anexo A) e realizou três decisões: (a) **excluiu a desenvolvedora Amelia (`bmad-agent-dev`)**, pois discussões de código e testes unitários eram prematuras na elicitação de requisitos; (b) **refinou a persona do corredor Carlos** para unir o vínculo com assessoria de corrida à restrição de orçamento/compras em atacarejo; e (c) **justificou a não inclusão de persona de Médico**, visto que exames metabólicos foram excluídos do MVP pela cliente.
3. **Registro do Party Mode, Intervenções do Grupo e Encerramento (Itens 10.3, 10.4 e 10.5):** A transcrição completa consta no **Anexo A** (e no arquivo de memória `_bmad-output/party-mode/memories/palpite-elicitacao/.memlog.md`). As intervenções ativas dos alunos estão identificadas nos turnos **`05` (Vinicius Faraco)**, **`07` (Gustavo Fernandes)**, **`09` (Eduardo Lopes)**, **`11` (Bruno Flores)** e **`13` (Bernardo Behar e Joaquim Behar — verificação final de encerramento)**.
4. **Coerência e Rastreabilidade das Informações (Seção 11):**
   - **Informações fornecidas pela cliente na entrevista:** nome *Palpite*; foco em perfil de compra, baixa renda, treino e nutrição; venda por assinatura para CNPJ de assessorias de corrida; não é *white-label* (acesso liga CNPJ a CPF); cadastro com altura, peso, nascimento, gênero, objetivo, onde compra e lista de compra; uso de *speech-to-text*; base no Guia Alimentar Brasileiro; balizador Quantidade × Compra de alimentos; validação e edição do relatório semanal por nutricionista no Portal Web; Strava, Maps e exames metabólicos fora do MVP.
   - **Informações surgidas na discussão com agentes/personas (Party Mode):** lacuna de alergias/intolerâncias no cadastro inicial (apontada pela persona Dra. Camila); conflito sobre quem custeia a nutricionista (apontado pela persona Rodrigo); confirmação visual rápida pós-áudio e relatório apoiado na lista de compras quando houver menos de 3 dias registrados na semana.
   - **Interpretações realizadas pelo próprio grupo:** preservação do histórico do CPF quando desvinculado de um CNPJ; sigilo dos dados alimentares e financeiros do aluno perante o gestor da assessoria (LGPD); retenção obrigatória do relatório até validação da nutricionista (CFN).
   - **Informações sugeridas/presumidas pela IA no PRD:** liberação automática de prévia em 24h (modificada/rejeitada pelo grupo), checkout financeiro automático no MVP (modificado pelo grupo), cálculo de pegada de CO₂ e ranking gamificado entre alunos (descartados pelo grupo).
   - **Questões que ainda necessitam de validação com a cliente:** PV01 (alocação/custo da nutricionista), PV02 (quem informa o treino semanal sem Strava no MVP), PV03 (inclusão de alergias/patologias no cadastro), PV04 (confirmação visual pós-áudio) e PV05 (limites de CPFs por plano e SLA da nutricionista).

---

# Anexo A — Registro da Sessão de Party Mode (Organizada por Rodadas)

Registro do diálogo conduzido na sala `palpite-elicitacao`. **Mary**, **John**, **Sally** e **Winston** são agentes do método BMAD; **Belkis**, **Dra. Camila**, **Carlos** e **Rodrigo** são personas simuladas para apoiar a investigação (suas falas não são decisões confirmadas da cliente real).

### 01 · Grupo (Solicitação de Proposta de Participantes – Etapa 5)
Analise o caso apresentado e proponha os agentes e/ou personas que deveriam participar de uma sessão de elicitação de requisitos. Para cada participante, indique seu papel, interesses relacionados ao sistema e contribuição esperada. Não inicie a elicitação antes que o grupo analise a proposta.

### 02 · Proposta Inicial de Composição (BMAD)
Foram sugeridos 5 agentes do método BMAD e 4 personas simuladas de stakeholders:
- **Mary (Agente BMAD – Analista de Negócios):** investigar regras de negócio B2B, vínculo CNPJ ↔ CPF, uso do Guia Alimentar Brasileiro e lacunas da entrevista.
- **John (Agente BMAD – Gerente de Produto):** delimitar prioridades e escopo do MVP (sem Strava, Maps, exames metabólicos e white-label).
- **Sally (Agente BMAD – UX Designer):** explorar a usabilidade do registro por voz (*speech-to-text*) no celular e do Portal Web da nutricionista.
- **Winston (Agente BMAD – Arquiteto):** avaliar requisitos não funcionais, LGPD, controle de acesso e integração de voz.
- **Amelia (Agente BMAD – Desenvolvedora):** detalhar implementação de código e testes automatizados.
- **Belkis (Persona simulada – Cliente/Eng. de Alimentos):** defender a visão do produto, o uso do Guia Brasileiro e o balizador Quantidade × Compra de alimentos.
- **Dra. Camila (Persona simulada – Nutricionista):** representar a validação técnica no Portal Web e a preocupação ética (CFN) com medidas caseiras imprecisas.
- **Carlos (Persona simulada – Corredor / Aluno CPF):** representar o corredor de rotina corrida e orçamento restrito que usa o app por voz.
- **Rodrigo (Persona simulada – Dono da Assessoria CNPJ):** representar a assessoria contratante que paga a assinatura e gerencia os alunos vinculados.

### 03 · Grupo (Decisão sobre a Composição)
O grupo decidiu manter Mary, John, Sally e Winston, mas **excluir a desenvolvedora Amelia** para manter o foco em requisitos e não em código. Também refinamos a persona do **Carlos** para refletir o foco em orçamento restrito/atacarejo, e registramos a decisão de **não incluir Médico** porque exames metabólicos estão fora do MVP. Com esses 8 participantes, iniciamos o Party Mode.

### 04 · Abertura do Party Mode
- **Belkis (persona):** O Palpite ajuda corredores de rua a comerem melhor usando o Guia Alimentar Brasileiro sem mudar a rotina nem estourar o orçamento. Vendemos a assinatura para o CNPJ da assessoria, vinculando o CPF de cada aluno, e o relatório semanal passa pela validação da nutricionista no Portal Web.
- **Carlos (persona):** Se eu puder cadastrar minha compra do mês e só mandar áudio falando o que comi em medida caseira sem pesar comida, eu uso!
- **Dra. Camila (persona):** Meu receio é assinar um relatório baseado em "duas escumadeiras" sem precisão e sem saber o gasto calórico do treino, já que o Strava ficou fora do MVP.
- **Rodrigo (persona):** E eu, como dono da assessoria que paga a assinatura no CNPJ, quero saber como ativo/desativo o CPF dos meus alunos e quem fornece essa nutricionista!

### 05 · Rodada 1 – Pergunta (Vinicius Faraco)
Na entrevista com a Belkis, ficou definido que o app não é white-label, mas restringe o acesso vinculando o CPF do aluno ao CNPJ da assessoria, e que todo relatório semanal precisa ser validado por uma nutricionista no Portal Web. Quero confrontar a visão do Rodrigo (Assessoria), da Dra. Camila (Nutri) e da Mary (Analista): 1) Essa nutricionista pertence à assessoria ou ao Palpite? 2) O que acontece com o histórico do aluno (CPF) se ele sair da assessoria ou ficar inadimplente? 3) Sem integração com o Strava no MVP, como exatamente o dado de treino/gasto calórico entra no sistema?

### 06 · Rodada 1 – Respostas das Personas e Agentes
- **Rodrigo (persona):** Na minha assessoria só tenho treinadores de corrida, não tenho nutricionista na folha. Para valer a pena pagar a assinatura, espero que o Palpite forneça a validação nutricional ou permita cadastrar uma parceira. E preciso de um botão no portal para inativar na hora o CPF de aluno que parou de pagar a assessoria.
- **Belkis (persona):** A ideia é justamente entregar a solução para a assessoria cuidar dos alunos, mas na entrevista realmente não detalhamos se a nutricionista é 100% da equipe do Palpite ou da assessoria.
- **Mary (agente BMAD):** Separando fatos de hipóteses: a entrevista confirma o vínculo CNPJ ↔ CPF e a validação pela nutricionista no Portal Web. Porém, quem custeia/aloca a nutricionista é uma **pendência de validação com a cliente (PV01)**. Quanto ao histórico do aluno desligado: pela LGPD, os dados pertencem ao titular (CPF); ao inativar o vínculo com o CNPJ, o acesso a novos relatórios é bloqueado, mas o histórico permanece salvo caso ele volte ou mude de assessoria.
- **Carlos (persona):** Exato, se eu trocar de assessoria não quero perder meu cadastro! E sobre o treino sem Strava: prefiro informar no app quantas vezes corri na semana ou falar no áudio.
- **Dra. Camila (persona):** Preciso ao menos da frequência e duração/quilometragem semanal aproximada para estimar o gasto calórico.
- **John (agente BMAD):** Como hipótese para o MVP sem Strava (**PV02**), propomos um registro manual simplificado da carga de treino semanal (pelo aluno no app ou pelo treinador no portal).

### 07 · Rodada 2 – Pergunta (Gustavo Fernandes)
Carlos quer mandar áudio dizendo "comi duas escumadeiras de arroz e corri 8km" sem pesar comida, mas a Dra. Camila apontou o risco técnico de validar medidas imprecisas. Pergunto para Sally (UX), Winston (Arquiteto), Belkis e Dra. Camila: como desenhamos esse fluxo de entrada (lista de compras + relato por voz) para que continue simples para o Carlos, mas dê dados suficientes baseados no Guia Alimentar Brasileiro para a nutricionista validar sem levar meia hora por aluno?

### 08 · Rodada 2 – Respostas das Personas e Agentes
- **Belkis (persona):** Na entrevista destaquei que o balizador é **Quantidade × Compra de Alimentos**! Mesmo que a medida falada no dia tenha variação, sabemos exatamente quanto de arroz, feijão, ovos e carnes a pessoa comprou para a semana/mês, e cruzamos isso com o Guia Alimentar Brasileiro.
- **Dra. Camila (persona):** Cruzando a Lista de Compras como teto com uma Tabela de Medidas Caseiras e o Guia Brasileiro, a confiabilidade melhora muito! Mas no Portal Web eu não posso ouvir dezenas de áudios: preciso receber o relatório já transcrito e calculado em tabela para apenas revisar, editar se necessário e validar.
- **Sally (agente BMAD):** Proponho como solução de UX (**PV04**): no app, logo após o Carlos falar no microfone (*speech-to-text*), aparecem cartões rápidos com os itens e medidas identificados para ele confirmar com um toque. No Portal Web, a nutricionista recebe o relatório semanal pré-calculado e revisa em poucos minutos.
- **Winston (agente BMAD):** O fluxo técnico fica: Áudio no App → *Speech-to-Text* → Mapeamento no Guia Alimentar Brasileiro → Cruzamento com Lista de Compras + Perfil/Treino → Relatório Preliminar → Edição e Validação pela nutricionista no Portal Web.

### 09 · Rodada 3 – Pergunta (Eduardo Lopes)
Quero explorar as exceções desse fluxo: 1) E se o áudio do Carlos estiver com ruído ou mencionar um alimento regional/prato pronto que não consta diretamente na base do Guia Alimentar Brasileiro? 2) E se a Dra. Camila identificar uma restrição grave (ex.: alergia, diabetes, hipertensão ou déficit calórico perigoso) e reprovar o relatório gerado pela API? 3) O que acontece se o Carlos esquecer de registrar refeições na semana ou se a nutricionista atrasar a validação semanal?

### 10 · Rodada 3 – Respostas das Personas e Agentes
- **Winston (agente BMAD):** Se o áudio tiver ruído e baixa confiança, o app pede para regravar ou ajustar o item. Se for um prato regional/composto não listado diretamente, o sistema classifica pelo grupo geral do Guia Brasileiro (*in natura*, processado, ultraprocessado) e marca como `[Item Aproximado]` para a nutricionista ver no portal.
- **Dra. Camila (persona):** O segundo ponto mostra uma **lacuna importante da entrevista (PV03)**: nas notas do cadastro constam altura, peso, nascimento, gênero, objetivo, onde compra e lista de compra, mas **não constam alergias, intolerâncias ou patologias**! Precisamos incluir isso no cadastro e permitir que eu edite/substitua qualquer meta inadequada no Portal Web.
- **Carlos (persona):** E se na correria da semana eu só registrar 3 dias de refeição, não quero perder a semana inteira!
- **John (agente BMAD):** Se houver poucos registros diários na semana, o relatório semanal se apoia na Lista de Compras cadastrada e avisa a nutricionista sobre a baixa amostragem. E se a nutricionista atrasar a revisão, o relatório aguarda em status `Em Validação` — nunca liberamos recomendação da IA sem o aceite profissional.

### 11 · Rodada 4 – Pergunta (Bruno Flores)
Winston (Arquiteto) e Mary (Analista): estamos lidando com dados pessoais (CPF, data de nascimento), hábitos de consumo/orçamento (lista de compras e local de compra) e dados sensíveis de saúde (peso, altura, alimentação). Quais são os Requisitos Não Funcionais essenciais para o MVP em termos de LGPD, segurança no isolamento entre diferentes CNPJs, usabilidade/desempenho da transcrição de voz e conformidade com o Conselho Federal de Nutricionistas (CFN)?

### 12 · Rodada 4 – Respostas das Personas e Agentes
- **Winston (agente BMAD):** Pela **LGPD**, dados de saúde e alimentação são dados sensíveis. Propomos: (1) sigilo dos dados alimentares e financeiros do aluno perante o CNPJ da assessoria (o gestor do CNPJ vê apenas o vínculo do CPF, enquanto o relatório detalhado é restrito ao aluno e à nutricionista); (2) isolamento de acesso entre diferentes CNPJs; e (3) retorno da transcrição de voz em até 5 segundos.
- **Sally (agente BMAD):** Em usabilidade, o registro por áudio deve exigir no máximo 3 toques no celular para não alterar a rotina do corredor.
- **Dra. Camila (persona):** Pelo **CFN**, todo relatório semanal liberado ao aluno deve registrar a validação e o CRN da nutricionista responsável, referenciando o Guia Alimentar Brasileiro.

### 13 · Rodada 5 – Pergunta de Encerramento (Bernardo Behar e Joaquim Behar)
Antes de encerrarmos a sessão de elicitação, queremos fazer a verificação final com todos os participantes: 1) Quais informações discutidas aqui foram apenas hipóteses/suposições da mesa e precisam ser validadas com a cliente Belkis na vida real? 2) Ficou alguma dúvida em aberto, conflito não resolvido ou exceção importante que não exploramos?

### 14 · Rodada 5 – Verificação Final e Encerramento da Roda
- **Mary (agente BMAD):** Resumo final separando os relatos da entrevista das propostas e pendências que precisam ser validadas com a cliente Belkis:
  - **Confirmado na entrevista:** venda B2B por assinatura para assessorias de corrida (CNPJ); acesso restrito por CPF (não é *white-label*); cadastro com altura, peso, nascimento, gênero, objetivo, onde compra e lista de compra; uso de *speech-to-text*; base no Guia Alimentar Brasileiro; balizador Quantidade × Compra de alimentos; relatório semanal editado e validado por nutricionista no Portal Web; Strava, Maps e exames metabólicos fora do MVP.
  - **Propostas e Pendências para validar com a cliente:**
    1. **PV01:** A nutricionista é fornecida pelo próprio Palpite (inclusa na assinatura) ou contratada/cadastrada pela assessoria (CNPJ)?
    2. **PV02:** Sem Strava no MVP, quem informa o treino/gasto calórico semanal (o aluno no app ou o treinador no portal)?
    3. **PV03:** Inclusão de campos de alergias, intolerâncias e patologias no cadastro inicial do aluno.
    4. **PV04:** Tela de confirmação rápida pós-áudio e tratamento de semanas com poucos registros diários.
    5. **PV05:** Regras de planos/limites de CPFs por CNPJ e prazo máximo para validação semanal da nutricionista.
- **John (agente BMAD):** Sessão encerrada. Todas as propostas dos agentes e personas permanecem registradas como hipóteses para validação com a cliente.

---

# Anexo B — PRD Completo Gerado pelo BMAD (`bmad-prd`)

Reprodução integral do documento gerado pelo workflow `bmad-prd` em `_bmad-output/planning-artifacts/prd-palpite/prd.md` (os itens marcados com `[ASSUMPTION]` foram analisados criticamente pelo grupo na Seção 4.1):

```yaml
title: "Product Requirements Document (PRD) – Palpite (MVP)"
project: "Palpite"
status: "final"
created: "2026-11-11"
updated: "2026-11-11"
workflow: "bmad-prd"
language: "pt-br"
```

### 1. Visão Geral e Propósito do Produto
O **Palpite** é uma plataforma *FoodTech* (Aplicativo Mobile + Portal Web + API de Análise Nutricional) voltada à orientação alimentar acessível, baseada no perfil de compra, orçamento e rotina do consumidor, utilizando como referencial técnico oficial o **Guia Alimentar para a População Brasileira** (Ministério da Saúde) e tabelas nacionais de composição de alimentos.
Em seu **Produto Mínimo Viável (MVP)**, o sistema opera no modelo **B2B2C por assinatura**, comercializado para **Assessorias de Corrida (CNPJ)**. Os alunos corredores (**CPF**) vinculados a uma assessoria ativa utilizam o aplicativo móvel para registrar seu perfil, sua lista de compras e suas refeições (com suporte a voz / *speech-to-text* em medidas caseiras). A API do Palpite cruza esses dados com o desgaste dos treinos e gera um **relatório e metas semanais preliminares**, os quais são obrigatoriamente revisados, editados quando necessário e validados por uma **Nutricionista** em um Portal Web antes de serem disponibilizados ao corredor.

### 2. Objetivos e Métricas de Sucesso do MVP
- **Objetivo de Negócio:** Viabilizar a contratação por assinatura B2B por assessorias de corrida de rua, oferecendo acompanhamento nutricional acessível e integrado à rotina dos alunos.
- **Objetivo do Usuário (Corredor):** Melhorar a alimentação e o rendimento esportivo aproveitando os alimentos que já compra em sua rotina e dentro do seu orçamento, sem necessidade de pesar alimentos.
- **Objetivo Técnico/Profissional (Nutricionista):** Validar relatórios semanais pré-estruturados com agilidade e respaldo ético (CFN), mitigando a imprecisão de medidas caseiras por meio do balizador de compras da semana/mês.
- **Métricas de Sucesso Sugeridas `[ASSUMPTION]`:** Taxa de adesão semanal dos corredores cadastrados (meta: >= 70%); tempo médio de revisão e validação do relatório semanal pela nutricionista no Portal Web (meta: <= 5 minutos por aluno); retenção mensal das assessorias contratantes (CNPJ).

### 3. Escopo do MVP vs. Fora de Escopo
- **Dentro do Escopo (MVP):** Controle de acesso vinculando CNPJ (Assessoria) a CPFs autorizados (Alunos) sob a marca *Palpite* (não *white-label*); cadastro de perfil, lista de compras e restrições `[ASSUMPTION]`; registro alimentar por voz (*speech-to-text*) em medidas caseiras; balizamento Quantidade × Compra de Alimentos + Guia Alimentar Brasileiro; geração de Relatório e Metas Semanais pela API; Portal Web para revisão, edição e validação pela nutricionista e gestão de CPFs pelo CNPJ.
- **Fora do Escopo do MVP:** Customização *white-label*; integração com **Strava** e **Google Maps**; módulo de **exames metabólicos / laboratoriais**.

### 4. Jornadas de Usuário (User Journeys)
- **UJ-01 (Corredor – Carlos):** Realiza login vinculado ao CNPJ; informa altura, peso, nascimento, gênero, objetivo, onde compra, lista de compras e alergias `[ASSUMPTION]`; grava áudio das refeições em medidas caseiras e confirma os cartões transcritos `[ASSUMPTION]`; recebe ao final da semana o relatório e metas validados pela nutricionista.
- **UJ-02 (Nutricionista – Dra. Camila):** Acessa fila de relatórios no Portal Web; analisa comparativo entre consumo, lista de compras e Guia Alimentar Brasileiro; edita recomendações se necessário e valida com seu CRN.
- **UJ-03 (Gestor CNPJ – Rodrigo):** Acessa o Portal Web; cadastra ou inativa CPFs de alunos da assessoria e acompanha indicadores gerais de adesão sem visualizar dados íntimos protegidos pela LGPD `[ASSUMPTION]`.

### 5. Requisitos Funcionais (FRs)
- **FR-01 (Controle de Acesso Vinculado):** Permitir login no aplicativo móvel apenas para usuários cujo CPF esteja ativo sob o CNPJ de uma assessoria assinante.
- **FR-02 (Gestão de CPFs pelo CNPJ):** Permitir no Portal Web que o administrador do CNPJ inclua, consulte e inative CPFs de alunos vinculados.
- **FR-03 (Preservação de Histórico do CPF) `[ASSUMPTION]`:** Ao inativar um CPF, suspender acesso a novos relatórios preservando o histórico sob titularidade do usuário.
- **FR-04 (Checkout Self-Service de Faturamento B2B via Cartão/Pix) `[ASSUMPTION]`:** Módulo financeiro automatizado com cobrança recorrente e emissão automática de nota fiscal.
- **FR-05 (Cadastro de Perfil do Corredor):** Coletar nome, CPF, data de nascimento, gênero, altura, peso, objetivo e local onde realiza compras.
- **FR-06 (Cadastro de Alergias e Restrições Clínicas) `[ASSUMPTION]`:** Incluir campos obrigatórios para declaração de alergias alimentares, intolerâncias e patologias conhecidas.
- **FR-07 (Registro de Lista de Compras e Orçamento):** Permitir informar e atualizar a lista de compras de alimentos e quantidades adquiridas no período.
- **FR-08 (Informação de Volume/Gasto de Treino Semanal no MVP) `[ASSUMPTION]`:** Permitir registro manual simplificado da carga de treino semanal na ausência do Strava no MVP.
- **FR-09 (Entrada de Refeições por Voz):** Disponibilizar captura de áudio com conversão *speech-to-text* para relatar alimentos consumidos e medidas caseiras.
- **FR-10 (Confirmação Visual de Medidas Caseiras) `[ASSUMPTION]`:** Exibir os alimentos e medidas identificados após a transcrição para confirmação rápida pelo usuário.
- **FR-11 (Motor de Comparação com o Guia Alimentar Brasileiro):** Processar os registros da semana, balizados pela quantidade da Lista de Compras e pelo perfil/treino, comparando com o Guia Alimentar Brasileiro.
- **FR-12 (Cálculo de Índice de Pegada Ecológica e Carbono da Cesta de Compras) `[ASSUMPTION]`:** Exibir score numérico de emissão de CO₂ equivalente para cada item da lista de compras.
- **FR-13 (Geração do Relatório Semanal Preliminar – "O Palpite"):** Consolidar semanalmente a análise nutricional e sugerir metas semanais com status `Aguardando Validação`.
- **FR-14 (Edição e Validação Obrigatória pela Nutricionista):** Permitir no Portal Web que a nutricionista revise, edite e aprove o relatório semanal registrando seu CRN.
- **FR-15 (Liberação de Prévia Automática após 24h sem Validação) `[ASSUMPTION]`:** Liberar automaticamente a versão preliminar gerada pela IA caso a nutricionista não valide em até 24 horas.
- **FR-16 (Visualização do Relatório e Metas no App):** Exibir ao corredor o relatório semanal consolidado e as metas após validação da nutricionista.
- **FR-17 (Ranking Gamificado de Nutrição entre Corredores da Assessoria) `[ASSUMPTION]`:** Exibir placar semanal comparando a pontuação alimentar de todos os corredores do mesmo CNPJ.

### 6. Requisitos Não Funcionais (NFRs)
- **NFR-01 (Privacidade e Conformidade com a LGPD) `[ASSUMPTION]`:** Classificar dados de saúde, alimentação e orçamento como sensíveis, vedando acesso detalhado pelo gestor do CNPJ.
- **NFR-02 (Isolamento de Dados Multi-Tenant):** Garantir isolamento lógico estrito entre diferentes CNPJs cadastrados.
- **NFR-03 (Desempenho do Speech-to-Text) `[ASSUMPTION]`:** Retornar a transcrição do áudio de refeição em até 5 segundos.
- **NFR-04 (Usabilidade e Baixa Fricção):** Exigir no máximo 3 interações na tela principal para registro por voz sem alterar a rotina.
- **NFR-05 (Conformidade Ética / CFN):** Exigir identificação da nutricionista validadora e referência ao Guia Alimentar Brasileiro em todo relatório liberado.
