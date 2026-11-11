# Documento de Visão e Escopo

**Projeto Palpite**  
**Preparado por:** Bernardo Behar, Bruno Flores, Eduardo Lopes, Gustavo Fernandes, Joaquim Behar e Vinicius Faraco  
**Curso:** Engenharia de Software  
**Turma:** 310 (Prof. Azriel)  
**Data de criação:** 19/10/2026 – 11/11/2026  

---

## Sumário
1. **Requisitos de Negócio**
   - 1.1. Background `[Mapa Mental]`
   - 1.2. Oportunidades
   - 1.3. Questões preparadas para a reunião com o cliente e Métricas de Sucesso
   - 1.4. Declaração de Visão `[Visão Caroli]`
   - 1.5. Pressupostos e Dependências `[LGPD, CFN, Guia Alimentar]`
2. **Escopo e Limitações** `[É / Não É / Faz / Não Faz]`
   - 2.1. Principais Funcionalidades `[Diagrama de Use Cases e Detalhamento]`
   - 2.2. Escopo Inicial
3. **Contexto**
   - 3.1. Perfil dos Stakeholders
   - 3.2. Considerações sobre a Implantação
4. **Análise Crítica do PRD e Evidências do BMAD**
   - 4.1. Análise Crítica do PRD
   - 4.2. Evidências da Utilização do BMAD
   - Anexo A — Registro da Sessão de Party Mode (Por Rodadas)
   - Anexo B — PRD Gerado pelo BMAD

---

## Histórico de Revisões

| Nome | Data | Motivo da Mudança | Versão |
| :--- | :--- | :--- | :--- |
| Bernardo Behar, Bruno Flores, Joaquim Behar | 19/10/2026 | Roteiro e entrevista com a cliente | 0.1 |
| Gustavo Fernandes, Vinicius Faraco | 11/11/2026 | Configuração do BMAD, Party Mode e PRD | 0.2 |
| Eduardo Lopes, Vinicius Faraco | 11/11/2026 | Modelagem (Casos de Uso, Mapa Mental e Visão) | 0.3 |
| Eduardo Lopes, Gustavo Fernandes, Vinicius Faraco | 11/11/2026 | Revisão geral do documento | 1.0 |

---

# 1. Requisitos de Negócio

## 1.1. Background
O projeto **Palpite** surgiu a partir da pesquisa de mestrado em Gestão de Negócios da cliente **Belkis** (Engenheira de Alimentos) sobre como o perfil de compra de alimentos impacta a saúde e o meio ambiente. Observou-se que muitos consumidores — especialmente de baixa renda ou com orçamento restrito — não possuem uma boa nutrição não apenas por falta de recursos financeiros, mas por desconhecimento sobre os nutrientes do que já compram ou porque listas passadas por nutricionistas costumam ser caras e fora da rotina.

Para o recorte inicial do produto, a cliente escolheu focar em **corredores de rua** vinculados a **assessorias de corrida**, que muitas vezes treinam sem alimentação adequada. O sistema utiliza o **Guia Alimentar para a População Brasileira** (governo federal) como base técnica, cruzando o perfil da pessoa, sua lista/quantidade de compras e o gasto calórico dos treinos para gerar relatórios semanais validados por uma nutricionista.

O mapa mental abaixo organiza visualmente as informações obtidas na entrevista e na sessão de elicitação:

```mermaid
flowchart LR
    Root["Palpite (FoodTech)"]
    Obj["Objetivos: alinhar treino e nutrição sem mudar a rotina ou orçamento"]
    Usu["Usuários: corredor (App), nutricionista e assessoria CNPJ (Portal)"]
    Dados["Dados: perfil, lista/qtd de compras, áudio do que comeu e treino"]
    Base["Base técnica: Guia Alimentar Brasileiro e validação da nutricionista"]
    Rest["Restrições: não é white-label; acesso restrito CNPJ ↔ CPF; foco baixa renda"]
    Fora["Fora do MVP: Strava, Google Maps e exames metabólicos"]
    Duv["Validar: custo da nutri, entrada de treino sem Strava e alergias no cadastro"]

    Root --- Obj
    Root --- Usu
    Root --- Dados
    Root --- Base
    Root --- Rest
    Root --- Fora
    Root --- Duv
```

## 1.2. Oportunidades
Corredores de rua amadores frequentemente recebem planilhas de treino em plataformas esportivas, mas carecem de orientação alimentar prática e acessível. O **Palpite** atua no modelo **B2B por assinatura**, vendido para **Assessorias de Corrida (CNPJ)** cuidarem da nutrição de seus alunos (**CPF**).

O diferencial do produto está em **não exigir mudanças na rotina** nem compras caras: o aluno relata o que comeu por comando de voz (*speech-to-text*) em medidas caseiras, o sistema usa a **quantidade × lista de compras** como balizador para compensar a falta de precisão das medidas e uma **nutricionista** edita e valida o relatório semanal no Portal Web antes de entregá-lo ao aluno.

## 1.3. Questões preparadas para a reunião com o cliente e Métricas de Sucesso

### Questões da entrevista com a cliente
**Questões preparadas antes da entrevista:**
- Qual é o problema principal que o produto pretende resolver e quem é o público-alvo?
- Como o produto será comercializado (B2C ou B2B) e quem pagará pela assinatura?
- Quais dados o usuário precisará informar no cadastro inicial e no uso semanal?
- Qual base técnica será utilizada para avaliar a alimentação do usuário?
- Quais funcionalidades fazem parte do MVP e o que fica fora do escopo inicial?

**Questões adicionais surgidas durante a entrevista:**
- O serviço será *white-label* para cada assessoria ou terá marca própria? *(Esclarecido na entrevista: não será white-label; a cliente colocará no ar como Palpite, vinculando cada CNPJ aos CPFs dos alunos cadastrados).*
- Como passar credibilidade técnica se a medida da comida informada pelo usuário por voz não tem precisão exata? *(Esclarecido: usar a quantidade × lista de compras da semana como balizador e passar pela validação e edição obrigatória de uma nutricionista no portal).*
- Como os treinos e exames médicos entram no sistema? *(Esclarecido: o gasto calórico do treino entra como balizador semanal, mas integrações com Strava/Maps e exames metabólicos ficam fora do MVP).*

### Métricas de Sucesso
Não foram fechadas metas numéricas com a cliente na entrevista. Como indicadores a validar com a cliente, o grupo propõe acompanhar: (a) adesão semanal dos alunos vinculados no envio da lista de compras e relatos alimentares; (b) tempo de revisão e validação dos relatórios semanais pela nutricionista no portal; e (c) retenção das assessorias de corrida assinantes (CNPJ).

## 1.4. Declaração de Visão `[Visão Caroli]`

> **Para** corredores de rua atendidos por assessorias de corrida (com foco em pessoas de rotina corrida e orçamento restrito),  
> **Cujo** rendimento no treino e saúde são prejudicados pela falta de conhecimento nutricional sobre o que compram e pela dificuldade de seguir dietas caras,  
> **O Palpite** é um aplicativo móvel integrado a um portal web para nutricionistas e assessorias,  
> **Que** analisa o perfil do consumidor, sua lista de compras e relatos por voz com base no Guia Alimentar Brasileiro, emitindo relatórios e metas semanais validados por uma nutricionista sem mudar a rotina da pessoa,  
> **Diferentemente de** dietas tradicionais desconectadas do orçamento ou aplicativos que exigem pesagem rigorosa sem acompanhamento profissional vinculado à assessoria,  
> **O nosso produto** oferece orientação nutricional prática, acessível e validada, comercializada por assinatura para o CNPJ das assessorias de corrida.

## 1.5. Pressupostos e Dependências
- **LGPD (Lei Geral de Proteção de Dados):** O sistema coleta CPF, dados antropométricos (altura, peso, nascimento, gênero), hábitos de compra/orçamento e alimentação. Na sessão do BMAD, estabeleceu-se como premissa que a assessoria (CNPJ) gerencia apenas o vínculo ativo/inativo do CPF, sem visualizar os detalhes alimentares e financeiros íntimos do aluno, que ficam restritos ao próprio aluno e à nutricionista.
- **CFN (Conselho Federal de Nutricionistas):** Conforme relatado pela cliente (*"tem que ter uma nutricionista"* / *"USER -> API - Valida -> nutri"*), o relatório gerado pela API deve ser validado e editado quando necessário por uma nutricionista no Portal Web antes de chegar ao aluno.
- **Guia Alimentar para a População Brasileira:** Dependência da base oficial de alimentação e nutrientes do governo federal para comparação com o perfil do usuário.
- **Tecnologia Speech-to-Text:** Dependência de serviço de reconhecimento de voz para transcrição do relato alimentar e medidas caseiras.

---

# 2. Escopo e Limitações `[É / Não É / Faz / Não Faz]`

| Elemento | Descrição |
| :--- | :--- |
| **Propósito** | Orientar a nutrição de corredores de rua a partir do seu perfil de consumo, rotina, orçamento e lista de compras, com base no Guia Alimentar Brasileiro e validação de nutricionista. |
| **É** | Um aplicativo mobile (para o aluno corredor) e um portal web (para nutricionista e CNPJ da assessoria), vendido por assinatura B2B para assessorias de corrida. |
| **Não é** | **Não é white-label** (retificado pela cliente na entrevista); não é aberto ao público geral fora das assessorias cadastradas; não substitui a validação da nutricionista. |
| **Faz** | Vincula CPFs de alunos ao CNPJ da assessoria; cadastra perfil e lista de compras; registra alimentação por voz (*speech-to-text*); compara consumo com o Guia Brasileiro; gera relatório e metas semanais que a nutricionista pode editar e validar no portal. |
| **Não faz** | **Fora do MVP:** não realiza integração com **Strava** nem **Google Maps**; não possui estrutura para **exames metabólicos/médicos**; não muda a rotina nem exige pesar alimentos. |

## 2.1. Principais Funcionalidades `[Diagrama de Use Cases]`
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

### Detalhamento dos 5 Casos de Uso

#### UC01 — Gerenciar vínculo de alunos (CNPJ ↔ CPF)
- **Objetivo:** Permitir que a assessoria de corrida (CNPJ) cadastre e controle os CPFs dos alunos autorizados a acessar o aplicativo.
- **Atores:** Gestor da assessoria (CNPJ).
- **Pré-condições:** Assessoria com assinatura ativa e autenticada no Portal Web.
- **Fluxo principal:** O gestor acessa o Portal Web, informa os CPFs dos alunos da assessoria e ativa o vínculo; o sistema libera o acesso desses CPFs no aplicativo móvel.
- **Fluxos alternativos / exceção:** Se o aluno sair da assessoria ou ficar inadimplente, o gestor inativa o vínculo do CPF (bloqueando novos relatórios, mas mantendo o histórico do CPF conforme discutido no BMAD). Se o CPF for inválido, o sistema recusa o cadastro.
- **Pós-condições:** Aluno vinculado ao CNPJ e autorizado a realizar login no app.

#### UC02 — Cadastrar perfil e lista de compras
- **Objetivo:** Registrar os dados pessoais, antropométricos, hábitos e lista de compras do corredor.
- **Atores:** Corredor / Aluno (CPF).
- **Pré-condições:** CPF previamente vinculado a um CNPJ ativo (UC01).
- **Fluxo principal:** O aluno faz login no aplicativo e informa altura, peso, data de nascimento, gênero, objetivo, onde costuma comprar e sua lista de compras com quantidades (além de alergias/restrições, ponto levantado para validação no BMAD). O sistema salva o perfil e a lista como balizador semanal.
- **Fluxos alternativos / exceção:** Nas semanas seguintes, o aluno pode apenas atualizar os itens que mudaram na lista de compras. Se faltar algum dado obrigatório do perfil, o sistema solicita o preenchimento.
- **Pós-condições:** Perfil e lista de compras registrados para cálculo nutricional.

#### UC03 — Registrar alimentação por voz e treino
- **Objetivo:** Coletar o consumo alimentar da semana por áudio (*speech-to-text*) em medidas caseiras e os dados de treino sem alterar a rotina do aluno.
- **Atores:** Corredor / Aluno (CPF).
- **Pré-condições:** Perfil e lista de compras cadastrados (UC02).
- **Fluxo principal:** O aluno grava um áudio no app dizendo o que comeu e a medida caseira; o sistema converte a fala em texto (*speech-to-text*), apresenta os itens identificados para confirmação rápida (proposta do BMAD) e registra os dados junto com o treino/gasto calórico da semana.
- **Fluxos alternativos / exceção:** Se o áudio ficar incompreensível, o sistema pede nova gravação ou ajuste manual. Se o alimento falado não constar exatamente na base, é aproximado pelo grupo do Guia Alimentar Brasileiro e sinalizado para a nutricionista.
- **Pós-condições:** Registros da semana salvos e prontos para análise da API.

#### UC04 — Revisar, editar e validar relatório semanal
- **Objetivo:** Gerar a análise preliminar pela API e permitir que a nutricionista edite e valide o relatório semanal no Portal Web.
- **Atores:** Nutricionista.
- **Pré-condições:** Dados semanais do aluno processados pela API com base no Guia Alimentar Brasileiro e na lista de compras.
- **Fluxo principal:** A API cruza perfil, treino, lista de compras (balizador) e consumo por voz com o Guia Alimentar Brasileiro, gerando o relatório preliminar ("palpite"). A nutricionista acessa o Portal Web, revisa o relatório, edita recomendações ou metas se necessário e confirma a validação.
- **Fluxos alternativos / exceção:** Se o relatório preliminar não precisar de ajustes, a nutricionista apenas valida. Se o aluno tiver registrado poucos dias na semana ou apresentar restrição/déficit calórico, a nutricionista ajusta a orientação com base na lista de compras e registra alerta no relatório.
- **Pós-condições:** Relatório semanal validado e liberado para o aplicativo do aluno.

#### UC05 — Consultar relatório semanal e metas
- **Objetivo:** Apresentar ao corredor a análise do que consumiu versus o que deveria consumir e suas metas para a semana.
- **Atores:** Corredor / Aluno (CPF).
- **Pré-condições:** Relatório semanal validado pela nutricionista (UC04).
- **Fluxo principal:** O aluno acessa o aplicativo e visualiza o relatório semanal validado pela nutricionista, contendo o comparativo nutricional baseado no Guia Brasileiro e as metas semanais adaptadas à sua rotina e compras.
- **Fluxos alternativos / exceção:** Se a nutricionista ainda não tiver validado o relatório da semana, o sistema informa que a análise está em validação (não exibindo resultado bruto sem revisão profissional).
- **Pós-condições:** Aluno ciente das metas e orientações da semana.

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

| Stakeholder | Valores mais importantes | Expectativas | Funcionalidades e Recursos mais importantes | Restrições |
| :--- | :--- | :--- | :--- | :--- |
| **Corredor / Aluno (CPF)** | Praticidade no dia a dia; respeito ao seu orçamento (baixa renda) e à sua rotina. | Receber orientação nutricional simples que melhore seu treino usando o que já compra no mercado. | Aplicativo no celular; registro por voz (*speech-to-text*); lista de compras e relatório/metas semanais. | Não exigir pesagem de comida nem listas caras; acesso depende de estar ativo no CNPJ da assessoria. |
| **Nutricionista** | Credibilidade técnica e segurança ética ao validar medidas caseiras imprecisas. | Revisar de forma rápida no portal o que o aluno consome vs. deveria consumir e poder editar antes de liberar. | Portal Web com relatório pré-calculado pelo Guia Brasileiro, balizado pela lista de compras, e opção de edição. | Nenhum relatório deve ser entregue ao aluno sem sua validação; precisa conhecer restrições/alergias do aluno. |
| **Assessoria de Corrida (CNPJ)** | Melhoria no rendimento e retenção dos alunos; facilidade de gestão. | Oferecer suporte nutricional aos corredores vinculados ao seu CNPJ com custo viável na assinatura. | Portal para vincular/desvincular CPFs de alunos e acompanhar adesão/alertas relacionados ao treino. | Acesso restrito apenas aos CPFs cadastrados no seu CNPJ; sem acesso a dados sigilosos (LGPD). |
| **Cliente / Idealizadora (Belkis)** | Impacto nutricional e social aliado à viabilidade do modelo B2B. | Colocar o MVP no ar para assessorias de corrida superando o desafio da imprecisão nas medidas. | Cruzamento entre perfil, compra de alimentos, gasto de treino e Guia Alimentar Brasileiro. | Escopo enxuto de MVP: não é *white-label*, sem Strava/Maps e sem exames metabólicos. |

## 3.2. Considerações sobre a Implantação
A solução será disponibilizada em nuvem sob a marca única **Palpite** (colocada no ar pela própria cliente), dividida em duas frentes de acesso:
1. **Aplicativo Mobile:** utilizado pelos corredores cadastrados (CPF).
2. **Portal Web:** utilizado pelas nutricionistas (para editar e validar relatórios semanais) e pelas assessorias de corrida (CNPJ, para administrar o vínculo dos alunos).

Para a implantação do MVP, é necessário estruturar a base de dados do Guia Alimentar Brasileiro, o serviço de transcrição de voz (*speech-to-text*) e o controle de permissões que liga cada CNPJ aos seus respectivos CPFs. Permanecem para validação com a cliente se as nutricionistas serão fornecidas pela própria operação do Palpite ou cadastradas por cada assessoria, e como será inserido o gasto calórico de treino no MVP sem o Strava.

---

# 4. Análise Crítica do PRD e Evidências do BMAD

## 4.1. Análise Crítica do PRD
Após a sessão de elicitação, o grupo executou o workflow `bmad-prd` (texto integral no **Anexo B**). Como o fato de uma informação constar no PRD gerado pela IA não significa que foi validada pela cliente, o grupo analisou os itens acrescentados pelo BMAD (`[ASSUMPTION]`):

- **Campos de alergias, intolerâncias e patologias no cadastro (FR-06):** **Manter como hipótese para validar com a cliente.** Na entrevista foram citados apenas altura, peso, nascimento, gênero, objetivo, onde compra e lista de compra, mas a sessão do BMAD evidenciou que a nutricionista precisa saber de alergias/restrições antes de validar o relatório.
- **Entrada manual simplificada do treino semanal no MVP (FR-08):** **Manter como premissa para validar com a cliente.** A cliente informou que é importante saber o gasto calórico, mas tirou o Strava do MVP; portanto, é necessário confirmar se o aluno ou o treinador informará esse dado manualmente.
- **Confirmação visual rápida pós-áudio (FR-10) e sigilo LGPD perante o CNPJ (NFR-01):** **Manter como hipóteses de UX e requisito legal.** Ajudam a mitigar a imprecisão do áudio e a proteger dados sensíveis do aluno.
- **Liberação automática de "prévia do relatório" após 24h sem validação da nutricionista (FR-15):** **Modificar.** O BMAD sugeriu liberar o relatório da IA automaticamente se a nutricionista atrasar, mas isso contraria a entrevista (*"tem que ter uma nutricionista"* / *"USER -> API - Valida -> nutri"*) e normas do CFN. O grupo alterou a regra: nenhum relatório é liberado sem validação da nutricionista.
- **Checkout financeiro automatizado com emissão de nota fiscal no MVP (FR-04):** **Modificar.** Complexidade desnecessária para o MVP; alterado para controle administrativo simples de ativação de CNPJ e CPFs no portal.
- **Cálculo de pegada de carbono por alimento (FR-12) e Ranking gamificado entre alunos (FR-17):** **Descartar.** A cliente limitou o MVP a treino e nutrição (sem cálculo ambiental no app inicial), e um ranking comparativo de alimentação entre alunos contraria o foco social/baixa renda e a privacidade.

## 4.2. Evidências da Utilização do BMAD
- **Ambiente utilizado (10.1):** Google Antigravity IDE com **BMAD Method `v6.12.4`** (módulos `core` e `bmm` configurados em `pt-br` no repositório do grupo).
- **Composição da sessão (10.2):** Na Etapa 5, o BMAD propôs inicialmente 5 agentes nativos (Mary, John, Sally, Winston e Amelia) e 4 personas simuladas (Belkis, Dra. Camila, Carlos e Rodrigo). O grupo analisou criticamente a proposta e decidiu **excluir a desenvolvedora Amelia** (foco prematuro em código), **refinar a persona do corredor Carlos** (unindo aluno de assessoria e restrição de orçamento) e **não incluir persona de Médico** (pois exames metabólicos ficaram fora do MVP). As personas foram configuradas em `_bmad/custom/bmad-party-mode.toml`.

---

## Anexo A — Registro da Sessão de Party Mode (Organizada por Rodadas)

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

## Anexo B — PRD Gerado pelo BMAD (`bmad-prd`)

Reprodução do artefato gerado pelo workflow `bmad-prd` em `_bmad-output/planning-artifacts/prd-palpite/prd.md` (os itens marcados com `[ASSUMPTION]` foram analisados criticamente na Seção 4.1):

- **Visão Geral:** Plataforma *FoodTech* (App Mobile + Portal Web + API) baseada no perfil de compra do consumidor e no Guia Alimentar Brasileiro, voltada no MVP para Assessorias de Corrida (CNPJ) e seus alunos (CPF).
- **Requisitos Funcionais Gerados:**
  - **FR-01 (Controle de Acesso Vinculado):** Login no app restrito a CPFs ativos sob o CNPJ de uma assessoria assinante.
  - **FR-02 (Gestão de CPFs pelo CNPJ):** Inclusão e inativação de CPFs pelo gestor da assessoria no Portal Web.
  - **FR-03 (Preservação de Histórico do CPF) `[ASSUMPTION]`:** Suspensão de acesso ao inativar vínculo mantendo histórico do titular.
  - **FR-04 (Checkout Self-Service de Faturamento B2B) `[ASSUMPTION]`:** Cobrança recorrente automatizada e emissão de nota fiscal no portal. *(Modificado pelo grupo na Seção 4.1).*
  - **FR-05 (Cadastro de Perfil do Corredor):** Altura, peso, nascimento, gênero, objetivo e onde compra.
  - **FR-06 (Cadastro de Alergias e Restrições Clínicas) `[ASSUMPTION]`:** Coleta de alergias e patologias no cadastro inicial. *(Mantido como hipótese para validação na Seção 4.1).*
  - **FR-07 (Registro de Lista de Compras):** Cadastro de alimentos e quantidades compradas no período.
  - **FR-08 (Informação de Treino Semanal no MVP) `[ASSUMPTION]`:** Registro manual simplificado da carga de treino semanal sem Strava. *(Mantido como premissa para validação na Seção 4.1).*
  - **FR-09 (Entrada de Refeições por Voz):** Registro alimentar via *speech-to-text* em medidas caseiras.
  - **FR-10 (Confirmação Visual de Medidas Caseiras) `[ASSUMPTION]`:** Confirmação rápida pós-áudio pelo usuário. *(Mantido como hipótese de UX na Seção 4.1).*
  - **FR-11 (Comparação com o Guia Alimentar Brasileiro):** Cruzamento de perfil, treino, consumo e balizador Quantidade × Compra de alimentos.
  - **FR-12 (Cálculo de Pegada de Carbono da Cesta de Compras) `[ASSUMPTION]`:** Score de emissão de CO₂ por alimento no relatório. *(Descartado do MVP pelo grupo na Seção 4.1).*
  - **FR-13 (Geração do Relatório Semanal Preliminar):** Geração semanal pela API com status `Aguardando Validação`.
  - **FR-14 (Edição e Validação pela Nutricionista):** Revisão, edição e aprovação obrigatória pela nutricionista no Portal Web.
  - **FR-15 (Liberação de Prévia Automática após 24h) `[ASSUMPTION]`:** Liberação automática da versão da IA caso a nutricionista não valide em 24h. *(Modificado/Rejeitado pelo grupo na Seção 4.1).*
  - **FR-16 (Visualização do Relatório e Metas no App):** Exibição do relatório validado e metas semanais para o corredor.
  - **FR-17 (Ranking Gamificado entre Corredores) `[ASSUMPTION]`:** Placar comparativo de alimentação entre alunos da assessoria. *(Descartado pelo grupo na Seção 4.1).*
- **Requisitos Não Funcionais Gerados:**
  - **NFR-01 (LGPD) `[ASSUMPTION]`:** Sigilo dos dados alimentares e financeiros do aluno perante o CNPJ.
  - **NFR-02 (Isolamento Multi-Tenant):** Isolamento de dados entre diferentes CNPJs.
  - **NFR-03 (Desempenho Speech-to-Text) `[ASSUMPTION]`:** Transcrição em até 5 segundos.
  - **NFR-04 (Usabilidade):** Registro alimentar sem alterar a rotina (até 3 toques).
  - **NFR-05 (Conformidade CFN):** Validação obrigatória por nutricionista com base no Guia Alimentar Brasileiro.
