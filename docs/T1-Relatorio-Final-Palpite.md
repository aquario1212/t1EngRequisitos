# Documento de Visão e Escopo

**Projeto Palpite**  
**Preparado por:** Bernardo Behar, Bruno Flores, Eduardo Lopes, Gustavo Fernandes, Joaquim Behar e Vinicius Faraco  
**Curso:** Engenharia de Software  
**Turma:** 310 (Prof. Azriel)  
**Data de criação:** 19/10/2026

---

## Sumário

| Seção | Página |
| :--- | ---: |
| **1. Requisitos de Negócio** | 2 |
| &nbsp;&nbsp; 1.1. Background | 2 |
| &nbsp;&nbsp; 1.2. Oportunidades | 2 |
| &nbsp;&nbsp; 1.3. Questões preparadas para a reunião com o cliente e Métricas de Sucesso | 3 |
| &nbsp;&nbsp; 1.4. Declaração de Visão | 4 |
| &nbsp;&nbsp; 1.5. Pressupostos e Dependências | 4 |
| **2. Escopo e Limitações** | 4 |
| &nbsp;&nbsp; 2.1. Principais Funcionalidades | 5 |
| &nbsp;&nbsp; 2.2. Escopo Inicial | 10 |
| **3. Contexto** | 10 |
| &nbsp;&nbsp; 3.1. Perfil dos Stakeholders | 10 |
| &nbsp;&nbsp; 3.2. Considerações sobre a Implantação | 12 |
| **4. Análise Crítica do PRD e Evidências do BMAD** | 12 |
| &nbsp;&nbsp; 4.1. Análise Crítica do PRD | 12 |
| &nbsp;&nbsp; 4.2. Evidências da Utilização do BMAD e Rastreabilidade | 14 |
| **Anexo A — Registro da Sessão de Party Mode (Organizada por Rodadas)** | 16 |
| **Anexo B — PRD Completo Gerado pelo BMAD** | 21 |

---

## Histórico de Revisões

| Nome | Data | Motivo da Mudança | Versão |
| :--- | :--- | :--- | :--- |
| Bernardo Behar, Bruno Flores, Joaquim Behar | 19/10/2026 | Roteiro e entrevista presencial com a cliente Belkis | 0.1 |
| Gustavo Fernandes, Vinicius Faraco | 11/11/2026 | Configuração do BMAD, condução do Party Mode e geração/análise do PRD | 0.2 |
| Eduardo Lopes, Vinicius Faraco | 11/11/2026 | Modelagem (Diagrama e Casos de Uso, Mapa Mental, Visão e Stakeholders) | 0.3 |
| Eduardo Lopes, Gustavo Fernandes, Vinicius Faraco | 11/11/2026 | Revisão geral e consolidação do documento final | 1.0 |
| Gustavo Fernandes | 23/11/2026 | Casos de uso com uma ação cada (UC01–UC10): diagrama, eventos, detalhamentos e rastreabilidade | 1.1 |

---

# 1. Requisitos de Negócio

## 1.1. Background
O projeto **Palpite** surgiu a partir da pesquisa de mestrado em Gestão de Negócios da cliente **Belkis** (Engenheira de Alimentos) sobre como o perfil de compra de alimentos impacta a saúde e o meio ambiente. Observou-se que muitos consumidores — especialmente de baixa renda ou com orçamento restrito — não possuem uma boa nutrição não apenas por falta de recursos financeiros, mas por desconhecimento sobre os nutrientes do que já compram ou porque listas passadas por nutricionistas costumam ser caras e fora da rotina.

Para o recorte inicial do produto (MVP), a cliente escolheu focar em **corredores de rua** vinculados a **assessorias de corrida**, que muitas vezes treinam sem alimentação adequada. O sistema utiliza o **Guia Alimentar para a População Brasileira** (governo federal) como base técnica, cruzando o perfil da pessoa, sua lista/quantidade de compras e o gasto calórico dos treinos para gerar relatórios semanais validados por uma nutricionista.

O mapa mental reúne os pontos levantados na entrevista e no Party Mode. As hipóteses e pendências aparecem na seção 4.2.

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

## 1.3. Questões preparadas para a reunião com o cliente e Métricas de Sucesso

### Roteiro de questões para a entrevista

**Questões preparadas antes da entrevista**

1. **Propósito e Problema:** Qual é o problema central que o projeto (*Palpite*) busca resolver e qual foi a motivação para criá-lo?
2. **Público-Alvo e Usuários:** Quem são os usuários diretos do sistema e qual é o perfil socioeconômico e comportamental deles?
3. **Modelo de Negócio:** Como o produto será comercializado? Será vendido diretamente ao consumidor final (B2C) ou para empresas/organizações (B2B)?
4. **Funcionalidades Principais:** Quais são as funcionalidades essenciais que precisam estar presentes na primeira versão (MVP) do aplicativo mobile e do portal web?
5. **Dados de Entrada:** Quais informações o usuário precisa fornecer no cadastro inicial e no acompanhamento semanal?
6. **Base Técnica e Regras de Negócio:** Como o sistema analisa a alimentação do usuário? Existe alguma referência oficial ou regulamentação utilizada como base técnica?
7. **Fora de Escopo (Limitações):** O que já foi pensado para o futuro do produto, mas **não** entrará no MVP?
8. **Integrações:** O sistema precisará se integrar a outros aplicativos ou serviços externos (como aplicativos de corrida ou mapas)?


**Questões adicionais surgidas durante a entrevista**

9. **Esclarecimento sobre White-Label vs. Controle de Acesso Restrito:** Inicialmente foi mencionado o termo *white-label* para as assessorias de corrida. Cada assessoria terá um aplicativo com sua própria marca, ou será um único aplicativo *Palpite* com controle de acesso?
   - *Síntese da resposta:* Esclareceu-se que **não será white-label**. A cliente colocará o sistema no ar com a marca *Palpite*, porém cada CNPJ (assessoria) estará vinculado a uma lista de CPFs (alunos cadastrados), de modo que apenas pessoas autorizadas pela assessoria terão acesso.
10. **Validação Profissional (Papel da Nutricionista):** Como garantir que a orientação nutricional gerada pelo sistema tenha respaldo técnico e legal?
    - *Síntese da resposta:* O sistema gera uma análise preliminar semanal (o "palpite" de o que consome vs. o que deveria consumir segundo o Guia Alimentar Brasileiro), e essa análise passa obrigatoriamente por uma **nutricionista** em um Portal Web, que pode editar e validar o relatório antes de ser entregue ao corredor.
11. **Precisão das Medidas e Entrada por Voz (*Speech-to-Text*):** Como o usuário vai registrar o que comeu sem precisar mudar sua rotina, e qual o maior desafio identificado?
    - *Síntese da resposta:* A cliente deseja entrada por voz (*speech-to-text*) para o usuário relatar o que comeu e as medidas caseiras, cruzando isso com a lista/quantidade de compras de alimentos da semana. O grande desafio apontado pela cliente é **passar credibilidade técnica para algo que não tem precisão exata na entrada (medida da comida)**.
12. **Relação com o Treino, Gasto Calórico e Exames Metabólicos:** Como os dados de treino da assessoria e exames laboratoriais entram no sistema?
    - *Síntese da resposta:* Saber o treino / gasto calórico semanal é um balizador importante junto com a compra de alimentos. Porém, integrações automáticas com **Strava e Google Maps** e a **estrutura para exames metabólicos/médicos** ficam **fora do MVP**.

### Métricas de Sucesso
Ainda não foram acordadas metas numéricas com a cliente na entrevista. Como indicadores a validar com a cliente, o grupo sugere investigar: (a) taxa de adesão semanal dos alunos vinculados no registro de compras e refeições por voz; (b) tempo gasto pela nutricionista para revisar e validar cada relatório semanal no portal; e (c) retenção das assessorias de corrida assinantes (CNPJ).

## 1.4. Declaração de Visão

> **Para** corredores de rua atendidos por assessorias de corrida (com foco em pessoas de rotina corrida e orçamento restrito),  
> **Cujo** rendimento no treino e saúde são prejudicados pela falta de conhecimento nutricional sobre o que compram e pela dificuldade de seguir dietas caras,  
> **O Palpite** é um aplicativo móvel integrado a um portal web para nutricionistas e assessorias,  
> **Que** analisa o perfil do consumidor, sua lista de compras e relatos por voz com base no Guia Alimentar Brasileiro, emitindo relatórios e metas semanais validados por uma nutricionista sem mudar a rotina da pessoa,  
> **Diferentemente de** dietas tradicionais desconectadas do orçamento ou aplicativos que exigem pesagem rigorosa sem acompanhamento profissional vinculado à assessoria,  
> **O nosso produto** oferece orientação nutricional prática, acessível e validada, comercializada por assinatura para o CNPJ das assessorias de corrida.

## 1.5. Pressupostos e Dependências
- **LGPD (Lei Geral de Proteção de Dados):** O sistema trata CPF, dados antropométricos (altura, peso, nascimento, gênero), hábitos de compra/orçamento e alimentação. Na sessão do BMAD, estabeleceu-se como premissa para validação que a assessoria (CNPJ) gerencia apenas o vínculo ativo/inativo do CPF, sem acessar os detalhes alimentares e financeiros íntimos do aluno, que ficam restritos ao próprio aluno e à nutricionista.
- **CFN (Conselho Federal de Nutricionistas):** Conforme relatado pela cliente (*"tem que ter uma nutricionista"* / *"USER -> API - Valida -> nutri"*), o relatório gerado pela API deve ser validado (e editado quando necessário) por uma nutricionista no Portal Web antes de chegar ao aluno.
- **Guia Alimentar para a População Brasileira:** Dependência da base oficial de alimentação e nutrientes do governo federal para comparação com o perfil do usuário.
- **Tecnologia Speech-to-Text:** Dependência de serviço de reconhecimento de voz para transcrição do relato alimentar e medidas caseiras.

---

# 2. Escopo e Limitações

| Elemento | Descrição |
| :--- | :--- |
| **Propósito** | Resolver a inadequação alimentar de corredores de rua por meio de orientação nutricional acessível, baseada no perfil de compra, orçamento, rotina e no Guia Alimentar Brasileiro, com validação de nutricionista. |
| **É** | Uma plataforma *FoodTech* composta por Aplicativo Mobile (para o corredor) e Portal Web (para nutricionista e CNPJ da assessoria), comercializada por assinatura B2B para assessorias de corrida. |
| **Não é** | **Não é um serviço white-label** (retificado pela cliente na entrevista); não é um app B2C aberto a usuários sem vínculo com assessoria cadastrada; não substitui a validação humana da nutricionista. |
| **Faz** | Vincula CPFs de alunos ao CNPJ da assessoria; coleta perfil (altura, peso, nascimento, gênero, objetivo, onde compra e lista de compras); registra alimentação por voz (*speech-to-text*); compara consumo com o Guia Brasileiro usando a compra como balizador; gera relatório e metas semanais que a nutricionista edita e valida no portal. |
| **Não faz** | **Fora do escopo do MVP:** não realiza integração com **Strava** nem **Google Maps**; não possui estrutura para **exames metabólicos/médicos**; não exige pesar alimentos nem altera a rotina do usuário. |

## 2.1. Principais Funcionalidades
- **Controle de acesso CNPJ ↔ CPF:** Vincular e limitar o acesso ao aplicativo apenas aos alunos (CPFs) cadastrados por uma assessoria de corrida assinante (CNPJ).
- **Cadastro de perfil e lista de compras:** Coletar altura, peso, data de nascimento, gênero, objetivo, onde compra e a lista/quantidade de compras de alimentos.
- **Registro alimentar por voz e treino:** Permitir que o corredor informe o que comeu e as medidas caseiras por áudio (*speech-to-text*), além das informações semanais de treino/gasto calórico. Quem informa esses dados é uma hipótese a validar (PV02).
- **Análise pelo Guia Brasileiro e geração de relatório semanal:** Cruzar perfil, compras (balizador) e consumo com o Guia Alimentar Brasileiro para gerar o "palpite" (relatório preliminar e metas semanais).
- **Edição e validação pela nutricionista no Portal Web:** Permitir que a nutricionista revise, edite e valide o relatório semanal antes de disponibilizá-lo ao aluno no aplicativo.

```mermaid
flowchart LR
    Assessoria(["Assessoria (CNPJ)"])
    Corredor(["Corredor (CPF)"])
    Nutri(["Nutricionista"])
    Voz["«serviço externo» Transcrição de voz"]

    subgraph Palpite ["Palpite"]
        UC01(["UC01: Vincular aluno à assessoria"])
        UC02(["UC02: Inativar vínculo do aluno"])
        UC03(["UC03: Cadastrar perfil"])
        UC04(["UC04: Cadastrar lista de compras"])
        UC05(["UC05: Registrar refeição por voz"])
        UC06(["UC06: Informar treino semanal"])
        UC07(["UC07: Revisar relatório semanal"])
        UC08(["UC08: Editar metas semanais"])
        UC09(["UC09: Validar relatório semanal"])
        UC10(["UC10: Consultar relatório semanal"])
    end

    Assessoria --- UC01
    Assessoria --- UC02
    Corredor --- UC03
    Corredor --- UC04
    Corredor --- UC05
    Corredor --- UC06
    Corredor --- UC10
    Voz --- UC05
    Nutri --- UC07
    Nutri --- UC08
    Nutri --- UC09
    UC08 -.->|«extend»| UC07
```

### Diagrama de Contexto de Trabalho

O diagrama mostra os participantes e o serviço externo que trocam informações com o Palpite. A origem do dado de treino permanece em validação (PV02).

```mermaid
flowchart LR
    A["Assessoria (CNPJ)"] <-->|CPFs e status do vínculo| P["Palpite"]
    C["Corredor (CPF)"] <-->|Perfil, compras, áudio e relatório validado| P
    N["Nutricionista"] <-->|Relatório preliminar, edição e validação| P
    V["Serviço de transcrição"] <-->|Áudio e transcrição| P
```

### Eventos de Negócio e Fluxos de Entrada e Saída

| Evento | Origem | Entrada para o Palpite | Saída do Palpite | Caso de uso |
| :--- | :--- | :--- | :--- | :--- |
| Assessoria inclui um aluno | Gestor da assessoria | CPF do aluno | Vínculo ativo ou erro de cadastro | UC01 |
| Assessoria inativa um aluno | Gestor da assessoria | CPF do aluno vinculado | Vínculo inativo e acesso suspenso | UC02 |
| Corredor cadastra ou atualiza seu perfil | Corredor | Dados de perfil | Confirmação de registro ou pedido de correção | UC03 |
| Corredor cadastra ou atualiza sua lista de compras | Corredor | Itens e quantidades | Confirmação de registro ou pedido de correção | UC04 |
| Corredor registra uma refeição por voz | Corredor e serviço de transcrição | Áudio do corredor e texto devolvido pelo serviço | Registro salvo ou solicitação de nova gravação | UC05 |
| Dados de treino da semana são informados | Corredor ou treinador (PV02) | Carga semanal de treino | Registro disponível para análise semanal | UC06 |
| Semana é encerrada e o relatório é revisado | Ciclo semanal e nutricionista | Registros da semana | Relatório preliminar para revisão | UC07 |
| Nutricionista ajusta as metas da semana | Nutricionista | Metas e recomendações editadas | Relatório com metas atualizadas | UC08 |
| Nutricionista valida o relatório | Nutricionista | Decisão de validação | Relatório liberado no app | UC09 |
| Corredor consulta o relatório da semana | Corredor | Semana selecionada | Relatório e metas validados ou status de espera | UC10 |

### Detalhamento dos Casos de Uso

#### UC01 — Vincular aluno à assessoria
- **Nome:** UC01 — Vincular aluno à assessoria
- **Objetivo:** Permitir que a assessoria (CNPJ) libere o acesso de um aluno (CPF) ao aplicativo.
- **Atores envolvidos:** Gestor da assessoria de corrida (CNPJ).
- **Pré-condições:** Assessoria com assinatura ativa e gestor autenticado no Portal Web.
- **Fluxo principal:** O gestor informa o CPF do aluno e ativa o vínculo; o sistema valida o CPF, associa-o ao CNPJ e libera o acesso do aluno no aplicativo móvel.
- **Fluxos alternativos e/ou de exceção:** *Exceção (CPF inválido ou duplicado):* se o CPF for inválido ou já estiver ativo no CNPJ, o sistema impede o cadastro e informa o erro.
- **Pós-condições:** Vínculo CNPJ ↔ CPF ativo e acesso do aluno liberado.

#### UC02 — Inativar vínculo do aluno
- **Nome:** UC02 — Inativar vínculo do aluno
- **Objetivo:** Permitir que a assessoria suspenda o acesso de um aluno que saiu da assessoria ou ficou inadimplente.
- **Atores envolvidos:** Gestor da assessoria de corrida (CNPJ).
- **Pré-condições:** Gestor autenticado no Portal Web e CPF com vínculo ativo (UC01).
- **Fluxo principal:** O gestor seleciona o aluno e inativa o vínculo; o sistema suspende o acesso a novos relatórios e preserva o histórico do titular (hipótese discutida no BMAD).
- **Fluxos alternativos e/ou de exceção:** Não identificados na elicitação do T1.
- **Pós-condições:** Vínculo inativo, acesso a novos relatórios suspenso e histórico preservado.

#### UC03 — Cadastrar perfil
- **Nome:** UC03 — Cadastrar perfil
- **Objetivo:** Coletar os dados pessoais, antropométricos e os hábitos de compra do corredor.
- **Atores envolvidos:** Corredor / Aluno (CPF).
- **Pré-condições:** CPF vinculado e ativo em uma assessoria assinante (UC01).
- **Fluxo principal:** O corredor faz login no aplicativo e informa altura, peso, data de nascimento, gênero, objetivo e onde costuma comprar (além de eventuais alergias/restrições, hipótese PV03); o sistema valida e salva o perfil.
- **Fluxos alternativos e/ou de exceção:** *Exceção (Campos obrigatórios ausentes ou inválidos):* se faltar informação essencial (como peso ou altura), o sistema solicita o preenchimento antes de concluir.
- **Pós-condições:** Perfil do consumidor armazenado para o cálculo nutricional.

#### UC04 — Cadastrar lista de compras
- **Nome:** UC04 — Cadastrar lista de compras
- **Objetivo:** Registrar os alimentos comprados e suas quantidades, usados como balizador semanal.
- **Atores envolvidos:** Corredor / Aluno (CPF).
- **Pré-condições:** Corredor autenticado e com perfil cadastrado (UC03).
- **Fluxo principal:** O corredor informa os itens da sua lista de compras com as quantidades; o sistema valida e salva a lista como balizador da semana.
- **Fluxos alternativos e/ou de exceção:**
  - *Alternativo (Atualização semanal da lista):* nas semanas seguintes, o corredor reaproveita a lista anterior e edita apenas os itens/quantidades que mudaram.
  - *Exceção (Lista ausente):* se a lista não for informada, o sistema solicita o preenchimento antes de concluir.
- **Pós-condições:** Lista de compras armazenada para o cálculo nutricional.

#### UC05 — Registrar refeição por voz
- **Nome:** UC05 — Registrar refeição por voz
- **Objetivo:** Permitir que o corredor registre o que comeu, em medidas caseiras, por comando de voz (*speech-to-text*), sem alterar sua rotina.
- **Atores envolvidos:** Corredor / Aluno (CPF) e «serviço externo» de transcrição de voz.
- **Pré-condições:** Corredor autenticado e com perfil e lista de compras cadastrados (UC03 e UC04).
- **Fluxo principal:** O corredor grava o áudio da refeição; o serviço de *speech-to-text* devolve a transcrição; o Palpite identifica os alimentos e o corredor confirma os itens (hipótese PV04); o sistema salva o registro.
- **Fluxos alternativos e/ou de exceção:**
  - *Alternativo (Correção rápida pós-áudio):* se algum item transcrito estiver incorreto, o corredor ajusta o item ou regrava antes de salvar.
  - *Exceção (Áudio incompreensível ou alimento não catalogado):* se a transcrição falhar por ruído, o sistema solicita nova gravação. Para pratos sem correspondência na base, o BMAD propôs classificar o item pela categoria alimentar e sinalizá-lo para a nutricionista; esse tratamento ainda requer validação.
- **Pós-condições:** Refeição registrada para a análise semanal.

#### UC06 — Informar treino semanal
- **Nome:** UC06 — Informar treino semanal
- **Objetivo:** Registrar a carga semanal de treino usada no cálculo do gasto calórico, já que o Strava está fora do MVP.
- **Atores envolvidos:** Corredor / Aluno (CPF). Se o dado será informado pelo corredor ou pelo treinador ainda está em validação (PV02).
- **Pré-condições:** Corredor autenticado e com vínculo ativo.
- **Fluxo principal:** O corredor informa a carga de treino da semana; o sistema salva o registro para a análise semanal.
- **Fluxos alternativos e/ou de exceção:** Não identificados na elicitação; dependem da resposta à PV02.
- **Pós-condições:** Carga semanal de treino registrada para a análise semanal.

#### UC07 — Revisar relatório semanal
- **Nome:** UC07 — Revisar relatório semanal
- **Objetivo:** Permitir que a nutricionista analise no Portal Web o relatório preliminar ("palpite") gerado pela API.
- **Atores envolvidos:** Nutricionista.
- **Pré-condições:** Fechamento semanal dos dados do corredor; nutricionista autenticada no Portal Web.
- **Fluxo principal:** A API cruza o perfil, o gasto calórico de treino, a quantidade × lista de compras (balizador) e os relatos por voz com o **Guia Alimentar para a População Brasileira** e gera o relatório preliminar; a nutricionista abre o relatório e analisa os dados. Se as metas precisarem de ajuste, ela edita as metas (UC08).
- **Fluxos alternativos e/ou de exceção:** *Exceção (Baixa amostragem na semana ou risco nutricional):* se o aluno registrou poucos dias (hipótese PV04) ou apresenta déficit calórico incompatível com o treino, a nutricionista baseia a orientação na lista de compras declarada e ajusta as metas (UC08).
- **Pós-condições:** Relatório revisado e pronto para validação (UC09).

#### UC08 — Editar metas semanais
- **Nome:** UC08 — Editar metas semanais («extend» de UC07)
- **Objetivo:** Permitir que a nutricionista ajuste as recomendações e metas semanais do relatório preliminar.
- **Atores envolvidos:** Nutricionista.
- **Pré-condições:** Relatório em revisão (UC07) com metas que precisam de ajuste (ponto de extensão).
- **Fluxo principal:** A nutricionista edita as recomendações/metas semanais e salva; o sistema atualiza o relatório.
- **Fluxos alternativos e/ou de exceção:** *Alternativo (Baixa amostragem ou risco nutricional):* a nutricionista reescreve a meta com base na lista de compras declarada e adiciona um alerta nutricional.
- **Pós-condições:** Relatório com metas atualizadas, ainda pendente de validação (UC09).

#### UC09 — Validar relatório semanal
- **Nome:** UC09 — Validar relatório semanal
- **Objetivo:** Garantir que só relatórios aprovados pela nutricionista cheguem ao corredor.
- **Atores envolvidos:** Nutricionista.
- **Pré-condições:** Relatório revisado (UC07), com ou sem edição de metas (UC08).
- **Fluxo principal:** A nutricionista confirma a validação; o sistema marca o relatório como validado e o libera no app do aluno.
- **Fluxos alternativos e/ou de exceção:** *Alternativo (Validação sem necessidade de edição):* se a análise preliminar da API estiver adequada, a nutricionista valida o relatório logo após a revisão, sem passar pelo UC08.
- **Pós-condições:** Relatório semanal validado e liberado para consulta no app (UC10).

#### UC10 — Consultar relatório semanal
- **Nome:** UC10 — Consultar relatório semanal
- **Objetivo:** Permitir que o corredor consulte no aplicativo sua análise nutricional semanal validada e as metas da próxima semana.
- **Atores envolvidos:** Corredor / Aluno (CPF).
- **Pré-condições:** Corredor autenticado e com vínculo ativo; o conteúdo exige relatório validado (UC09).
- **Fluxo principal:** O corredor seleciona a semana e visualiza o comparativo entre o que consumiu e o recomendado pelo Guia Alimentar Brasileiro para seu perfil/treino, com as metas validadas pela nutricionista.
- **Fluxos alternativos e/ou de exceção:** *Exceção (Relatório pendente de validação):* o aplicativo exibe "Aguardando validação da nutricionista" e não libera o relatório bruto da API sem revisão humana.
- **Pós-condições:** O aplicativo exibe o relatório e as metas validados ou o status de espera.

## 2.2. Escopo Inicial
A versão inicial (**MVP**) contempla exclusivamente o foco em **treino e nutrição para assessorias de corrida**:
- Login restrito por vínculo entre o CNPJ da assessoria e o CPF do aluno (sem *white-label*);
- Cadastro no aplicativo (altura, peso, nascimento, gênero, objetivo, onde compra e lista de compras);
- Registro alimentar usando *speech-to-text* e cálculo balizado por Quantidade × Compra de alimentos e pelo Guia Alimentar Brasileiro;
- Portal Web para a nutricionista editar e validar os relatórios semanais e para o CNPJ gerenciar seus alunos.

Ficam **fora do escopo inicial (MVP)**: integração com Strava e Google Maps, estrutura para exames metabólicos/médicos e customização *white-label*.

---

# 3. Contexto

## 3.1. Perfil dos Stakeholders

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

## 4.1. Análise Crítica do PRD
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

## 4.2. Evidências da Utilização do BMAD e Rastreabilidade

1. **Identificação do ambiente utilizado:** Google Antigravity IDE integrado ao repositório do grupo, executando o **BMAD Method `v6.12.4`** (módulos `core` e `bmm` configurados em `pt-br` em `_bmad/config.toml`). Foram utilizados os recursos `bmad-help`, `bmad-customize`, `bmad-party-mode` e `bmad-prd`.
2. **Composição da sessão e incorporação de personas:**
   - **Diferenciação e incorporação:** Os **agentes do BMAD** (`bmad-agent-analyst`, `bmad-agent-pm`, `bmad-agent-ux-designer`, `bmad-agent-architect`, `bmad-agent-dev`) possuem papéis próprios do método. Já as **personas de stakeholders simulados** (`belkis-cliente`, `camila-nutri`, `carlos-corredor`, `rodrigo-assessoria`) foram criadas e incorporadas ao ambiente pelo grupo por meio do arquivo de customização `_bmad/custom/bmad-party-mode.toml` (grupo `palpite-elicitacao`), validado via script `resolve_party.py`.
   - **Composição inicial vs. alterações e justificativa:** O BMAD sugeriu inicialmente os 5 agentes nativos + 4 personas (turno `02` do Anexo A). O grupo analisou criticamente a proposta (turno `03` do Anexo A) e realizou três decisões: (a) **excluiu a desenvolvedora Amelia (`bmad-agent-dev`)**, pois discussões de código e testes unitários eram prematuras na elicitação de requisitos; (b) **refinou a persona do corredor Carlos** para unir o vínculo com assessoria de corrida à restrição de orçamento/compras em atacarejo; e (c) **justificou a não inclusão de persona de Médico**, visto que exames metabólicos foram excluídos do MVP pela cliente.
3. **Registro do Party Mode, Intervenções do Grupo e Encerramento:** O **Anexo A** apresenta o registro da sessão de 11/11/2026, organizado por rodadas. O arquivo de memória `_bmad-output/party-mode/memories/palpite-elicitacao/.memlog.md` resume decisões e pendências. As intervenções ativas dos alunos estão identificadas nos turnos **`05` (Vinicius Faraco)**, **`07` (Gustavo Fernandes)**, **`09` (Eduardo Lopes)**, **`11` (Bruno Flores)** e **`13` (Bernardo Behar e Joaquim Behar — verificação final de encerramento)**.
4. **Coerência e Rastreabilidade das Informações:**
   - **Informações fornecidas pela cliente na entrevista:** nome *Palpite*; foco em perfil de compra, baixa renda, treino e nutrição; venda por assinatura para CNPJ de assessorias de corrida; não é *white-label* (acesso liga CNPJ a CPF); cadastro com altura, peso, nascimento, gênero, objetivo, onde compra e lista de compra; uso de *speech-to-text*; base no Guia Alimentar Brasileiro; balizador Quantidade × Compra de alimentos; validação e edição do relatório semanal por nutricionista no Portal Web; Strava, Maps e exames metabólicos fora do MVP.
   - **Informações surgidas na discussão com agentes/personas (Party Mode):** lacuna de alergias/intolerâncias no cadastro inicial (apontada pela persona Dra. Camila); conflito sobre quem custeia a nutricionista (apontado pela persona Rodrigo); confirmação visual rápida pós-áudio e relatório apoiado na lista de compras quando houver menos de 3 dias registrados na semana.
   - **Interpretações realizadas pelo próprio grupo:** preservação do histórico do CPF quando desvinculado de um CNPJ e restrição de acesso da assessoria aos dados alimentares e financeiros, ambas como propostas a validar. O bloqueio do relatório até a validação traduz a regra informada pela cliente em comportamento do aplicativo.
   - **Informações sugeridas/presumidas pela IA no PRD:** liberação automática de prévia em 24h (modificada/rejeitada pelo grupo), checkout financeiro automático no MVP (modificado pelo grupo), cálculo de pegada de CO₂ e ranking gamificado entre alunos (descartados pelo grupo).
   - **Questões que ainda necessitam de validação com a cliente:** PV01 (alocação/custo da nutricionista), PV02 (quem informa o treino semanal sem Strava no MVP), PV03 (inclusão de alergias/patologias no cadastro), PV04 (confirmação visual pós-áudio e semanas com poucos registros) e PV05 (limites de CPFs por plano e SLA da nutricionista).
5. **Rastreabilidade dos casos de uso (seção 2.1):**

| Caso de uso | Origem principal | Hipótese/pendência |
| :--- | :--- | :--- |
| UC01 Vincular aluno à assessoria | Entrevista (acesso liga CNPJ a CPF; não é *white-label*) | — |
| UC02 Inativar vínculo do aluno | Entrevista (vínculo CNPJ ↔ CPF) | Preservação do histórico: interpretação do grupo |
| UC03 Cadastrar perfil | Entrevista (altura, peso, nascimento, gênero, objetivo, onde compra) | Alergias/patologias: Party Mode (PV03) |
| UC04 Cadastrar lista de compras | Entrevista (lista de compra; balizador Quantidade × Compra) | — |
| UC05 Registrar refeição por voz | Entrevista (*speech-to-text*) | Confirmação pós-áudio: Party Mode (PV04) |
| UC06 Informar treino semanal | Entrevista (gasto calórico do treino; Strava fora do MVP) | Registro manual: premissa do BMAD, FR-08 (PV02) |
| UC07 Revisar relatório semanal | Entrevista (Guia Alimentar; revisão pela nutricionista) | Semanas com poucos registros: Party Mode (PV04) |
| UC08 Editar metas semanais | Entrevista (edição do relatório pela nutricionista) | — |
| UC09 Validar relatório semanal | Entrevista (validação obrigatória da nutricionista) | FR-15 modificado pelo grupo |
| UC10 Consultar relatório semanal | Entrevista (relatório semanal ao aluno) | Bloqueio até a validação: interpretação do grupo |

---

# Anexo A — Registro da Sessão de Party Mode (Organizada por Rodadas)

Registro da sessão de 11/11/2026, organizado a partir das rodadas da sala `palpite-elicitacao`. **Mary**, **John**, **Sally** e **Winston** são agentes do método BMAD; **Belkis**, **Dra. Camila**, **Carlos** e **Rodrigo** são personas simuladas para apoiar a investigação (suas falas não são decisões confirmadas da cliente real).

### 01 · Grupo (Solicitação de Proposta de Participantes)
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
- **Belkis (persona):** Pessoal, o propósito do Palpite é ajudar corredores de rua a comerem melhor usando o Guia Alimentar Brasileiro, sem mudar a rotina e respeitando o orçamento de quem tem baixa renda. Vendemos a assinatura para o CNPJ da assessoria, vinculando o CPF de cada aluno, e todo relatório semanal passa pela validação da nutricionista no Portal Web.
- **Carlos (persona):** Ótimo, Belkis! Porque se vier com dieta cara de salmão ou me mandar pesar arroz na balança antes de ir trabalhar, eu largo na primeira semana. Se eu puder só cadastrar minha compra do atacarejo e mandar áudio falando o que comi em medida caseira, aí fecha comigo!
- **Dra. Camila (persona):** Calma lá, Carlos e Belkis! Eu entendo a praticidade pro corredor, mas pensem no meu CRN: como vou assinar embaixo de um relatório baseado num áudio dizendo "comi duas escumadeiras de arroz"? E pior: como vou calcular se ele está em déficit calórico sem saber o treino, já que vocês tiraram o Strava do MVP?
- **Rodrigo (persona):** E eu entro nessa conversa com outra preocupação, Belkis: sou eu que pago a assinatura no CNPJ da assessoria! Quero saber como ativo e desativo o CPF dos meus alunos quando alguém entra ou sai da assessoria, e quem é que paga essa nutricionista que a Dra. Camila está falando!

### 05 · Rodada 1 – Pergunta (Vinicius Faraco)
Na entrevista com a Belkis, ficou definido que o app não é white-label, mas restringe o acesso vinculando o CPF do aluno ao CNPJ da assessoria, e que todo relatório semanal precisa ser validado por uma nutricionista no Portal Web. Quero confrontar a visão do Rodrigo (Assessoria), da Dra. Camila (Nutri) e da Mary (Analista): 1) Essa nutricionista pertence à assessoria ou ao Palpite? 2) O que acontece com o histórico do aluno (CPF) se ele sair da assessoria ou ficar inadimplente? 3) Sem integração com o Strava no MVP, como exatamente o dado de treino/gasto calórico entra no sistema?

### 06 · Rodada 1 – Respostas das Personas e Agentes
- **Rodrigo (persona):** Boa pergunta, Vinicius! Vou ser bem sincero com a Belkis: na minha assessoria eu tenho treinadores de educação física na rua, não tenho nutricionista contratada na folha. Se eu estou pagando a assinatura B2B do Palpite, eu espero que o próprio Palpite já forneça a Dra. Camila na plataforma, ou no máximo me deixe vincular uma nutricionista parceira sem burocracia. E mais: se o Carlos atrasar a mensalidade da assessoria, eu preciso de um botão no Portal Web para bloquear o CPF dele na hora!
- **Carlos (persona):** Peraí, Rodrigo! Tudo bem bloquear meu acesso se eu sair da tua assessoria, mas os dados do que eu comi, meu peso e os relatórios que eu já recebi são meus! Se mês que vem eu mudar para outra assessoria que também usa o Palpite, vou ter que cadastrar tudo do zero?!
- **Belkis (persona):** Calma, gente! Rodrigo, a ideia é vender a solução completa para a assessoria cuidar da nutrição dos alunos, mas confesso que na entrevista ainda não fechamos se a nutricionista será 100% da equipe interna do Palpite ou cadastrada pela assessoria. E Carlos, concordo contigo que você não deveria perder seu histórico.
- **Mary (agente BMAD):** Deixem eu organizar esse impasse separando fatos de hipóteses: na entrevista foi confirmado o vínculo CNPJ ↔ CPF e a validação pela nutricionista no Portal Web, mas quem aloca e custeia a nutricionista fica registrado como **pendência de validação com a cliente (PV01)**. Já na disputa entre o Rodrigo e o Carlos, a LGPD dá razão ao Carlos: o dado pertence ao titular (CPF). Quando o Rodrigo inativa o CPF no CNPJ dele, o sistema corta a geração de novos relatórios sob aquela assinatura, mas preserva o histórico na conta do Carlos.
- **Dra. Camila (persona):** Perfeito, Mary! Mas ninguém respondeu minha dor sobre a pergunta 3 do Vinicius: sem o Strava no MVP, como vou saber quantas calorias o Carlos gastou correndo na semana? Não dá para validar meta nutricional no escuro, Rodrigo!
- **Rodrigo (persona):** Dra. Camila, eu passo a planilha de treino semanal para o Carlos, mas se eu tiver que digitar no portal o treino realizado de 80 alunos toda sexta-feira, eu enlouqueço! O próprio Carlos pode informar no app quantos quilômetros rodou.
- **Carlos (persona):** Pra mim é tranquilo, Dra. Camila! Se no aplicativo tiver uma perguntinha rápida na semana tipo "Quantas vezes você treinou e quantos km/tempo correu?" ou se eu puder falar isso no próprio áudio, eu respondo em 10 segundos.
- **John (agente BMAD):** Fechado! Para o MVP sem Strava, registramos como hipótese a validar (**PV02**) um input manual simplificado da carga de treino semanal (informado pelo corredor no app ou pelo treinador no portal).

### 07 · Rodada 2 – Pergunta (Gustavo Fernandes)
Carlos quer mandar áudio dizendo "comi duas escumadeiras de arroz e corri 8km" sem pesar comida, mas a Dra. Camila apontou o risco técnico de validar medidas imprecisas. Pergunto para Sally (UX), Winston (Arquiteto), Belkis e Dra. Camila: como desenhamos esse fluxo de entrada (lista de compras + relato por voz) para que continue simples para o Carlos, mas dê dados suficientes baseados no Guia Alimentar Brasileiro para a nutricionista validar sem levar meia hora por aluno?

### 08 · Rodada 2 – Respostas das Personas e Agentes
- **Belkis (persona):** Gustavo, você tocou no coração do projeto! Dra. Camila, lembra que na entrevista eu expliquei qual é o nosso segredo contra a falta de precisão da medida caseira? É o balizador **Quantidade × Compra de Alimentos**! O Carlos pode até exagerar ou diminuir na hora de falar "duas escumadeiras" no áudio, mas nós sabemos exatamente quantos quilos de arroz, feijão, ovos e frango ele comprou na lista de compras da semana ou do mês!
- **Dra. Camila (persona):** Ah, Belkis, agora fez muito mais sentido técnico! Se o sistema usar a Lista de Compras do Carlos como um "teto de estoque" e cruzar com uma tabela padronizada de medidas caseiras e com o Guia Alimentar Brasileiro, eu consigo ver se o relato bate com a compra real. Mas já aviso a Sally e o Winston: eu não tenho como ouvir 30 áudios do Carlos por semana no Portal Web! Se eu levar meia hora por aluno, a conta não fecha.
- **Carlos (persona):** E eu também não quero ficar preenchendo formulário gigante depois de falar no microfone, hein Sally! Mando o áudio andando até o ponto de ônibus.
- **Sally (agente BMAD):** Eu resolvo o lado dos dois, Carlos e Dra. Camila (**PV04**)! Carlos, você aperta um botão, fala o que comeu e o *speech-to-text* já mostra na tela 2 ou 3 cartõezinhos visuais ("Arroz: 2 escumadeiras ≈ 160g", "Feijão: 1 concha") pra você só bater o olho e dar um "OK" em 3 segundos. E Dra. Camila, no Portal Web você nem vê o áudio: já recebe uma tabela consolidada da semana comparando o consumo do Carlos com o Guia Alimentar Brasileiro e com a lista de compras dele, pronta para você editar uma meta e validar em menos de 3 minutos!
- **Winston (agente BMAD):** Do ponto de vista de arquitetura, o pipeline que atende a Belkis, a Sally e a Dra. Camila fica limpo: Áudio no App → *Speech-to-Text* → Mapeamento no Guia Alimentar Brasileiro → Balizamento por Quantidade × Lista de Compras + Perfil/Treino → Relatório Semanal Preliminar → Edição e Validação pela Dra. Camila no Portal Web.

### 09 · Rodada 3 – Pergunta (Eduardo Lopes)
Quero explorar as exceções desse fluxo: 1) E se o áudio do Carlos estiver com ruído ou mencionar um alimento regional/prato pronto que não consta diretamente na base do Guia Alimentar Brasileiro? 2) E se a Dra. Camila identificar uma restrição grave (ex.: alergia, diabetes, hipertensão ou déficit calórico perigoso) e reprovar o relatório gerado pela API? 3) O que acontece se o Carlos esquecer de registrar refeições na semana ou se a nutricionista atrasar a validação semanal?

### 10 · Rodada 3 – Respostas das Personas e Agentes
- **Carlos (persona):** Rapaz, o Eduardo me conhece! Primeiro que eu gravo áudio no ônibus barulhento e como marmita ou prato feito direto. Segundo que tem semana corrida que eu vou esquecer de mandar áudio terça e quarta! Se o app apagar minha semana porque esqueci dois dias, eu desisto, Belkis!
- **Winston (agente BMAD):** Relaxa, Carlos! Se o barulho do ônibus deixar a transcrição com confiança baixa, o app avisa na hora para você repetir ou tocar no item da sua própria lista de compras. E se você falar um prato regional ou composto que não tem item idêntico na tabela, a API classifica pelo grupo geral do Guia Alimentar Brasileiro (*in natura*, processado ou ultraprocessado) e coloca uma flag `[Item Aproximado]` para a Dra. Camila ver no portal.
- **Dra. Camila (persona):** Isso me ajuda muito, Winston! Mas a segunda pergunta do Eduardo acabou de escancarar uma **falha grave no cadastro da entrevista (PV03)**: Belkis, nas tuas anotações da entrevista você pediu altura, peso, nascimento, gênero, objetivo, onde compra e lista de compra... mas **esqueceu de perguntar se o aluno tem alergia, intolerância à lactose/glúten ou diabetes/hipertensão**! Se a API sugerir uma meta que faça mal ao Carlos, eu preciso saber disso no cadastro e ter poder total no Portal Web para reprovar/reescrever o texto da API antes de validar!
- **Belkis (persona):** Nossa, Dra. Camila, excelente ponto! Na entrevista focamos tanto no perfil de compra e nas medidas que não listamos alergias e restrições clínicas no cadastro inicial, mas o Portal Web já foi pensado justamente para você editar o relatório antes de validar.
- **Rodrigo (persona):** E sobre o final da pergunta do Eduardo: e se o Carlos só registrar 3 dias na semana, ou se a Dra. Camila atrasar a validação? Meu aluno vai abrir o app no domingo e não vai ver relatório nenhum?
- **John (agente BMAD):** Boa questão, Rodrigo e Dra. Camila! Se o Carlos registrar poucos dias na semana, a API gera o relatório apoiado principalmente no balizador da Lista de Compras dele, sinalizando "baixa amostragem diária" para a Dra. Camila. Porém, se a Dra. Camila ainda não tiver validado, o relatório fica travado em status `Aguardando Validação da Nutricionista` — nunca liberamos recomendação bruta de IA sem o aceite dela, em respeito à regra da Belkis e ao CFN.

### 11 · Rodada 4 – Pergunta (Bruno Flores)
Winston (Arquiteto) e Mary (Analista): estamos lidando com dados pessoais (CPF, data de nascimento), hábitos de consumo/orçamento (lista de compras e local de compra) e dados sensíveis de saúde (peso, altura, alimentação). Quais são os Requisitos Não Funcionais essenciais para o MVP em termos de LGPD, segurança no isolamento entre diferentes CNPJs, usabilidade/desempenho da transcrição de voz e conformidade com o Conselho Federal de Nutricionistas (CFN)?

### 12 · Rodada 4 – Respostas das Personas e Agentes
- **Carlos (persona):** Ainda bem que o Bruno perguntou isso! Porque eu gosto muito do Rodrigo como meu treinador na assessoria, mas não quero o Rodrigo abrindo o painel da assessoria para ver quanto eu peso, onde eu faço compra barata ou se faltou dinheiro pra comprar carne no fim do mês! Isso é intimidade minha com a nutricionista!
- **Rodrigo (persona):** Justíssimo, Carlos! Como dono do CNPJ, eu só preciso cadastrar teu CPF para liberar teu acesso e saber se a galera da assessoria está usando o app. Não quero nem ter dor de cabeça jurídica vendo dado médico ou financeiro de aluno.
- **Winston (agente BMAD):** Essa conversa entre o Carlos e o Rodrigo define nosso principal requisito de **LGPD**: dados de saúde e perfil alimentar/orçamentário têm acesso restrito ao titular (Carlos) e à profissional de saúde (Dra. Camila), enquanto o perfil de CNPJ (Rodrigo) enxerga apenas o status cadastral do vínculo (CPF ativo/inativo) e métricas agregadas, com isolamento lógico estrito entre diferentes CNPJs. E para o Carlos não perder tempo no ponto de ônibus, a transcrição de voz (*speech-to-text*) deve responder em até 5 segundos.
- **Sally (agente BMAD):** Complementando o Winston na usabilidade: o fluxo de gravar refeição no app não pode passar de 3 toques na tela, senão quebramos a promessa da Belkis de "não mudar a rotina da pessoa".
- **Dra. Camila (persona):** E pela ética do **CFN**, Mary, exijo que todo relatório liberado no app do Carlos traga meu nome, meu número de CRN e a referência explícita ao Guia Alimentar para a População Brasileira.
- **Mary (agente BMAD):** Registrado nos Requisitos Não Funcionais e Regras de Negócio, Dra. Camila!

### 13 · Rodada 5 – Pergunta de Encerramento (Bernardo Behar e Joaquim Behar)
Antes de encerrarmos a sessão de elicitação, queremos fazer a verificação final com todos os participantes: 1) Quais informações discutidas aqui foram apenas hipóteses/suposições da mesa e precisam ser validadas com a cliente Belkis na vida real? 2) Ficou alguma dúvida em aberto, conflito não resolvido ou exceção importante que não exploramos?

### 14 · Rodada 5 – Verificação Final e Encerramento da Roda
- **Belkis (persona):** Da minha parte, o debate entre o Carlos, o Rodrigo e a Dra. Camila manteve intacto o coração do Palpite que passei na entrevista, e ainda me mostrou detalhes práticos que precisamos fechar antes do desenvolvimento.
- **Dra. Camila (persona):** Só reforço que, para mim, a inclusão de alergias/patologias no cadastro inicial e a trava que impede qualquer relatório de ir pro Carlos sem minha validação são inegociáveis!
- **Rodrigo (persona):** E para mim, precisamos que a Belkis da vida real bata o martelo sobre quem fornece a nutricionista na assinatura do CNPJ e como fica a entrada do treino sem o Strava.
- **Mary (agente BMAD):** Excelente fechamento! Consolidando a separação rigorosa entre o que veio da entrevista real e o que surgiu na nossa mesa e precisa ser validado com a cliente:
  - **Confirmado na entrevista:** venda B2B por assinatura para assessorias de corrida (CNPJ); acesso restrito por CPF (não é *white-label*); cadastro com altura, peso, nascimento, gênero, objetivo, onde compra e lista de compra; uso de *speech-to-text*; base no Guia Alimentar Brasileiro; balizador Quantidade × Compra de alimentos; relatório semanal editado e validado por nutricionista no Portal Web; Strava, Maps e exames metabólicos fora do MVP.
  - **Propostas e Pendências para validar com a cliente:**
    1. **PV01:** A nutricionista é fornecida pelo próprio Palpite (inclusa na assinatura) ou contratada/cadastrada pela assessoria (CNPJ)?
    2. **PV02:** Sem Strava no MVP, quem informa o treino/gasto calórico semanal (o aluno no app ou o treinador no portal)?
    3. **PV03:** Inclusão de campos de alergias, intolerâncias e patologias no cadastro inicial do aluno.
    4. **PV04:** Tela de confirmação rápida pós-áudio e tratamento de semanas com poucos registros diários.
    5. **PV05:** Regras de planos/limites de CPFs por CNPJ e prazo máximo para validação semanal da nutricionista.
- **John (agente BMAD):** Sessão encerrada com sucesso! Todas as propostas levantadas pelas personas e agentes ficam registradas como hipóteses para validação com a cliente.

---

# Anexo B — PRD Completo Gerado pelo BMAD

O anexo reproduz a versão resultante do workflow `bmad-prd`. A seção 4.1 apresenta as decisões do grupo sobre exemplos de propostas do BMAD.

```yaml
title: "Product Requirements Document (PRD) – Palpite (MVP)"
project: "Palpite"
status: "final"
created: "2026-11-11"
updated: "2026-11-11"
workflow: "bmad-prd"
language: "pt-br"
```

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
