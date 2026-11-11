# T1 – Elicitação e Modelagem de Requisitos: Documento de Visão, Escopo e Evidências BMAD

**Projeto:** Palpite – FoodTech Baseada no Perfil de Compra e Rotina do Consumidor  
**Preparado por (em ordem alfabética):** Bernardo Behar, Bruno Flores, Eduardo Lopes, Gustavo Fernandes, Joaquim Behar, Vinicius Faraco  
**Curso:** Engenharia de Software – Disciplina de Engenharia de Requisitos  
**Turma:** 310 | **Professor:** Azriel  
**Data de criação:** 19/10/2026 (Início / Entrevista) – 11/11/2026 (Versão Final)  

---

## Histórico de Revisões

| Nome | Data | Motivo da Mudança | Versão |
| :--- | :--- | :--- | :--- |
| Bernardo Behar, Bruno Flores, Joaquim Behar | 19/10/2026 | Elaboração do roteiro e registro da entrevista presencial com a cliente Belkis | 0.1 |
| Gustavo Fernandes, Vinicius Faraco | 11/11/2026 | Configuração do BMAD Method, condução do *Party Mode*, geração e análise crítica do PRD | 0.2 |
| Eduardo Lopes, Vinicius Faraco | 11/11/2026 | Modelagem de Requisitos (Diagrama e Detalhamento de Casos de Uso UML, Mapa Mental, Visão e Stakeholders) | 0.3 |
| Eduardo Lopes, Gustavo Fernandes, Vinicius Faraco | 11/11/2026 | Revisão geral e consolidação do Documento de Visão, Escopo e Evidências finais do T1 | 1.0 |

---

## Sumário

1. **Requisitos de Negócio e Entrevista com o Cliente**
   - 1.1. Background e Contexto do Problema
   - 1.2. Oportunidades de Mercado
   - 1.3. Métricas de Sucesso
   - 1.4. Roteiro de Questões para a Entrevista (**Item 9.1 do T1**)
   - 1.5. Declaração de Visão do Produto – Caroli & Propósito / É / Não é / Faz / Não faz (**Item 9.2 do T1**)
   - 1.6. Pressupostos, Regras de Negócio e Dependências (LGPD, CFN, Guia Alimentar)
2. **Stakeholders e Contexto de Implantação**
   - 2.1. Identificação e Perfil dos Stakeholders (**Item 9.3 do T1**)
   - 2.2. Considerações sobre a Implantação
3. **Escopo, Casos de Uso e Modelagem Visual**
   - 3.1. Escopo Inicial (MVP) e Limitações (Fora do Escopo)
   - 3.2. Diagrama de Casos de Uso UML e Detalhamento dos 5 Casos de Uso (**Item 9.4 do T1**)
   - 3.3. Mapa Mental da Elicitação (**Item 9.5 do T1**)
4. **Análise Crítica do PRD Gerado pelo BMAD (**Item 9.6 do T1**)**
5. **Evidências da Utilização do BMAD Method (**Seção 10 do T1**)**
   - 5.1. Identificação do Ambiente Utilizado (10.1)
   - 5.2. Composição da Sessão: Proposta Inicial, Alterações e Justificativa (10.2)
   - 5.3. Registro da Sessão em Party Mode e Intervenções do Grupo (10.3 e 10.4)
   - 5.4. Registro de Encerramento e Matriz de Rastreabilidade/Pendências (10.5 e Seção 11)
6. **Anexos**
   - Anexo A: PRD Completo Produzido pelo Workflow `bmad-prd` (10.6)

---

# 1. Requisitos de Negócio e Entrevista com o Cliente

## 1.1. Background e Contexto do Problema
A alimentação adequada é um dos pilares fundamentais para a saúde e para o desempenho físico de praticantes de corrida de rua. No entanto, conforme levantado na entrevista com a cliente **Belkis** (Engenheira de Alimentos e mestranda em Gestão de Negócios), grande parte dos corredores amadores — especialmente aqueles com orçamento restrito ou rotina intensa de trabalho — treina regularmente em assessorias esportivas, mas mantém uma nutrição deficiente.

Essa deficiência ocorre por dois fatores principais identificados no domínio:
1. **Desconexão com a realidade financeira e de rotina:** Prescrições nutricionais tradicionais frequentemente exigem alimentos caros, suplementos fora do orçamento familiar ou mudanças drásticas na rotina de preparo e pesagem de refeições.
2. **Falta de conhecimento sobre o que já se compra:** Muitas vezes o problema não é a ausência absoluta de recursos, mas o desconhecimento do impacto nutricional dos alimentos que o indivíduo já adquire em suas compras habituais.

Para solucionar esse cenário sem exigir mudanças na rotina do consumidor, foi idealizado o **Palpite**: uma *FoodTech* que utiliza como base técnica oficial o **Guia Alimentar para a População Brasileira** (Ministério da Saúde) e tabelas nacionais de nutrientes, cruzando o **perfil do corredor**, sua **lista/quantidade de compras de alimentos** e seu **relato alimentar por voz (*speech-to-text*)** para gerar relatórios semanais validados por uma **nutricionista**.

## 1.2. Oportunidades de Mercado
Aplicativos tradicionais de contagem de calorias (como *MyFitnessPal* ou *FatSecret*) operam no modelo B2C, exigem digitação exaustiva ou pesagem em gramas e não possuem validação obrigatória por nutricionista nem foco no orçamento da cesta de compras brasileira.

O **Palpite** explora uma oportunidade **B2B2C** clara em seu **MVP**: vender assinaturas para **Assessorias de Corrida (CNPJ)** que desejam oferecer um diferencial competitivo aos seus alunos (**CPF**), melhorando o rendimento nos treinos, reduzindo o risco de lesões por déficit nutricional e aumentando a retenção de alunos na assessoria, tudo com respaldo ético de uma nutricionista que revisa e valida os relatórios semanais em um Portal Web.

## 1.3. Métricas de Sucesso
- **Adesão Semanal dos Corredores:** Percentual de alunos vinculados (CPFs ativos) que realizam o registro da lista de compras e de refeições por voz semanalmente (meta inicial sugerida `[Hipótese]`: >= 70%).
- **Eficiência na Validação Profissional:** Tempo médio gasto pela nutricionista no Portal Web para revisar, editar e validar um relatório semanal gerado pela API (meta sugerida `[Hipótese]`: <= 5 minutos por aluno).
- **Retenção de Assessorias (B2B):** Taxa de renovação mensal das assinaturas contratadas pelos CNPJs das assessorias de corrida.
- **Adequação ao Orçamento:** Percepção dos corredores quanto à manutenção do seu custo habitual de compras de mercado sem imposição de itens fora de sua realidade financeira.

---

## 1.4. Roteiro de Questões para a Entrevista (Item 9.1 do T1)

### A. Questões Preparadas Antes da Entrevista (Roteiro Base)
1. **Propósito e Problema:** Qual é o problema central que o projeto (*Palpite*) busca resolver e qual foi a motivação para criá-lo?
2. **Público-Alvo e Usuários:** Quem são os usuários diretos do sistema e qual é o perfil socioeconômico e comportamental deles?
3. **Modelo de Negócio:** Como o produto será comercializado? Será vendido diretamente ao consumidor final (B2C) ou para empresas/organizações (B2B)?
4. **Funcionalidades Principais:** Quais são as funcionalidades essenciais que precisam estar presentes na primeira versão (MVP) do aplicativo mobile e do portal web?
5. **Dados de Entrada:** Quais informações o usuário precisa fornecer no cadastro inicial e no acompanhamento semanal?
6. **Base Técnica e Regras de Negócio:** Como o sistema analisa a alimentação do usuário? Existe alguma referência oficial ou regulamentação utilizada como base técnica?
7. **Fora de Escopo (Limitações):** O que já foi pensado para o futuro do produto, mas **não** entrará no MVP?
8. **Integrações:** O sistema precisará se integrar a outros aplicativos ou serviços externos (como aplicativos de corrida ou mapas)?

### B. Questões Adicionais Surgidas Durante a Entrevista
9. **Esclarecimento sobre White-Label vs. Controle de Acesso Restrito:** Inicialmente foi mencionado o modelo *white-label* para as assessorias. Cada assessoria terá um app com sua própria marca, ou será um único app *Palpite* com controle de acesso?
   - *Esclarecimento obtido na entrevista:* **Não será white-label.** A cliente colocará a plataforma no ar com a marca própria (*Palpite*), porém cada **CNPJ** (assessoria) estará vinculado a uma relação de **CPFs** (alunos), de modo que apenas pessoas cadastradas pela assessoria terão acesso.
10. **Validação Profissional (Papel da Nutricionista):** Como garantir que a orientação gerada pelo sistema tenha credibilidade e validade profissional?
    - *Esclarecimento obtido na entrevista:* O fluxo funciona como `Usuário -> API -> Valida -> Nutricionista`. O sistema gera o relatório semanal preliminar (o "palpite"), e uma nutricionista acessa um **Portal Web** onde pode **editar e validar** o relatório antes de ser disponibilizado ao aluno.
11. **Precisão das Medidas e Entrada por Voz (*Speech-to-Text*):** Como o usuário registrará o que comeu sem mudar sua rotina e qual o maior desafio?
    - *Esclarecimento obtido na entrevista:* O usuário poderá falar por áudio (*speech-to-text*) o que comeu e as medidas caseiras. O grande desafio apontado pela cliente é **passar credibilidade técnica diante da imprecisão natural das medidas informadas pelo usuário**, usando a **quantidade × lista de compras de alimentos** como balizador.
12. **Relação com o Treino, Gasto Calórico e Exames Metabólicos:** Como os treinos e exames entram no cálculo?
    - *Esclarecimento obtido na entrevista:* O gasto calórico/treino semanal é um balizador importante junto com as compras, mas **integrações com Strava e Google Maps** e **estrutura para exames metabólicos/médicos** ficam **fora do MVP**.

---

## 1.5. Visão do Produto – Propósito / É / Não é / Faz / Não faz (Item 9.2 do T1)

### Declaração de Visão (Formato Caroli)
> **Para** corredores de rua vinculados a assessorias esportivas (especialmente aqueles com rotina intensa e orçamento controlado),  
> **Cujo** desempenho nos treinos e saúde são prejudicados por uma alimentação inadequada ou pela falta de conhecimento sobre o valor nutricional do que já compram,  
> **O Palpite** é uma plataforma *FoodTech* (App Mobile + Portal Web) de orientação nutricional acessível,  
> **Que** cruza o perfil do corredor, sua lista/orçamento de compras e relatos alimentares por voz com o **Guia Alimentar para a População Brasileira**, gerando relatórios e metas semanais validados por uma nutricionista sem exigir mudanças na rotina,  
> **Diferentemente de** aplicativos genéricos de contagem de calorias ou dietas restritivas de alto custo que exigem pesagem de alimentos e não possuem supervisão profissional integrada à assessoria de corrida,  
> **O nosso produto** entrega recomendações práticas, adaptadas ao bolso do aluno e validadas tecnicamente em um modelo B2B2C para assessorias de corrida.

### Matriz É / Não é / Faz / Não faz

| Dimensão | Definição (Consolidada a partir da Entrevista e Elicitação) |
| :--- | :--- |
| **Propósito** | Democratizar e facilitar a orientação nutricional de corredores de rua vinculados a assessorias esportivas, alinhando treino e alimentação a partir do perfil de compra real do consumidor, do seu orçamento e do Guia Alimentar para a População Brasileira, com validação profissional de uma nutricionista. |
| **É** | • Uma *FoodTech* B2B2C comercializada por assinatura para Assessorias de Corrida (CNPJ) com acesso restrito aos alunos cadastrados (CPF).<br>• Um ecossistema composto por **Aplicativo Mobile** (para o corredor), **API de Análise Nutricional** e **Portal Web** (para a nutricionista e a assessoria).<br>• Uma ferramenta educativa e de orientação alimentar baseada no **Guia Alimentar Brasileiro** que respeita a rotina e o orçamento (foco inclusivo/baixa renda).<br>• Um sistema com **validação humana no loop** (*human-in-the-loop*), onde a nutricionista revisa e edita o relatório semanal. |
| **Não é** | • **Não é um sistema White-Label** (retificado pela cliente na entrevista: opera sob a marca *Palpite* com controle de acesso CNPJ ↔ CPF).<br>• **Não é** um aplicativo B2C aberto para cadastro avulso sem vínculo com uma assessoria contratante no MVP.<br>• **Não é** um substituto autônomo do nutricionista nem um sistema de diagnóstico médico/metabólico.<br>• **Não é** um contador de calorias burocrático que obriga o usuário a pesar refeições em balança. |
| **Faz** | • Autentica e vincula corredores (CPF) às respectivas assessorias de corrida assinantes (CNPJ).<br>• Coleta o perfil do corredor (altura, peso, nascimento, gênero, objetivo, onde compra e lista/quantidade de compras).<br>• Permite o registro de refeições e medidas caseiras por comando de voz (*speech-to-text*).<br>• Cruza perfil, desgaste de treino, lista de compras (balizador) e Guia Alimentar Brasileiro para gerar um **relatório semanal preliminar ("palpite") e metas semanais**.<br>• Permite que a nutricionista acesse o Portal Web, **edite e valide** o relatório semanal antes de liberá-lo ao corredor. |
| **Não faz (Fora do Escopo do MVP)** | • **Não realiza** integração automática com **Strava** ou **Google Maps** no MVP.<br>• **Não processa** nem armazena estrutura de **exames metabólicos ou laboratoriais** no MVP.<br>• **Não libera** prescrições ou relatórios automáticos da IA diretamente ao corredor sem a validação da nutricionista.<br>• **Não impõe** listas de compras gourmet ou suplementações incompatíveis com o perfil socioeconômico do usuário. |

---

## 1.6. Pressupostos, Regras de Negócio e Dependências

### Regras de Negócio Identificadas
- **RN01 – Vínculo de Acesso CNPJ ↔ CPF:** Apenas usuários (CPF) previamente vinculados e ativos sob uma Assessoria de Corrida (CNPJ) com assinatura vigente podem acessar a geração de relatórios semanais no aplicativo.
- **RN02 – Balizador Quantidade × Compra de Alimentos:** Para mitigar a imprecisão das medidas caseiras relatadas por voz, o cálculo nutricional semanal utiliza a quantidade de alimentos declarada na **Lista de Compras** do usuário como limite/referência de consistência, combinado ao **Guia Alimentar para a População Brasileira**.
- **RN03 – Validação Obrigatória por Nutricionista:** Nenhum relatório semanal gerado pela API é disponibilizado ao corredor no aplicativo sem antes passar pela revisão (com possibilidade de edição) e aprovação de uma nutricionista habilitada no Portal Web.
- **RN04 – Preservação da Rotina e Orçamento:** As metas semanais geradas devem priorizar o rearranjo e aproveitamento dos alimentos que já compõem o hábito de compra e a faixa orçamentária do usuário.

### Pressupostos Regulatórios e Dependências Técnicas
- **LGPD (Lei Geral de Proteção de Dados – Lei nº 13.709/2018):** Dados antropométricos, de saúde, alimentação e perfil socioeconômico são **dados pessoais sensíveis**. Pressupõe-se coleta de consentimento explícito e isolamento de visualização (a assessoria CNPJ gerencia o vínculo do CPF, mas não acessa o prontuário alimentar/orçamentário íntimo do aluno).
- **Regulamentação do CFN (Conselho Federal de Nutricionistas):** A atuação da nutricionista validadora no Portal Web, com registro de CRN no relatório semanal, é condição indispensável para conformidade legal e ética.
- **Base de Dados Governamental:** Dependência da estruturação digital dos parâmetros do **Guia Alimentar para a População Brasileira** (Ministério da Saúde) e da **Tabela Brasileira de Composição de Alimentos (TACO/TBCA)**.
- **Serviço de Transcrição de Voz (*Speech-to-Text*):** Dependência de API de reconhecimento de fala em português brasileiro capaz de identificar vocabulário alimentar cotidiano e medidas caseiras.

---

# 2. Stakeholders e Contexto de Implantação

## 2.1. Identificação e Perfil dos Stakeholders (Item 9.3 do T1)

A tabela abaixo consolida os **stakeholders diretos e indiretos** identificados, contemplando tanto os requisitos do **Item 9.3 do PDF do T1** (*Papel, Relação com o sistema, Principais interesses/necessidades*) quanto as colunas do **Template de Documento de Visão e Escopo** (*Valores, Expectativas, Funcionalidades de Interesse e Restrições*):

| Stakeholder | Papel e Relação com o Sistema | Principais Interesses / Necessidades (Valores e Expectativas) | Funcionalidades e Recursos Mais Importantes | Restrições a Observar |
| :--- | :--- | :--- | :--- | :--- |
| **Corredor de Rua / Aluno da Assessoria (CPF)** | **Usuário Final Direto (App Mobile).** Utiliza o aplicativo no celular para cadastrar perfil, lista de compras, relatar alimentação por voz e consultar seu relatório/metas semanais. | • Melhorar rendimento na corrida e saúde sem gastar mais no mercado.<br>• Praticidade extrema (não mudar a rotina nem pesar comida).<br>• Linguagem simples e acessível. | • Cadastro rápido de perfil e lista de compras.<br>• Registro alimentar por voz (*speech-to-text*) em medidas caseiras.<br>• Visualização de metas e relatório semanal validado. | • Baixa tolerância a formulários longos.<br>• Orçamento restrito (foco baixa renda / compras em atacarejo). |
| **Nutricionista Parceira / Validadora (CRN)** | **Usuária Direta Operacional/Clínica (Portal Web).** Revisa, edita e valida os relatórios semanais gerados pela API antes de irem para os alunos. | • Credibilidade técnica e segurança ética perante o CFN.<br>• Agilidade para revisar relatórios sem ouvir dezenas de áudios brutos.<br>• Visibilidade sobre restrições/alergias e gasto de treino. | • Painel de relatórios semanais pré-calculados ("palpite" da API).<br>• Editor de recomendações e metas semanais.<br>• Visualização do balizador Compras × Consumo × Guia Brasileiro. | • Não pode aprovar relatórios cegos sem margem de confiança.<br>• Tempo de revisão limitado por aluno. |
| **Gestor / Treinador da Assessoria de Corrida (CNPJ)** | **Cliente Contratante (B2B) e Usuário Administrativo (Portal Web).** Paga a assinatura do sistema e gerencia quais alunos (CPFs) têm acesso. | • Aumento da performance, saúde e retenção dos alunos na assessoria.<br>• Controle simples de alunos ativos/inativos.<br>• Alinhamento entre carga de treino e suporte nutricional. | • Gestão de vínculo de CPFs (inclusão e bloqueio de alunos).<br>• Indicadores gerais de engajamento da turma e alertas de atenção nutricional `[Hipótese]`. | • Custo da assinatura precisa caber na mensalidade da assessoria.<br>• Não pode acessar dados clínicos/financeiros sigilosos do aluno (LGPD). |
| **Idealizadora / Equipe Palpite (Belkis)** | **Patrocinadora / Cliente do Projeto e Administradora da Plataforma.** Define as diretrizes técnicas (Engenharia de Alimentos) e o modelo de negócios. | • Viabilizar o MVP junto às assessorias de corrida.<br>• Resolver o desafio de credibilidade das medidas imprecisas.<br>• Gerar impacto social e nutricional real. | • Motor de cruzamento (Perfil + Compras + Voz + Guia Brasileiro).<br>• Controle de assinaturas B2B (CNPJ). | • Escopo enxuto de MVP (sem Strava, sem Maps, sem exames metabólicos e sem white-label). |
| **Órgãos Reguladores e Referenciais (CFN, Ministério da Saúde, ANPD)** | **Stakeholders Indiretos / Reguladores.** Influenciam as regras legais, sanitárias e de privacidade do sistema. | • Proteção de dados sensíveis de saúde dos cidadãos (LGPD/ANPD).<br>• Exercício ético da nutrição sob supervisão de profissional habilitado (CFN).<br>• Fomento às diretrizes oficiais do Guia Alimentar Brasileiro. | • Registro de consentimento LGPD.<br>• Assinatura/identificação da nutricionista no relatório.<br>• Uso fiel das recomendações do Guia Alimentar Brasileiro. | • Proibição de prescrição dietética automatizada sem validação de nutricionista. |

## 2.2. Considerações sobre a Implantação
- **Acesso dos Usuários:** O sistema é dividido em duas interfaces integradas à mesma API em nuvem:
  1. **Aplicativo Mobile (Android/iOS):** Destinado aos corredores (autenticação vinculada ao CPF autorizado).
  2. **Portal Web Responsivo:** Destinado às Nutricionistas (revisão/edição de relatórios) e aos Gestores das Assessorias de Corrida (gestão de CPFs vinculados ao CNPJ).
- **Infraestrutura e Operação:** Requer servidor de aplicação para a API de cálculo nutricional, banco de dados relacional com isolamento por CNPJ (*multi-tenant*), armazenamento da base do Guia Alimentar Brasileiro / Tabela TACO e integração com serviço de *Speech-to-Text*.

---

# 3. Escopo, Casos de Uso e Modelagem Visual

## 3.1. Escopo Inicial (MVP) e Limitações
- **Incluído no Escopo Inicial (MVP):**
  1. Gestão de acesso B2B2C vinculando CNPJ (Assessoria) a CPFs (Corredores).
  2. Cadastro de perfil do corredor (altura, peso, nascimento, gênero, objetivo, local de compra, lista de compras e restrições `[Hipótese]`).
  3. Registro alimentar por voz (*speech-to-text*) em medidas caseiras e check-in de treino semanal.
  4. Processamento comparativo pela API com base no Guia Alimentar Brasileiro e no balizador Quantidade × Lista de Compras.
  5. Geração de relatório e metas semanais preliminares e fluxo obrigatório de edição/validação por nutricionista no Portal Web.
- **Fora do Escopo Inicial (Limitações):**
  1. Customização *white-label* para cada assessoria.
  2. Integração automática com **Strava** e **Google Maps**.
  3. Estrutura para **exames metabólicos/laboratoriais** e perfil médico.

---

## 3.2. Diagrama de Casos de Uso UML e Detalhamento (Item 9.4 do T1)

### Diagrama de Casos de Uso UML

```mermaid
flowchart LR
    %% Atores
    Corredor(["🏃‍♂️ Corredor / Aluno (CPF)"])
    Nutri(["🩺 Nutricionista (CRN)"])
    Assessoria(["🎽 Gestor da Assessoria (CNPJ)"])
    STT(["🎙️ Serviço Speech-to-Text"])

    %% Fronteira do Sistema
    subgraph Sistema_Palpite ["Sistema Palpite (App Mobile + Portal Web + API)"]
        UC01(["UC01: Gerenciar Vínculo de Alunos (CNPJ ↔ CPF)"])
        UC02(["UC02: Cadastrar Perfil e Lista de Compras"])
        UC03(["UC03: Registrar Consumo Alimentar por Voz e Treino"])
        UC04(["UC04: Gerar Relatório Semanal Preliminar ('Palpite')"])
        UC05(["UC05: Revisar, Editar e Validar Relatório Semanal"])
        UC06(["UC06: Consultar Relatório Semanal e Metas"])
    end

    %% Associações dos Atores
    Assessoria --> UC01
    Corredor --> UC02
    Corredor --> UC03
    Corredor --> UC06
    Nutri --> UC05

    %% Relações entre Casos de Uso e Sistemas Externos
    UC03 -.->|"«include»"| STT
    UC05 -.->|"«include»"| UC04
    UC06 -.->|"«depends on»"| UC05
```

---

### Detalhamento dos 5 Casos de Uso Selecionados (Item 9.4 do T1)

#### Caso de Uso 01 (UC01): Gerenciar Vínculo de Alunos (CNPJ ↔ CPF)
- **Nome:** UC01 – Gerenciar Vínculo de Alunos (CNPJ ↔ CPF)
- **Objetivo:** Permitir que a assessoria de corrida contratante (CNPJ) cadastre, autorize ou inative os CPFs dos alunos corredores que têm direito de acessar o aplicativo *Palpite*.
- **Atores Envolvidos:** Gestor da Assessoria de Corrida (CNPJ).
- **Pré-condições:** O CNPJ da assessoria deve possuir assinatura ativa no sistema *Palpite* e o gestor deve estar autenticado no Portal Web.
- **Fluxo Principal:**
  1. O Gestor da Assessoria acessa a área "Meus Alunos (CPFs Vinculados)" no Portal Web.
  2. O sistema exibe a lista de alunos atualmente vinculados ao CNPJ e seus respectivos status (`Ativo`, `Pendente de Cadastro`, `Inativo`).
  3. O Gestor seleciona a opção "Adicionar Aluno" e informa o nome, CPF e contato do corredor (e opcionalmente a faixa/nível de treino `[Hipótese]`).
  4. O sistema valida o formato do CPF, registra o vínculo ativo entre o CNPJ e o CPF informado e libera a permissão de primeiro acesso no aplicativo móvel.
- **Fluxos Alternativos e de Exceção:**
  - **FA01 – Inativação de Aluno (Desligamento/Inadimplência):** No passo 3, o Gestor seleciona um aluno existente e aciona "Inativar Vínculo". O sistema altera o status do vínculo para `Inativo`, bloqueando o acesso do corredor a novos relatórios semanais, mas preservando seus dados históricos conforme a LGPD.
  - **FE01 – CPF Inválido ou Já Vinculado:** No passo 4, caso o CPF seja inválido ou já esteja ativo na mesma assessoria, o sistema exibe mensagem de erro e solicita correção.
- **Pós-condições:** O CPF do corredor está devidamente autorizado (ou bloqueado) sob o CNPJ da assessoria para acesso ao aplicativo móvel.

---

#### Caso de Uso 02 (UC02): Cadastrar Perfil do Consumidor e Lista de Compras
- **Nome:** UC02 – Cadastrar Perfil do Consumidor e Lista de Compras
- **Objetivo:** Coletar os dados antropométricos, objetivos, local de compra e a lista/quantidade de compras habituais do corredor para servir de base e balizador ao cálculo nutricional.
- **Atores Envolvidos:** Corredor / Aluno (CPF).
- **Pré-condições:** O CPF do corredor deve estar previamente autorizado por um CNPJ ativo (UC01).
- **Fluxo Principal:**
  1. O Corredor realiza o login no aplicativo móvel *Palpite* informando seu CPF e credenciais.
  2. No primeiro acesso, o sistema solicita o aceite do Termo de Consentimento e Privacidade (LGPD) `[Hipótese]`.
  3. O Corredor preenche os dados do perfil: altura, peso, data de nascimento, gênero, objetivo esportivo/nutricional, onde costuma realizar suas compras (ex.: supermercado, atacarejo, feira) e eventuais alergias/restrições alimentares `[Hipótese]`.
  4. O Corredor informa sua **Lista de Compras** habitual do período (alimentos adquiridos e respectivas quantidades, ex.: 5kg de arroz, 2kg de feijão, 30 ovos).
  5. O sistema valida os campos obrigatórios e salva o Perfil e a Lista de Compras como balizador ativo da semana.
- **Fluxos Alternativos e de Exceção:**
  - **FA01 – Reaproveitamento/Atualização de Lista de Compras Semanal:** Em semanas subsequentes, o Corredor seleciona "Repetir Lista Anterior" e altera apenas os itens ou quantidades que variaram na feira/mercado.
  - **FE01 – Dados Antropométricos Inconsistentes:** Caso o usuário insira valores fora de faixas humanas plausíveis (ex.: peso 5 kg ou altura 400 cm), o sistema destaca o campo e solicita confirmação/correção.
- **Pós-condições:** O perfil do consumidor e sua cesta de compras estão armazenados e prontos para parametrizar a comparação com o Guia Alimentar Brasileiro.

---

#### Caso de Uso 03 (UC03): Registrar Consumo Alimentar por Voz (*Speech-to-Text*) e Treino
- **Nome:** UC03 – Registrar Consumo Alimentar por Voz (*Speech-to-Text*) e Treino
- **Objetivo:** Permitir que o corredor registre rapidamente o que consumiu (em medidas caseiras) utilizando comando de voz, bem como seu volume de treino semanal, sem alterar sua rotina.
- **Atores Envolvidos:** Corredor / Aluno (CPF) (Ator Primário) e Serviço de *Speech-to-Text* (Ator Secundário).
- **Pré-condições:** O Corredor deve estar autenticado no aplicativo e possuir seu perfil básico cadastrado (UC02).
- **Fluxo Principal:**
  1. O Corredor aciona o botão "Registrar por Voz" na tela principal do aplicativo.
  2. O Corredor fala o que consumiu na refeição e as medidas caseiras aproximadas (ex.: *"No almoço comi duas escumadeiras de arroz, uma concha de feijão, dois ovos cozidos e uma banana"*).
  3. O aplicativo envia o áudio ao serviço de *Speech-to-Text*, que transcreve a fala e identifica os alimentos e medidas caseiras correspondentes na base do Guia Alimentar Brasileiro.
  4. O aplicativo exibe cartões visuais rápidos com os itens identificados para confirmação com um toque pelo Corredor `[Hipótese]`.
  5. O Corredor confirma o registro (e, no fechamento semanal, informa a carga/frequência de treinos realizados na semana `[Hipótese]`).
  6. O sistema armazena o registro alimentar vinculado à semana corrente do corredor.
- **Fluxos Alternativos e de Exceção:**
  - **FA01 – Edição Rápida Antes de Confirmar:** No passo 4, caso a transcrição tenha interpretado um item incorretamente, o Corredor toca sobre o item para corrigir a quantidade ou regravar.
  - **FE01 – Áudio Incompreensível ou Ruído Excessivo:** No passo 3, se o serviço de voz retornar baixa confiança na transcrição, o sistema exibe um aviso amigável pedindo para repetir o áudio ou digitar o item de forma simplificada.
  - **FE02 – Alimento Regional ou Prato Composto Não Encontrado:** Caso o alimento citado não possua correspondência exata na tabela nutricional, o sistema o associa à categoria geral do Guia Alimentar Brasileiro (*in natura*, processado ou ultraprocessado) e adiciona a marcação `[Item Aproximado]` para revisão da nutricionista.
- **Pós-condições:** O consumo alimentar e o esforço semanal de treino estão registrados para o processamento do relatório semanal.

---

#### Caso de Uso 04 (UC04): Revisar, Editar e Validar Relatório Semanal no Portal Web
- **Nome:** UC04 – Revisar, Editar e Validar Relatório Semanal no Portal Web (inclui geração do *Palpite* pela API)
- **Objetivo:** Gerar a análise comparativa semanal pela API e permitir que a nutricionista revise, edite e valide tecnicamente o relatório e as metas semanais antes de sua liberação ao corredor.
- **Atores Envolvidos:** Nutricionista (CRN).
- **Pré-condições:** Fechamento do ciclo semanal de um corredor ativo com perfil/lista de compras cadastrados; Nutricionista autenticada no Portal Web.
- **Fluxo Principal:**
  1. Ao final do ciclo semanal, a API do *Palpite* cruza automaticamente: (a) perfil antropométrico e gasto de treino do corredor, (b) Lista/Quantidade de Compras declarada (balizador), (c) registros alimentares por voz da semana e (d) parâmetros do **Guia Alimentar para a População Brasileira**, gerando um **Relatório Semanal Preliminar ("O Palpite")** com status `Aguardando Validação`.
  2. A Nutricionista acessa sua fila de trabalho no Portal Web e seleciona o relatório preliminar do corredor.
  3. O sistema exibe de forma estruturada o comparativo entre *o que o aluno consumiu* vs. *o que deveria consumir*, o teto da lista de compras, eventuais flags de `[Item Aproximado]` e a proposta de metas para a próxima semana.
  4. A Nutricionista analisa os dados, realiza edições ou ajustes necessários nas recomendações e metas semanais (garantindo respeito ao orçamento e à rotina do aluno) e aciona "Validar e Liberar Relatório".
  5. O sistema altera o status do relatório para `Validado`, anexa o nome e número de CRN da nutricionista, registra data/hora e disponibiliza o relatório ao aplicativo do corredor.
- **Fluxos Alternativos e de Exceção:**
  - **FA01 – Aprovação sem Edição Textual:** No passo 4, caso o relatório preliminar gerado pela API já esteja plenamente adequado ao caso do aluno, a Nutricionista apenas confirma a validação sem necessidade de reescrever as metas.
  - **FE01 – Baixa Amostragem de Registros Diários na Semana:** Caso o corredor tenha registrado refeições por voz em poucos dias da semana (< 3 dias) `[Hipótese]`, a API gera o relatório preliminar apoiado prioritariamente na **Lista de Compras** e exibe um aviso de "Baixa Amostragem Diária" para que a Nutricionista oriente o aluno sem assumir precisão calórica diária.
  - **FE02 – Identificação de Risco Nutricional ou Restrição Grave:** Caso a Nutricionista identifique déficit calórico severo incompatível com o treino ou conflito com alergia/patologia, ela substitui a meta automática por uma orientação de segurança e emite um alerta de atenção nutricional.
- **Pós-condições:** O relatório semanal encontra-se validado por profissional habilitada (CRN) e liberado para visualização do corredor no aplicativo.

---

#### Caso de Uso 05 (UC05): Consultar Relatório Semanal Validado e Metas no App
- **Nome:** UC05 – Consultar Relatório Semanal Validado e Metas no App
- **Objetivo:** Permitir que o corredor visualize a análise semanal da sua alimentação (o que comeu vs. o que precisa conforme o Guia Alimentar Brasileiro) e suas metas práticas para a nova semana, após validação da nutricionista.
- **Atores Envolvidos:** Corredor / Aluno (CPF).
- **Pré-condições:** O relatório semanal daquele corredor deve ter sido validado pela nutricionista no Portal Web (UC04).
- **Fluxo Principal:**
  1. O sistema envia uma notificação ao aplicativo do Corredor informando que seu Relatório Semanal foi validado pela nutricionista.
  2. O Corredor abre o aplicativo e acessa a aba "Meu Relatório e Metas da Semana".
  3. O sistema exibe o resumo visual comparativo (nutrientes e grupos do Guia Alimentar Brasileiro consumidos vs. recomendados para seu perfil e treino), as observações editadas/validadas pela nutricionista (com identificação do CRN) e as **Metas Semanais** sugeridas a partir dos alimentos que ele já compra.
  4. O Corredor visualiza as metas e inicia o novo ciclo semanal.
- **Fluxos Alternativos e de Exceção:**
  - **FE01 – Relatório Ainda em Validação:** Caso o Corredor acesse a aba antes da revisão da nutricionista, o sistema exibe o status *"Seu relatório semanal está sendo revisado pela nutricionista e estará disponível em breve"*, impedindo a exibição de dados brutos não validados.
- **Pós-condições:** O corredor toma ciência do seu diagnóstico nutricional semanal e das metas práticas ajustadas à sua rotina.

---

## 3.3. Mapa Mental da Elicitação (Item 9.5 do T1)

O mapa mental abaixo organiza visualmente todas as dimensões levantadas na entrevista com a cliente e aprofundadas na sessão do BMAD:

```mermaid
flowchart LR
    Root(("🥗 PROJETO PALPITE<br>(FoodTech B2B2C)"))

    %% Ramos Principais
    Obj["🎯 1. Objetivos e Necessidades"]
    Stk["👥 2. Usuários e Stakeholders"]
    Func["⚙️ 3. Funcionalidades (MVP)"]
    Dom["📚 4. Conceitos do Domínio"]
    RN["📏 5. Regras de Negócio"]
    Rest["🚫 6. Restrições e Fora do MVP"]
    RNF["🛡️ 7. Requisitos Não Funcionais"]
    Int["🔌 8. Integrações"]
    Exc["⚠️ 9. Exceções"]
    Duv["❓ 10. Dúvidas e Pendências (Validação)"]

    Root --> Obj
    Root --> Stk
    Root --> Func
    Root --> Dom
    Root --> RN
    Root --> Rest
    Root --> RNF
    Root --> Int
    Root --> Exc
    Root --> Duv

    %% Detalhes de cada ramo
    Obj --> Obj1["Alinhar treino de corrida e nutrição"]
    Obj --> Obj2["Respeitar orçamento (foco baixa renda) e rotina"]
    Obj --> Obj3["Conscientizar sobre o que já compra"]

    Stk --> Stk1["Corredor de Rua / Aluno (CPF - App Mobile)"]
    Stk --> Stk2["Nutricionista Validadora (CRN - Portal Web)"]
    Stk --> Stk3["Assessoria de Corrida (CNPJ Contratante)"]
    Stk --> Stk4["Belkis (Idealizadora / Eng. de Alimentos)"]

    Func --> Func1["Login vinculado CNPJ ↔ CPF"]
    Func --> Func2["Cadastro: Altura, peso, nasc., gênero, objetivo, local e lista de compras"]
    Func --> Func3["Registro alimentar por voz (Speech-to-Text)"]
    Func --> Func4["Geração de Relatório e Metas Semanais pela API"]
    Func --> Func5["Edição e Validação do Relatório pela Nutri no Portal"]

    Dom --> Dom1["Guia Alimentar para a População Brasileira (Gov)"]
    Dom --> Dom2["Medidas Caseiras vs. Balizador (Qtd x Compra)"]
    Dom --> Dom3["Gasto Calórico Semanal de Corrida"]

    RN --> RN1["RN01: Acesso exclusivo para CPF ativo em CNPJ assinante"]
    RN --> RN2["RN02: Lista de compras baliza imprecisão da fala"]
    RN --> RN3["RN03: Nenhum relatório vai ao aluno sem validação da Nutri"]

    Rest --> Rest1["NÃO é White-Label (marca única Palpite)"]
    Rest --> Rest2["Fora do MVP: Integração com Strava e Google Maps"]
    Rest --> Rest3["Fora do MVP: Exames metabólicos / médicos"]

    RNF --> RNF1["LGPD: Dados sensíveis de saúde e sigilo perante o CNPJ"]
    RNF --> RNF2["CFN: Identificação e responsabilidade técnica da Nutri"]
    RNF --> RNF3["Usabilidade: Baixa fricção (<= 3 toques no app)"]
    RNF --> RNF4["Credibilidade técnica mesmo com entrada imprecisa"]

    Int --> Int1["MVP: API de Speech-to-Text e Base Guia Alimentar Gov"]
    Int --> Int2["Pós-MVP: Strava, Google Maps, Plataformas de Treino"]

    Exc --> Exc1["Áudio com ruído ou alimento regional não catalogado"]
    Exc --> Exc2["Corredor com poucos registros na semana (< 3 dias)"]
    Exc --> Exc3["Restrição clínica/alergia ou déficit calórico severo"]

    Duv --> Duv1["PV01: Nutri é custeada pelo Palpite ou pela Assessoria?"]
    Duv --> Duv2["PV02: Carga de treino no MVP é inserida pelo aluno ou treinador?"]
    Duv --> Duv3["PV03: Inclusão de alergias/patologias no cadastro inicial"]
```

---

# 4. Análise Crítica do PRD Gerado pelo BMAD (Item 9.6 do T1)

Conforme exigido na **Seção 8 e Seção 9.6** do trabalho, após a execução do workflow `bmad-prd`, o grupo analisou criticamente o documento gerado pela IA (cujo texto integral consta no **Anexo A** e em [`_bmad-output/planning-artifacts/prd-palpite/prd.md`](../_bmad-output/planning-artifacts/prd-palpite/prd.md)).

Abaixo estão os exemplos de requisitos e informações **acrescentados pelo BMAD** que **não foram fornecidos na entrevista com a cliente**, acompanhados da decisão tomada pelo grupo (**manter como hipótese/premissa para validação**, **modificar** ou **descartar**) e sua justificativa:

| Item no PRD | Informação / Requisito Acrescentado pelo BMAD | Decisão do Grupo | Justificativa Crítica do Grupo |
| :--- | :--- | :--- | :--- |
| **FR-06** | **Coleta de Alergias, Intolerâncias e Patologias no Cadastro Inicial:** O PRD incluiu campos obrigatórios de restrições clínicas e alergias alimentares no onboarding do corredor. | ✅ **Manter como Hipótese / Ponto a Validar com a Cliente** | Na entrevista, a cliente citou apenas *altura, peso, nascimento, gênero, objetivo, onde compra e lista de compra*. Contudo, para que a nutricionista valide recomendações com segurança clínica, saber se o corredor é intolerante a lactose, celíaco, diabético ou alérgico é indispensável. Mantido como hipótese de alta prioridade para validação com a cliente. |
| **FR-08** | **Check-in Manual Simplificado do Volume Semanal de Treino:** Como o Strava ficou fora do MVP, o BMAD especificou uma entrada manual semanal da carga de treino para estimar o gasto calórico. | ✅ **Manter como Premissa Funcional a Validar** | A cliente afirmou na entrevista que *"é importante saber o gasto calórico"*, mas excluiu o Strava do MVP. Sem uma entrada manual (pelo aluno ou treinador), haveria uma lacuna lógica no cálculo. Mantido como premissa para confirmar com a cliente quem informará esse dado no MVP. |
| **FR-10** | **Tela de Confirmação Visual Pós-Áudio (*Speech-to-Text*):** Exibição imediata de cartões com os alimentos e medidas caseiras identificados pela IA após a fala para confirmação com 1 toque. | ✅ **Manter como Hipótese de UX para Validação** | Proposta surgida no BMAD para atacar diretamente o maior desafio citado pela cliente na entrevista (*"passar credibilidade para algo que não tem tanta precisão"*), sem obrigar o usuário a digitar. |
| **NFR-01** | **Restrição de Acesso do CNPJ aos Dados Sensíveis do CPF (LGPD):** O gestor da assessoria gerencia o vínculo do CPF, mas não visualiza os detalhes financeiros/orçamentários nem o diário alimentar íntimo do aluno. | ✅ **Manter como Premissa Legal / RNF** | Embora não discutido em detalhes na entrevista, decorre diretamente da **LGPD (Art. 11)** por tratar de dados sensíveis de saúde e condição socioeconômica. |
| **FR-15** | **Liberação Automática de "Prévia do Relatório" após 24h sem Validação da Nutricionista:** O PRD previa liberar o relatório bruto da IA com aviso de "Prévia não revisada" caso a nutricionista demorasse mais de 24h. | ✏️ **MODIFICAR** | **Justificativa:** Contraria frontalmente a regra estabelecida pela cliente na entrevista (*"USER -> API - Valida -> nutri"*, *"tem que ter uma nutricionista"*) e fere as normas do **CFN** ao entregar orientação nutricional automatizada sem supervisão profissional. **Modificação aplicada:** O relatório **nunca** é liberado sem o aceite da nutricionista; atrasos geram apenas notificações internas de SLA no Portal Web. |
| **FR-04** | **Módulo de Checkout Self-Service B2B com Cobrança Recorrente e Nota Fiscal Automática:** Sistema financeiro completo dentro do Portal Web para cobrança automática por faixa de CPFs. | ✏️ **MODIFICAR** | **Justificativa:** Desnecessário para validar o **MVP**. Construir motor de faturamento fiscal automatizado atrasaria a entrega do núcleo do produto (*treino + nutrição*). **Modificação aplicada:** No MVP, a contratação B2B ocorre comercialmente e o Portal realiza apenas o controle administrativo de ativação do CNPJ e vínculo de CPFs. |
| **FR-12** | **Cálculo de Índice de Pegada de Carbono (CO₂) por Alimento no Relatório Semanal:** Exibição de impacto ambiental individual na cesta de compras do corredor. | ❌ **DESCARTAR (do MVP)** | **Justificativa:** Embora a cliente tenha comentado em seu contexto acadêmico sobre o impacto dos nutrientes na saúde e meio ambiente, ela delimitou explicitamente na entrevista que *"inicialmente, no MVP, a ideia é pegar treino e nutrição"* para assessorias de corrida. |
| **FR-17** | **Ranking Gamificado de Nutrição entre Alunos da Assessoria:** Placar comparativo da qualidade alimentar entre todos os corredores do mesmo CNPJ. | ❌ **DESCARTAR** | **Justificativa:** Alucinação/acréscimo típico de IA para apps esportivos, mas totalmente inadequado ao contexto do *Palpite*. Expor um ranking nutricional entre alunos de baixa renda/orçamento restrito geraria constrangimento socioeconômico e pressão indevida, além de jamais ter sido pedido pela cliente. |

---

# 5. Evidências da Utilização do BMAD Method (Seção 10 do T1)

## 5.1. Identificação do Ambiente Utilizado (Item 10.1)
- **Ambiente / Ferramenta de IA:** Google Antigravity IDE (integrado ao repositório Git `t1EngRequisitos`).
- **Versão do BMAD Method:** **`v6.12.4`** (Módulos instalados: `core@6.12.4` e `bmm@6.12.4`, com execução de scripts Python via `uv 0.13.7` e Node `v26.13.0`).
- **Configuração de Idioma:** `pt-br` configurado em [`_bmad/config.toml`](../_bmad/config.toml) e [`_bmad/config.user.toml`](../_bmad/config.user.toml).
- **Skills e Workflows Utilizados:** `bmad-help`, `bmad-customize`, `bmad-party-mode` e `bmad-prd`.

---

## 5.2. Composição da Sessão: Proposta Inicial, Alterações e Justificativa (Item 10.2)

*(O registro completo desta etapa também está arquivado em [`docs/etapa5-participantes-elicitacao.md`](./etapa5-participantes-elicitacao.md) e configurado tecnicamente em [`_bmad/custom/bmad-party-mode.toml`](../_bmad/custom/bmad-party-mode.toml)).*

1. **Composição Inicialmente Sugerida pelo BMAD (após envio do prompt obrigatório da Seção 5):**
   - **5 Agentes Nativos do BMAD:** 📊 Mary (`bmad-agent-analyst` – Analista de Negócios), 📋 John (`bmad-agent-pm` – Product Manager), 🎨 Sally (`bmad-agent-ux-designer` – UX Designer), 🏗️ Winston (`bmad-agent-architect` – System Architect) e 💻 Amelia (`bmad-agent-dev` – Senior Software Engineer).
   - **4 Personas de Stakeholders Simulados:** 🥗 Belkis (`belkis-cliente` – Idealizadora/Eng. de Alimentos), 🩺 Dra. Camila (`camila-nutri` – Nutricionista Validadora), 🏃‍♂️ Carlos (`carlos-corredor` – Corredor de Rua) e 🎽 Rodrigo (`rodrigo-assessoria` – Dono da Assessoria de Corrida CNPJ).

2. **Análise Crítica e Alterações Realizadas pelo Grupo:**
   - **Exclusão da Agente `bmad-agent-dev` (Amelia – Desenvolvedora Sênior):** O grupo decidiu retirar a desenvolvedora da sessão de elicitação porque seu foco em implementação de código e testes unitários (*red-green-refactor*) é prematuro nesta etapa e desviaria a discussão do problema de negócio. Os requisitos não funcionais e de arquitetura ficaram sob responsabilidade do agente **Winston (`bmad-agent-architect`)**.
   - **Refinamento da Persona `carlos-corredor`:** Ajustada pelo grupo para refletir simultaneamente o corredor amador de assessoria e o consumidor com restrição orçamentária (compras em atacarejo e baixa tolerância a apps burocráticos).
   - **Justificativa para Não Inclusão de Persona "Médico":** Embora a palavra "Médico" e "Exames metabólicos" apareçam nas notas brutas da entrevista, a cliente declarou expressamente que **exames metabólicos não entram no MVP**. Assim, o grupo manteve apenas a **Nutricionista (Dra. Camila)** como profissional de saúde na sessão.

3. **Composição Final Utilizada (`palpite-elicitacao` – 8 participantes):**
   - **Agentes do Método BMAD (4):** 📊 Mary (*Business Analyst*), 📋 John (*Product Manager*), 🎨 Sally (*UX Designer*), 🏗️ Winston (*System Architect*).
   - **Personas do Domínio (4):** 🥗 Belkis (*Cliente*), 🩺 Dra. Camila (*Nutricionista*), 🏃‍♂️ Carlos (*Corredor de Rua*), 🎽 Rodrigo (*Gestor da Assessoria CNPJ*).

---

## 5.3. Registro da Sessão de Party Mode e Evidências das Intervenções do Grupo (Itens 10.3 e 10.4)

*(A transcrição completa de todas as falas encontra-se em [`docs/etapa6-7-registro-party-mode.md`](./etapa6-7-registro-party-mode.md) e o arquivo de memória gerado pelo BMAD em [`_bmad-output/party-mode/memories/palpite-elicitacao/.memlog.md`](../_bmad-output/party-mode/memories/palpite-elicitacao/.memlog.md)).*

Durante a sessão, **o grupo conduziu ativamente a investigação** por meio de **5 rodadas estruturadas de perguntas**, sem jamais pedir à IA para "gerar os requisitos sozinha":

1. **Intervenção 1 – Vinicius Faraco (Confronto de Regras de Negócio B2B e Lacunas da Entrevista):**
   - *Pergunta formulada por Vinicius Faraco:* Confrontou Rodrigo (CNPJ), Dra. Camila (Nutri) e Mary (Analista) sobre quem custeia/fornece a nutricionista validadora, o que ocorre com o histórico do CPF caso o aluno saia da assessoria e como o gasto calórico entra no sistema sem o Strava no MVP.
   - *Resultado:* Estabeleceu a regra de negócio de preservação do histórico do titular (LGPD) mesmo com inativação do vínculo CNPJ, identificou a pendência comercial sobre a alocação da nutricionista e definiu a hipótese de check-in manual de treino no MVP.
2. **Intervenção 2 – Gustavo Fernandes (Investigação do Desafio de Precisão de Medidas × Usabilidade por Voz):**
   - *Pergunta formulada por Gustavo Fernandes:* Questionou Sally (UX), Winston (Arquiteto) e Dra. Camila sobre como conciliar a fala informal do corredor (*"duas escumadeiras de arroz"*) com a exigência de precisão e agilidade da nutricionista no Portal Web.
   - *Resultado:* Esclareceu o papel matemático da **Lista/Quantidade de Compras como balizador de teto**, combinado à Tabela de Medidas Caseiras, ao Guia Alimentar Brasileiro e a uma confirmação visual rápida pós-áudio.
3. **Intervenção 3 – Eduardo Lopes (Exploração de Casos de Exceção e Descoberta de Lacuna de Saúde):**
   - *Pergunta formulada por Eduardo Lopes:* Investigou o que acontece em caso de áudio com ruído/prato regional não catalogado, reprovação do relatório por risco clínico, baixa frequência de registros na semana e atraso da nutricionista.
   - *Resultado:* Descobriu uma **lacuna crítica nos dados da entrevista** (ausência de alergias/intolerâncias no cadastro inicial) e mapeou os 4 fluxos de exceção detalhados nos Casos de Uso.
4. **Intervenção 4 – Bruno Flores (Elicitação de Requisitos Não Funcionais e Restrições Regulatórias):**
   - *Pergunta formulada por Bruno Flores:* Questionou Winston e Mary sobre proteção de dados sensíveis (LGPD), isolamento entre CNPJs, tempo de resposta do *speech-to-text* e exigências do CFN.
   - *Resultado:* Especificou os 5 Requisitos Não Funcionais (RNF01 a RNF05), incluindo o sigilo dos dados alimentares/financeiros do aluno perante o empregador/assessoria (CNPJ).
5. **Intervenção 5 – Bernardo Behar e Joaquim Behar (Verificação Final de Encerramento e Auditoria de Suposições da IA):**
   - *Pergunta formulada por Bernardo Behar e Joaquim Behar:* Solicitaram a todos os participantes a separação estrita entre fatos da entrevista e hipóteses surgidas na sessão, levantando as pendências finais.

---

## 5.4. Registro de Encerramento e Rastreabilidade das Informações (Item 10.5 e Seção 11)

A tabela abaixo demonstra a **coerência e rastreabilidade completa** (**Entrevista com a Cliente → Elicitação BMAD → Análise do Grupo → Artefatos Produzidos**), distinguindo claramente a origem de cada informação:

| Informação / Requisito | Origem da Informação | Classificação e Tratamento nos Artefatos |
| :--- | :--- | :--- |
| Modelo B2B para Assessorias de Corrida (CNPJ), acesso restrito por CPF (não *white-label*), app mobile + portal web. | **Fornecida pela Cliente na Entrevista** | **Requisito Confirmado** (Visão do Produto, RN01, UC01). |
| Cadastro com altura, peso, nascimento, gênero, objetivo, onde compra e lista de compras; entrada por voz (*speech-to-text*). | **Fornecida pela Cliente na Entrevista** | **Requisito Confirmado** (UC02, UC03). |
| Uso do Guia Alimentar Brasileiro, balizador Quantidade × Compra de alimentos e edição/validação semanal por nutricionista. | **Fornecida pela Cliente na Entrevista** | **Requisito Confirmado** (RN02, RN03, UC04, UC05). |
| Exclusão de Strava, Google Maps e exames metabólicos do escopo do MVP. | **Fornecida pela Cliente na Entrevista** | **Restrição de Escopo Confirmada** (Seção 1.5 e 3.1). |
| Inclusão de **alergias, intolerâncias e restrições clínicas** no cadastro inicial do corredor. | **Surgida na Discussão com Agentes/Personas (Party Mode)** | **Mantida como Hipótese / Pendência de Validação (PV03)** para segurança clínica (UC02, Seção 4). |
| Confirmação visual rápida pós-áudio e relatório apoiado na Lista de Compras quando houver poucos registros diários na semana. | **Surgida na Discussão com Agentes/Personas + Interpretação do Grupo** | **Mantida como Hipótese de Design/Exceção (PV04)** (UC03, UC04). |
| Definição de quem custeia/fornece a nutricionista (equipe *Palpite* vs. Assessoria) e quem insere a carga de treino semanal sem Strava. | **Questão Identificada pelo Grupo no Confronto Entrevista × BMAD** | **Registrada como Pendência de Validação com a Cliente (PV01 e PV02)**. |
| Sigilo dos dados sensíveis alimentares/orçamentários do CPF perante o gestor do CNPJ (LGPD) e registro do CRN no relatório (CFN). | **Interpretação Técnica/Regulatória do Grupo + Arquiteto BMAD** | **Mantida como Premissa Regulatória / RNF (RNF01 e RNF05)**. |
| Liberação automática de "prévia não revisada" após 24h, checkout fiscal automático no MVP, pegada de CO₂ e ranking gamificado entre alunos. | **Sugerida / Presumida pela IA na Geração do PRD (`bmad-prd`)** | **Modificada ou Descartada pelo Grupo na Análise Crítica do PRD (Seção 4)**. |

---

# 6. Anexo A – PRD Produzido pelo BMAD Method (Item 10.6)

*(Abaixo encontra-se a reprodução integral do artefato gerado pelo workflow `bmad-prd` em [`_bmad-output/planning-artifacts/prd-palpite/prd.md`](../_bmad-output/planning-artifacts/prd-palpite/prd.md), preservando as marcações originais `[ASSUMPTION]` que foram objeto da Análise Crítica na Seção 4 deste relatório).*

---

> ### Product Requirements Document (PRD) – Palpite (MVP)
> - **Status:** `final` | **Workflow:** `bmad-prd` | **Idioma:** `pt-br`
>
> #### 1. Visão Geral e Propósito do Produto
> O **Palpite** é uma plataforma *FoodTech* (Aplicativo Mobile + Portal Web + API de Análise Nutricional) voltada à orientação alimentar acessível, baseada no perfil de compra, orçamento e rotina do consumidor, utilizando como referencial técnico oficial o **Guia Alimentar para a População Brasileira** (Ministério da Saúde) e tabelas nacionais de composição de alimentos.
> Em seu **MVP**, opera no modelo **B2B2C por assinatura**, comercializado para **Assessorias de Corrida (CNPJ)**, vinculando os alunos corredores (**CPF**) no aplicativo móvel e validando os relatórios semanais por meio de uma **Nutricionista** em um Portal Web.
>
> #### 2. Requisitos Funcionais Gerados no PRD (`bmad-prd`)
> - **FR-01 (Controle de Acesso Vinculado):** Login no app móvel restrito a CPFs ativos sob o CNPJ de uma assessoria assinante.
> - **FR-02 (Gestão de CPFs pelo CNPJ):** Inclusão, consulta e inativação de CPFs pelo gestor da assessoria no Portal Web.
> - **FR-03 (Preservação de Histórico do CPF) `[ASSUMPTION]`:** Suspensão de acesso ao inativar vínculo com preservação do histórico sob titularidade do CPF.
> - **FR-04 (Checkout Self-Service de Faturamento B2B via Cartão/Pix) `[ASSUMPTION]`:** Módulo financeiro automatizado com cobrança recorrente e emissão automática de nota fiscal. *(Nota: Modificado pelo grupo na Análise Crítica).*
> - **FR-05 (Cadastro de Perfil do Corredor):** Coleta de nome, CPF, nascimento, gênero, altura, peso, objetivo, onde compra e lista de compras.
> - **FR-06 (Cadastro de Alergias e Restrições Clínicas) `[ASSUMPTION]`:** Campos obrigatórios de alergias, intolerâncias e patologias no cadastro inicial. *(Nota: Mantido como hipótese para validação).*
> - **FR-07 (Registro de Lista de Compras e Orçamento):** Cadastro e atualização de itens e quantidades compradas no período.
> - **FR-08 (Informação de Volume/Gasto de Treino Semanal no MVP) `[ASSUMPTION]`:** Registro manual simplificado da carga de treino semanal na ausência do Strava. *(Nota: Mantido como premissa para validação).*
> - **FR-09 (Entrada de Refeições por Voz):** Captura de áudio com conversão *speech-to-text* de alimentos e medidas caseiras.
> - **FR-10 (Confirmação Visual de Medidas Caseiras) `[ASSUMPTION]`:** Cartões visuais pós-áudio para confirmação rápida pelo usuário. *(Nota: Mantido como hipótese de UX).*
> - **FR-11 (Motor de Comparação com o Guia Alimentar Brasileiro):** Cruzamento de consumo, balizador Quantidade × Compra de Alimentos, perfil/treino e Guia Alimentar Brasileiro.
> - **FR-12 (Cálculo de Índice de Pegada Ecológica e Carbono da Cesta de Compras) `[ASSUMPTION]`:** Score numérico de emissão de CO₂ por item da lista de compras. *(Nota: Descartado do MVP pelo grupo).*
> - **FR-13 (Geração do Relatório Semanal Preliminar – "O Palpite"):** Consolidação semanal pela API com status `Aguardando Validação`.
> - **FR-14 (Edição e Validação Obrigatória pela Nutricionista):** Revisão, edição e aprovação do relatório semanal no Portal Web com registro de CRN.
> - **FR-15 (Liberação de Prévia Automática após 24h sem Validação) `[ASSUMPTION]`:** Liberação automática da versão preliminar caso a nutricionista não valide em 24h. *(Nota: Modificado/Rejeitado pelo grupo na Análise Crítica por violar regra de negócio e CFN).*
> - **FR-16 (Visualização do Relatório e Metas no App):** Exibição do relatório validado e metas semanais no aplicativo do corredor.
> - **FR-17 (Ranking Gamificado de Nutrição entre Corredores da Assessoria) `[ASSUMPTION]`:** Placar comparativo entre alunos do mesmo CNPJ. *(Nota: Descartado pelo grupo na Análise Crítica).*
>
> #### 3. Requisitos Não Funcionais Gerados no PRD (`bmad-prd`)
> - **NFR-01 (Privacidade e Conformidade com a LGPD) `[ASSUMPTION]`:** Sigilo dos dados sensíveis de saúde e orçamento perante o CNPJ contratante.
> - **NFR-02 (Isolamento de Dados Multi-Tenant):** Isolamento lógico estrito entre diferentes CNPJs.
> - **NFR-03 (Desempenho do Speech-to-Text) `[ASSUMPTION]`:** Retorno da transcrição em até 5 segundos.
> - **NFR-04 (Usabilidade e Baixa Fricção):** Registro por voz em até 3 interações.
> - **NFR-05 (Conformidade Ética / CFN):** Identificação obrigatória do CRN da nutricionista validadora e referência ao Guia Alimentar Brasileiro.
