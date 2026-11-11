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

# 6. Anexo A – Transcrição Integral da Sessão de Elicitação em Party Mode (Organizada por Rodadas)

Registro integral do diálogo conduzido na sessão de *Party Mode* (`bmad-party-mode`, sala `palpite-elicitacao`), em ordem cronológica.
**Leitura importante:** **Mary**, **John**, **Sally** e **Winston** são agentes nativos do método BMAD (`v6.12.4`) interpretados por IA. Os participantes **Belkis**, **Dra. Camila**, **Carlos** e **Rodrigo** são **personas simuladas** configuradas pelo grupo em `_bmad/custom/bmad-party-mode.toml` para representar perspectivas de stakeholders; suas falas e propostas constituem simulações de apoio à investigação e não são respostas nem decisões confirmadas da cliente real.

---

### 01 · Grupo (Solicitação de Proposta de Participantes – Etapa 5)
> *"Analise o caso apresentado (Projeto Palpite – FoodTech baseada no perfil de compra do consumidor voltada a assessorias de corrida) e proponha os agentes e/ou personas que deveriam participar de uma sessão de elicitação de requisitos. Para cada participante, indique seu papel, interesses relacionados ao sistema e contribuição esperada. Diferencie agentes do BMAD de personas simuladas. Não inicie a elicitação antes que o grupo analise a proposta."*

### 02 · Proposta Inicial de Composição (BMAD)
Proposta inicial apresentada pela ferramenta: cinco agentes nativos do BMAD e quatro personas simuladas de stakeholders do domínio. As personas são representações hipotéticas e não substituem entrevistas reais.

| Participante | Tipo | Papel, Interesses e Contribuição Proposta |
| :--- | :--- | :--- |
| **📊 Mary (`bmad-agent-analyst`)** | Agente BMAD | **Analista de Negócios:** facilitar a elicitação, investigar regras B2B2C (vínculo CNPJ ↔ CPF), uso do Guia Alimentar Brasileiro, identificar lacunas e distinguir evidência da entrevista de hipótese. |
| **📋 John (`bmad-agent-pm`)** | Agente BMAD | **Gerente de Produto:** investigar objetivos, prioridades e limites do escopo inicial (MVP), garantindo exclusão de Strava, Maps, exames metabólicos e white-label. |
| **🎨 Sally (`bmad-agent-ux-designer`)** | Agente BMAD | **UX Designer:** explorar a jornada de uso do corredor por voz (*speech-to-text*) em medidas caseiras sem alterar sua rotina, e a usabilidade do Portal Web da nutricionista. |
| **🏗️ Winston (`bmad-agent-architect`)** | Agente BMAD | **Arquiteto de Sistemas:** examinar decisões técnicas, privacidade de dados sensíveis de saúde (LGPD), isolamento de acesso entre diferentes CNPJs e processamento de voz. |
| **💻 Amelia (`bmad-agent-dev`)** | Agente BMAD | **Desenvolvedora Sênior:** transformar ideias em código, estrutura de banco de dados e testes automatizados (*red-green-refactor*). |
| **🥗 Belkis (`belkis-cliente`)** | Persona Simulada | **Idealizadora / Engenheira de Alimentos:** representar a visão do produto, o balizador Quantidade × Compra de alimentos e o equilíbrio entre propósito social e negócio B2B. |
| **🩺 Dra. Camila (`camila-nutri`)** | Persona Simulada | **Nutricionista Validadora (Portal Web):** representar o rigor ético do CFN, a preocupação com medidas caseiras imprecisas e a rotina de revisão e edição de relatórios semanais. |
| **🏃‍♂️ Carlos (`carlos-corredor`)** | Persona Simulada | **Corredor de Rua / Aluno (App Mobile):** representar o usuário final com rotina corrida e orçamento restrito (compras em atacarejo), que deseja praticidade por áudio sem pesar comida. |
| **🎽 Rodrigo (`rodrigo-assessoria`)** | Persona Simulada | **Dono e Treinador da Assessoria (CNPJ):** representar o contratante B2B interessado na retenção dos alunos, gestão de CPFs ativos/inativos e custo-benefício da assinatura. |

*Pergunta ao grupo: aprovam a composição ou desejam incluir, excluir ou alterar participantes antes de iniciarmos o Party Mode?*

---

### 03 · Grupo (Análise Crítica e Decisão sobre a Composição)
> *"Analisamos criticamente a proposta inicial e definimos três decisões antes de iniciar a sessão:*
> *1. **Exclusão da agente Amelia (`bmad-agent-dev`):** O papel dela é voltado à codificação e testes unitários, o que é prematuro durante a elicitação de requisitos de negócio e usuário; as restrições técnicas e de arquitetura já estão cobertas pelo Winston.*
> *2. **Refinamento da persona Carlos (`carlos-corredor`):** Ajustamos seu perfil para representar explicitamente tanto o corredor amador vinculado a uma assessoria quanto o consumidor de baixa renda/orçamento controlado (que compra por mês/quinzena em atacarejo e não consegue seguir dietas caras).*
> *3. **Não inclusão de persona de Médico:** Embora 'médico' e 'exames metabólicos' apareçam nas anotações preliminares da entrevista, a cliente definiu que exames metabólicos não entram no MVP. Portanto, mantemos apenas a Dra. Camila (Nutricionista) como profissional de saúde.*
> *Com essa composição final (4 agentes BMAD: Mary, John, Sally e Winston; e 4 personas simuladas: Belkis, Dra. Camila, Carlos e Rodrigo), podemos iniciar a sessão em Party Mode."*

---

### 04 · Abertura da Elicitação em Party Mode (Roda · Agentes e Personas Simuladas)
A sessão iniciou na sala `palpite-elicitacao` com **Mary**, **John**, **Sally** e **Winston** (agentes BMAD) e as personas simuladas **Belkis**, **Dra. Camila**, **Carlos** e **Rodrigo**.

- **🥗 Belkis — persona simulada:** Olá, pessoal! O **Palpite** nasceu para ajudar corredores de rua a comerem melhor usando o **Guia Alimentar para a População Brasileira**, respeitando a rotina e o bolso deles. No MVP, vamos vender a assinatura para o CNPJ das assessorias de corrida, vinculando o CPF de cada aluno sob a marca única *Palpite* (não é *white-label*), e todo relatório semanal passa pela validação de uma nutricionista no Portal Web.
- **🏃‍♂️ Carlos — persona simulada:** Ótimo não querer mudar minha rotina, Belkis, porque eu compro tudo no atacarejo e não tenho tempo nem dinheiro pra ficar pesando comida em balança! Se eu puder só mandar um áudio falando *"hoje comi duas escumadeiras de arroz, feijão, ovo e corri 8 km"*, aí eu uso.
- **🩺 Dra. Camila — persona simulada:** Carlos, eu entendo a sua correria, mas "duas escumadeiras" de que tamanho? Belkis, se o sistema vai gerar um relatório semanal com o meu nome e meu CRN assinando embaixo, eu preciso ter certeza de que o algoritmo não está inventando calorias nem ignorando uma hipertensão ou intolerância! Além disso, se a integração com o Strava ficou fora do MVP, de onde vem o gasto calórico real do treino dele?
- **🎽 Rodrigo — persona simulada:** Boa pergunta, Dra. Camila! Como dono da assessoria que vai pagar a mensalidade desse sistema no meu CNPJ, eu também quero saber: quem passa o treino da semana pro Palpite sou eu no portal, ou é o próprio Carlos no app? E mais: essa nutricionista que valida o relatório semanal é contratada pela minha assessoria ou já vem inclusa na assinatura do Palpite?
- **📊 Mary — agente BMAD:** Excelente! Já na abertura surgiram três lacunas críticas que não ficaram fechadas na entrevista inicial: **modelo de alocação da nutricionista**, **origem dos dados de treino sem o Strava** e **tratamento da imprecisão nas medidas por voz**.
- **📋 John — agente BMAD:** Pessoal do grupo de Engenharia de Requisitos, qual assunto vocês querem colocar na mesa primeiro?

---

### 05 · Rodada 1 – Pergunta do Grupo (Vinicius Faraco)
> **🗣️ Vinicius Faraco (Grupo):** *"Na entrevista com a Belkis, ficou definido que o app não é white-label, mas restringe o acesso vinculando o CPF do aluno ao CNPJ da assessoria, e que todo relatório semanal precisa ser validado por uma nutricionista no Portal Web. Queremos confrontar a visão do Rodrigo (Assessoria), da Dra. Camila (Nutri) e da Mary (Analista):*
> *1) Essa nutricionista pertence à assessoria ou ao Palpite?*
> *2) O que acontece com o histórico do aluno (CPF) se ele sair da assessoria ou ficar inadimplente?*
> *3) Sem integração com o Strava no MVP, como exatamente o dado de treino/gasto calórico entra no sistema?"*

### 06 · Rodada 1 – Respostas da Roda (Agentes e Personas Simuladas)
- **🎽 Rodrigo — persona simulada (Assessoria CNPJ):** Vou direto ao ponto: na minha assessoria eu tenho treinadores de educação física, não tenho nutricionista contratada na folha! Se eu tiver que contratar uma nutricionista por fora além de pagar a assinatura do **Palpite**, a conta não fecha. Pra mim, ou o Palpite já inclui a validação nutricional no pacote da assinatura, ou permite que uma nutri parceira nossa use o portal se a assessoria já tiver uma. Agora, sobre o CPF: se o aluno parou de pagar a assessoria, eu preciso de um botão simples no Portal do CNPJ para **inativar o vínculo daquele CPF** imediatamente. Não vou pagar licença de ex-aluno!
- **🥗 Belkis — persona simulada (Cliente):** O Rodrigo tocou num ponto central! A ideia da assinatura B2B é justamente entregar a solução completa para a assessoria cuidar do aluno. Na entrevista inicial eu falei que *"tem que ter uma nutricionista"* e que *"nutri/CNPJ acessam o portal"*, mas não ficou detalhado nas notas se a nutricionista é 100% fornecida pelo Palpite ou cadastrada pela assessoria. Na minha visão, o Palpite pode fornecer a validação nutricional como parte do serviço ou permitir vincular nutricionista parceira.
- **📊 Mary — agente BMAD (Analista):** Vamos separar imediatamente o que é **Fato da Entrevista** do que é **Hipótese / Pendência de Validação**:
  - **Confirmado na entrevista:** O acesso vincula CNPJ a CPF, não é *white-label*, existe um Portal Web para Nutri/CNPJ e a nutricionista pode editar e validar o relatório semanal.
  - **Ainda precisa de validação (PV01):** Quem custeia/fornece a nutricionista (se ela faz parte da operação do *Palpite* inclusa na assinatura B2B ou se cada assessoria cadastra a sua).
  - **Proposta para o histórico do CPF:** Pela LGPD, os dados de saúde e consumo pertencem ao titular (o corredor Carlos). Se o CNPJ inativar o vínculo por saída ou inadimplência, o acesso do aluno para gerar novos relatórios é suspenso, mas o histórico permanece vinculado ao CPF dele caso ele migre para outra assessoria ou seja reativado.
- **🏃‍♂️ Carlos — persona simulada (Corredor CPF):** Isso mesmo! Se eu mudar da assessoria do Rodrigo pra outra assessoria que também usa o Palpite, não quero perder meu histórico nem ter que preencher minha altura, peso e lista de compras do zero. E sobre o **treino da semana**: eu já recebo minha planilha de corrida toda segunda-feira. Se não tem Strava no MVP, eu não quero digitar planilha inteira. No máximo escolher no app *"Essa semana corri 3x (leve/moderado/pesado)"* ou falar no áudio!
- **🩺 Dra. Camila — persona simulada (Nutricionista):** Carlos, se você só falar *"corri pesado"*, eu não sei se você gastou 300 kcal ou 1.200 kcal! Rodrigo, já que você é o treinador, não seria mais confiável o treinador informar no Portal a faixa de volume semanal do aluno ou o aluno informar a quilometragem/tempo semanal aproximado?
- **📋 John — agente BMAD (PM):** Para o MVP sem Strava, nossa proposta (**PV02**, sujeita a validação com a cliente) é um check-in semanal simplificado onde o corredor informa a frequência e duração/distância aproximada dos treinos da semana (ou o treinador define a faixa de volume no Portal).

---

### 07 · Rodada 2 – Pergunta do Grupo (Gustavo Fernandes)
> **🗣️ Gustavo Fernandes (Grupo):** *"Carlos quer mandar áudio dizendo 'comi duas escumadeiras de arroz e corri 8km' sem pesar comida, mas a Dra. Camila apontou o risco técnico de validar medidas imprecisas. Perguntamos para Sally (UX), Winston (Arquiteto), Belkis e Dra. Camila: como desenhamos esse fluxo de entrada (lista de compras + relato por voz) para que continue simples para o Carlos, mas dê dados suficientes baseados no Guia Alimentar Brasileiro para a nutricionista validar sem levar meia hora por aluno?"*

### 08 · Rodada 2 – Respostas da Roda (Agentes e Personas Simuladas)
- **🥗 Belkis — persona simulada (Cliente):** Deixa eu lembrar um ponto essencial que destaquei na entrevista: **o grande balizador é a Quantidade × Compra de Alimentos no período!** O Carlos pode não saber quantos gramas exatos tem na escumadeira dele hoje, mas ele sabe que comprou 5kg de arroz, 2kg de feijão, 3 dúzias de ovos e 2kg de frango! Quando cruzamos a **Lista de Compras** (estoque real adquirido) com os relatos por voz da semana e com o **Guia Alimentar para a População Brasileira** do governo, a imprecisão individual de uma refeição é amortecida pelo teto real da compra semanal/mensal!
- **🩺 Dra. Camila — persona simulada (Nutricionista):** Agora faz muito mais sentido clínico, Belkis! Se eu tiver apenas o áudio solto *"comi duas colheres de arroz"*, a margem de erro é enorme. Mas se o sistema usa uma **Tabela Padronizada de Medidas Caseiras** (colher de sopa, concha média, escumadeira) E trava o consumo semanal pelo balizador da **Lista de Compras** que ele cadastrou, eu consigo enxergar a proporção real de nutrientes e de alimentos *in natura* vs. ultraprocessados conforme pede o Guia Alimentar Brasileiro! Só que no meu Portal Web eu não posso ouvir 50 áudios de alunos: preciso receber tudo **já transcrito, calculado em tabela comparativa e com alertas visuais** onde o cálculo estiver duvidoso.
- **🎨 Sally — agente BMAD (UX):** Minha proposta de design para conciliar os dois lados:
  1. **No App do Carlos (Baixa Fricção):** Quando o Carlos aperta o microfone e fala *"Almocei duas escumadeiras de arroz, uma concha de feijão, dois ovos e salada de tomate"*, o app transcreve via *Speech-to-Text* e exibe cartões visuais simples: `[Arroz: 2 escumadeiras (~160g)] [Feijão: 1 concha (~100g)] [Ovo: 2 unid.]`. O Carlos apenas bate o olho e toca em **"Confirmar"** (ou corrige com um toque).
  2. **No Portal Web da Dra. Camila (Produtividade):** Ela visualiza diretamente o **Relatório Semanal Pré-Calculado ("O Palpite")**: Consumo estimado vs. Recomendação do Guia Brasileiro para o perfil (altura, peso, idade, gênero, treino), balizado pela lista de compras dele. Ela edita o texto de orientação quando necessário e clica em **"Validar e Liberar"**.
- **🏃‍♂️ Carlos — persona simulada (Corredor CPF):** Aí sim, Sally! Se eu falar no microfone e já aparecer os bloquinhos só pra eu dar um "OK", eu faço isso em 15 segundos depois do almoço. E a lista de compras eu cadastro quando volto do mercado ou repito a lista da semana anterior alterando só o que mudou!
- **🏗️ Winston — agente BMAD (Arquiteto):** Do ponto de vista técnico, o fluxo fica: Captura de Áudio no App → API *Speech-to-Text* → Mapeamento de entidades (`alimento + medida caseira`) para os itens do **Guia Alimentar Brasileiro / Tabela TACO (TBCA)** → Cruzamento com `(Lista de Compras)` + `(Perfil e Treino)` → Geração do relatório preliminar → Edição e Validação com registro do CRN da nutricionista no Portal Web.
- **📊 Mary — agente BMAD (Analista):** Destaco para o registro do grupo: o uso de *speech-to-text*, o Guia Alimentar Brasileiro e o balizador *Quantidade × Compra de alimentos* vieram da entrevista com a cliente. Já a **tela de confirmação visual rápida em cartões pós-áudio (PV04)** é uma proposta de UX construída aqui na roda para resolver o desafio da imprecisão relatado pela cliente.

---

### 09 · Rodada 3 – Pergunta do Grupo (Eduardo Lopes)
> **🗣️ Eduardo Lopes (Grupo):** *"Queremos explorar as exceções desse fluxo:*
> *1) E se o áudio do Carlos estiver com ruído ou mencionar um alimento regional/prato pronto que não consta diretamente na base do Guia Alimentar Brasileiro?*
> *2) E se a Dra. Camila identificar uma restrição grave (ex.: alergia, diabetes, hipertensão ou déficit calórico perigoso) e reprovar o relatório gerado pela API?*
> *3) O que acontece se o Carlos esquecer de registrar refeições na semana ou se a nutricionista atrasar a validação semanal?"*

### 10 · Rodada 3 – Respostas da Roda (Agentes e Personas Simuladas)
- **🏗️ Winston — agente BMAD (Arquiteto):** Tratando o ponto 1 (**Exceção E1 – Falha no áudio ou prato não catalogado**): se o *Speech-to-Text* retornar baixa confiança por ruído de rua ou fala incompleta, o app solicita imediatamente a regravação ou correção rápida. Se o alimento falado for regional ou prato composto que não tenha correspondência exata item a item, o sistema o classifica pela **categoria do Guia Alimentar Brasileiro** (*in natura*, minimamente processado, processado ou ultraprocessado) e aplica uma **flag `[Item Aproximado]`** no Portal Web para chamar a atenção da nutricionista.
- **🩺 Dra. Camila — persona simulada (Nutricionista):** Essa flag é ótima, mas o ponto 2 revelou uma **lacuna séria da entrevista inicial**! Nas notas da entrevista consta que no cadastro o usuário informa *"Altura, peso, nascimento, gênero, objetivo, onde compra e lista de compra"*. **Não foi mencionado nenhum campo sobre alergias alimentares, intolerâncias (lactose, glúten) ou patologias (diabetes, hipertensão)!** Se a API sugerir consumir leite, trigo ou amendoim para um aluno alérgico/intolerante, ou se eu detectar déficit calórico severo para a carga de corrida dele, eu preciso poder **editar/substituir a recomendação no Portal Web** e **registrar um Alerta de Atenção Nutricional**!
- **🎽 Rodrigo — persona simulada (Assessoria CNPJ):** Concordo! Como treinador, eu não devo ver os dados íntimos do prato ou do bolso do Carlos, mas se a nutricionista detectar que o aluno está com risco energético grave para treinar, receber um aviso geral de atenção no portal da assessoria evita que eu passe um treino exaustivo pra ele!
- **🏃‍♂️ Carlos — persona simulada (Corredor CPF):** E sobre o ponto 3: vai ter semana corrida no trabalho em que eu só vou lembrar de registrar 3 ou 4 dias no app, e não os 7 dias completos! Se o app me bloquear ou descartar minha semana porque esqueci de gravar áudio na quarta-feira, eu paro de usar.
- **📋 John — agente BMAD (PM):** Para o ponto 3, propomos duas regras de exceção:
  - **Exceção E2 (Baixa amostragem diária na semana):** Se o corredor registrar poucos dias na semana (ex.: menos de 3 dias), a API não projeta uma média diária artificial; ela gera o relatório preliminar apoiado prioritariamente na **Lista de Compras declarada** e exibe um aviso de *"Baixa Amostragem Diária"* para a nutricionista orientar o aluno.
  - **Exceção E3 (Atraso na validação da nutricionista):** Conforme o fluxo da entrevista (*"USER -> API - Valida -> nutri"*), **nenhum relatório técnico é liberado ao aluno sem o aceite da nutricionista**. Enquanto não for revisado, o relatório permanece retido em status `Aguardando Validação`, disparando lembrete interno no Portal Web caso ultrapasse o prazo operacional (ex.: 48h).
- **📊 Mary — agente BMAD (Analista):** Registrem a **lacuna descoberta nesta rodada (PV03)**: validar com a cliente a inclusão obrigatória de **alergias, intolerâncias e condições clínicas** no cadastro inicial do corredor.

---

### 11 · Rodada 4 – Pergunta do Grupo (Bruno Flores)
> **🗣️ Bruno Flores (Grupo):** *"Winston (Arquiteto) e Mary (Analista): estamos lidando com dados pessoais (CPF, data de nascimento), hábitos de consumo/orçamento (lista de compras e local de compra) e dados sensíveis de saúde (peso, altura, alimentação). Quais são os Requisitos Não Funcionais essenciais para o MVP em termos de LGPD, segurança no isolamento entre diferentes CNPJs, usabilidade/desempenho da transcrição de voz e conformidade com o Conselho Federal de Nutricionistas (CFN)?"*

### 12 · Rodada 4 – Respostas da Roda (Agentes e Personas Simuladas)
- **🏗️ Winston — agente BMAD (Arquiteto):** Dados de saúde e hábitos alimentares são **Dados Pessoais Sensíveis (Art. 5º, II e Art. 11 da LGPD)**. Proponho três Requisitos Não Funcionais fundamentais:
  1. **RNF01 – Privacidade e Sigilo perante o CNPJ (LGPD):** O cadastro inicial exige termo de consentimento explícito. Mais importante: **o gestor da Assessoria (CNPJ - Rodrigo) NÃO pode ter acesso aos detalhes clínicos/alimentares íntimos nem ao orçamento/lista de compras do aluno (CPF - Carlos)**; o CNPJ gerencia apenas o vínculo ativo/inativo do CPF, enquanto o prontuário alimentar detalhado é visível exclusivamente ao próprio aluno e à Nutricionista responsável.
  2. **RNF02 – Segurança e Isolamento Multi-Tenant (CNPJ ↔ CPF):** Controle de acesso estrito baseado em papéis (*RBAC*): `Corredor (App Mobile)`, `Gestor de Assessoria (Portal CNPJ)` e `Nutricionista (Portal Clínico)`. Uma assessoria jamais pode listar ou acessar CPFs vinculados a outro CNPJ.
  3. **RNF03 – Desempenho da Transcrição de Voz (*Speech-to-Text*):** O retorno da transcrição do áudio e extração inicial das medidas caseiras deve ocorrer em **até 5 segundos** em rede móvel normal, mantendo a promessa de praticidade.
- **🎨 Sally — agente BMAD (UX):** Acrescento o **RNF04 – Usabilidade e Baixa Fricção**: o registro de uma refeição por voz no App Mobile deve exigir **no máximo 3 toques/interações**, usando linguagem clara baseada no Guia Alimentar Brasileiro. No Portal Web da Nutricionista, a interface consolidada deve permitir revisar e validar um relatório semanal em **até 5 minutos por aluno**.
- **🩺 Dra. Camila — persona simulada (Nutricionista):** E eu estabeleço o **RNF05 – Conformidade Regulatória (CFN)**: pela regulamentação do Conselho Federal de Nutricionistas, o algoritmo atua como ferramenta de apoio e triagem baseada no Guia Alimentar para a População Brasileira, mas **todo relatório semanal liberado ao aluno deve exigir validação humana e exibir o nome e número de CRN da nutricionista responsável**.

---

### 13 · Rodada 5 – Pergunta de Verificação Final e Encerramento (Bernardo Behar e Joaquim Behar)
> **🗣️ Bernardo Behar e Joaquim Behar (Grupo):** *"Antes de encerrarmos a sessão de elicitação, queremos fazer a verificação final com todos os participantes:*
> *1) Quais informações discutidas aqui foram apenas hipóteses/suposições da mesa e precisam ser validadas com a cliente Belkis na vida real?*
> *2) Ficou alguma dúvida em aberto, conflito não resolvido ou exceção importante que não exploramos?"*

### 14 · Rodada 5 – Registro de Pendências e Encerramento da Roda
- **📊 Mary — agente BMAD (Analista):** Consolidando nossa verificação final, separamos rigorosamente os fatos relatados na entrevista das propostas e pendências levantadas nesta sessão:

| Categoria | Descrição Consolidada |
| :--- | :--- |
| **Fatos confirmados na entrevista com a cliente Belkis** | • **Modelo B2B2C (Não White-Label):** Marca única *Palpite*, vendida por assinatura para Assessorias de Corrida (CNPJ), onde apenas alunos cadastrados (CPF) têm acesso ao App Mobile.<br>• **Dados de Cadastro e Voz:** Coleta de altura, peso, nascimento, gênero, objetivo, onde compra e lista de compras; registro do que comeu e medidas por voz (*speech-to-text*).<br>• **Base Técnica e Balizador:** Uso do **Guia Alimentar para a População Brasileira** cruzado com o balizador **Quantidade × Compra de Alimentos** e gasto de treino.<br>• **Validação no Portal Web:** Fluxo `Usuário -> API -> Valida -> Nutricionista`; a nutricionista acessa o Portal Web e pode **editar e validar** o relatório semanal.<br>• **Fora do Escopo do MVP:** Integração com Strava, Google Maps e estrutura para exames metabólicos. |
| **Propostas da sessão (Hipóteses sujeitas a validação)** | • **Confirmação visual pós-áudio (PV04):** Cartões rápidos para o corredor confirmar com 1 toque os alimentos e medidas caseiras transcritos.<br>• **Tratamento de exceções (E1/E2/E3):** Flag `[Item Aproximado]` para pratos regionais; relatório apoiado na Lista de Compras quando houver menos de 3 dias registrados na semana; retenção obrigatória do relatório até validação da nutricionista.<br>• **Privacidade LGPD entre CNPJ e CPF:** Isolamento para que o dono da assessoria gerencie o vínculo do CPF sem visualizar a lista de compras/orçamento ou diário alimentar íntimo do aluno. |
| **Dúvidas e Conflitos Pendentes para Perguntar à Cliente** | • **PV01 – Vínculo e Custo da Nutricionista:** A nutricionista validadora faz parte da equipe fornecida pelo *Palpite* (inclusa na assinatura B2B) ou é contratada/cadastrada pela Assessoria (CNPJ)?<br>• **PV02 – Entrada do Treino no MVP sem Strava:** Quem informa o volume/gasto calórico semanal no MVP: o próprio corredor no app ou o treinador da assessoria no Portal Web?<br>• **PV03 – Alergias, Intolerâncias e Patologias:** Confirmar a inclusão obrigatória de restrições clínicas e alergias alimentares no cadastro inicial do corredor.<br>• **PV05 – Regras Comerciais da Assinatura e SLA:** Como funcionam as faixas de CPFs ativos por CNPJ e qual o prazo máximo (SLA) para a nutricionista validar os relatórios da semana? |

- **📋 John — agente BMAD (PM):** As sugestões apresentadas pelas personas e agentes durante a conversa permanecem registradas como hipóteses para validação e não substituem a decisão da cliente.
- **🗣️ Grupo (Encerramento):** Consideramos que a sessão atingiu informações e perspectivas suficientes para esta etapa. Registramos as pendências PV01 a PV05 para validação com a cliente e encerramos a sessão de *Party Mode*.

---

# 7. Anexo B – Reprodução Integral do PRD Produzido pelo Workflow `bmad-prd` (Item 10.6)

Reprodução integral e sem alterações do documento gerado pelo workflow `bmad-prd` em [`_bmad-output/planning-artifacts/prd-palpite/prd.md`](../_bmad-output/planning-artifacts/prd-palpite/prd.md). Os itens marcados com `[ASSUMPTION]` representam inferências ou acréscimos gerados pela IA que foram auditados pelo grupo na **Seção 4 – Análise Crítica do PRD (Item 9.6)** deste relatório (onde cada exemplo foi classificado em *manter como hipótese*, *modificar* ou *descartar*).

---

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
- **Métricas de Sucesso Sugeridas `[ASSUMPTION]`:**
  - Taxa de adesão semanal dos corredores cadastrados (meta: >= 70% de alunos ativos enviando registros semanais).
  - Tempo médio de revisão e validação do relatório semanal pela nutricionista no Portal Web (meta: <= 5 minutos por aluno).
  - Retenção mensal das assessorias contratantes (CNPJ).

### 3. Escopo do MVP vs. Fora de Escopo

#### 3.1. Dentro do Escopo (MVP)
- Cadastro e controle de acesso restrito vinculando **CNPJ (Assessoria)** a **CPFs autorizados (Alunos)** sob a marca única *Palpite* (não *white-label*).
- Onboarding e Perfil do Corredor no App Mobile (dados antropométricos, nascimento, gênero, objetivo, local de compra, lista de compras e restrições alimentares `[ASSUMPTION]`).
- Registro alimentar simplificado com suporte a transcrição de voz (*speech-to-text*) em medidas caseiras.
- Balizamento nutricional cruzando **Quantidade × Compra de Alimentos**, consumo relatado, carga de treino semanal e **Guia Alimentar Brasileiro**.
- Geração de **Relatório Semanal e Metas Semanais Preliminares** pela API.
- **Portal Web (Nutricionista e CNPJ):** revisão, edição e validação obrigatória do relatório semanal pela nutricionista antes da liberação ao aluno; gestão de vínculo de alunos pela assessoria.

#### 3.2. Fora do Escopo do MVP (Restrições Explícitas)
- Customização *white-label* (cores/marcas próprias por assessoria).
- Integração automática via API com **Strava** e **Google Maps**.
- Módulo de **exames metabólicos / laboratoriais** e prontuário médico.
- Venda avulsa aberta ao público geral (B2C direto sem vínculo com CNPJ de assessoria).

### 4. Jornadas de Usuário (User Journeys)

#### UJ-01: Onboarding e Registro Semanal pelo Corredor (Carlos)
1. **Acesso:** Carlos (CPF previamente autorizado pelo CNPJ da sua assessoria) baixa o app *Palpite* e realiza o primeiro acesso.
2. **Cadastro de Perfil e Compras:** Informa altura, peso, data de nascimento, gênero, objetivo, onde costuma fazer compras (ex.: atacarejo/feira), sua lista de compras habitual com quantidades e eventuais alergias/restrições `[ASSUMPTION]`.
3. **Registro por Voz no Dia a Dia:** Após as refeições, Carlos toca no botão de microfone e diz o que comeu em medidas caseiras (ex.: *"duas escumadeiras de arroz, uma concha de feijão, dois ovos e uma banana"*).
4. **Confirmação Rápida `[ASSUMPTION]`:** O app transcreve o áudio e apresenta cartões visuais com os alimentos e medidas estimadas; Carlos confirma com um toque e informa no fechamento semanal seu volume de treino realizado.
5. **Recebimento do Relatório Validado:** Ao final do ciclo semanal, após validação da nutricionista, Carlos recebe no app seu relatório comparativo (o que consumiu vs. o que o Guia Brasileiro recomenda para seu perfil/treino) e metas práticas dentro do seu orçamento.

#### UJ-02: Revisão, Edição e Validação no Portal Web (Dra. Camila – Nutricionista)
1. **Fila de Relatórios:** Dra. Camila acessa o Portal Web e visualiza os relatórios semanais gerados pela API com status `Aguardando Validação`.
2. **Análise Assistida:** Visualiza o perfil do aluno, a carga de treino da semana, o balizador da Lista de Compras e o comparativo com o Guia Alimentar Brasileiro (incluindo alertas para itens aproximados `[ASSUMPTION]`).
3. **Edição e Validação:** Ajusta recomendações ou metas semanais se necessário e clica em **Validar Relatório**, vinculando seu CRN e liberando a visualização no app do aluno.

#### UJ-03: Gestão de Alunos Vinculados (Rodrigo – Gestor CNPJ da Assessoria)
1. **Acesso ao Portal CNPJ:** Rodrigo acessa o Portal Web com a conta da assessoria.
2. **Gestão de CPFs:** Cadastra novos CPFs de alunos matriculados ou inativa CPFs de alunos desligados/inadimplentes.
3. **Acompanhamento Geral `[ASSUMPTION]`:** Visualiza indicadores agregados de adesão da turma e eventuais alertas de atenção nutricional emitidos pela nutricionista, sem acessar dados íntimos de orçamento ou prontuário alimentar individual (protegidos pela LGPD).

### 5. Requisitos Funcionais (FRs)

#### Módulo 1: Autenticação, Assinatura B2B e Vínculo CNPJ ↔ CPF
- **FR-01 (Controle de Acesso Vinculado):** O sistema deve permitir o login no aplicativo móvel apenas para usuários cujo CPF esteja cadastrado e com status `Ativo` sob o CNPJ de uma assessoria de corrida assinante.
- **FR-02 (Gestão de CPFs pelo CNPJ):** O Portal Web deve permitir que o administrador da assessoria (CNPJ) inclua, consulte e inative CPFs de alunos vinculados à sua assessoria.
- **FR-03 (Preservação de Histórico do CPF) `[ASSUMPTION]`:** Caso um CPF seja inativado por um CNPJ, seu acesso a novos relatórios deve ser suspenso, mas seu histórico e perfil devem permanecer preservados sob titularidade do usuário para eventual reativação ou migração de assessoria.
- **FR-04 (Checkout Self-Service de Faturamento B2B via Cartão/Pix) `[ASSUMPTION]`:** O Portal Web deve possuir um módulo financeiro automatizado com cobrança recorrente por faixa de CPFs ativos e emissão automática de nota fiscal. *(Auditado na Seção 4: Modificado pelo grupo).*

#### Módulo 2: Perfil do Consumidor, Compras e Treino
- **FR-05 (Cadastro de Perfil do Corredor):** O aplicativo deve coletar no cadastro inicial: nome, CPF, data de nascimento, gênero, altura, peso, objetivo nutricional/esportivo e tipo de estabelecimento onde realiza compras.
- **FR-06 (Cadastro de Alergias e Restrições Clínicas) `[ASSUMPTION]`:** O cadastro inicial do corredor deve incluir campos obrigatórios para declaração de alergias alimentares, intolerâncias (ex.: lactose, glúten) e condições clínicas conhecidas (ex.: diabetes, hipertensão). *(Auditado na Seção 4: Mantido como hipótese para validação).*
- **FR-07 (Registro de Lista de Compras e Orçamento):** O aplicativo deve permitir que o usuário informe e atualize sua lista de compras de alimentos (itens e quantidades compradas no período) como base do seu hábito e disponibilidade financeira.
- **FR-08 (Informação de Volume/Gasto de Treino Semanal no MVP) `[ASSUMPTION]`:** Na ausência de integração com o Strava no MVP, o sistema deve permitir o registro manual simplificado da carga de treino semanal (frequência, duração/distância e percepção de esforço) para estimativa do gasto calórico semanal. *(Auditado na Seção 4: Mantido como premissa para validação).*

#### Módulo 3: Registro Alimentar por Voz (*Speech-to-Text*) e Processamento da API
- **FR-09 (Entrada de Refeições por Voz):** O aplicativo deve disponibilizar captura de áudio com conversão *speech-to-text* para que o usuário relate os alimentos consumidos e respectivas medidas caseiras.
- **FR-10 (Confirmação Visual de Medidas Caseiras) `[ASSUMPTION]`:** Após a transcrição do áudio, o aplicativo deve exibir os alimentos e medidas caseiras identificados pela IA para confirmação rápida ou edição simples pelo usuário antes do envio à API. *(Auditado na Seção 4: Mantido como hipótese de UX).*
- **FR-11 (Motor de Comparação com o Guia Alimentar Brasileiro):** A API deve processar os registros da semana, balizados pela quantidade declarada na Lista de Compras e pelo perfil/gasto calórico do usuário, comparando o consumo real com as diretrizes do **Guia Alimentar para a População Brasileira** e tabelas oficiais de nutrientes.
- **FR-12 (Cálculo de Índice de Pegada Ecológica e Carbono da Cesta de Compras) `[ASSUMPTION]`:** O relatório semanal deve exibir um score numérico de emissão de CO₂ equivalente para cada item da lista de compras do corredor. *(Auditado na Seção 4: Descartado do MVP pelo grupo).*

#### Módulo 4: Relatório Semanal e Validação pela Nutricionista (Portal Web)
- **FR-13 (Geração do Relatório Semanal Preliminar – "O Palpite"):** Ao final de cada ciclo semanal, a API deve consolidar a análise nutricional e sugerir metas semanais ajustadas à rotina e à lista de compras do aluno, salvando o documento com status `Aguardando Validação`.
- **FR-14 (Edição e Validação Obrigatória pela Nutricionista):** O Portal Web deve permitir que a nutricionista revise o relatório preliminar, edite qualquer texto, recomendação ou meta semanal e aprove o documento (`Validado`), registrando sua identificação profissional (CRN).
- **FR-15 (Liberação de Prévia Automática após 24h sem Validação) `[ASSUMPTION]`:** Caso a nutricionista não valide o relatório em até 24 horas após o fechamento da semana, o sistema deve liberar automaticamente a versão preliminar gerada pela IA para o aluno com um aviso de "Prévia não revisada". *(Auditado na Seção 4: Modificado/Rejeitado pelo grupo por violar regra de negócio e CFN).*
- **FR-16 (Visualização do Relatório e Metas no App):** Após a validação da nutricionista, o aplicativo deve notificar o corredor e exibir o relatório semanal consolidado e as metas da nova semana.
- **FR-17 (Ranking Gamificado de Nutrição entre Corredores da Assessoria) `[ASSUMPTION]`:** O aplicativo deve exibir um placar semanal comparando a pontuação alimentar de todos os corredores do mesmo CNPJ para incentivar competição saudável. *(Auditado na Seção 4: Descartado pelo grupo).*

### 6. Requisitos Não Funcionais (NFRs)
- **NFR-01 (Privacidade e Conformidade com a LGPD) `[ASSUMPTION]`:** Dados antropométricos, de saúde, alimentação e orçamento são classificados como dados pessoais sensíveis. O gestor do CNPJ tem acesso restrito ao vínculo cadastral e indicadores gerais, sendo vedado o acesso aos registros alimentares detalhados sem consentimento específico.
- **NFR-02 (Isolamento de Dados Multi-Tenant):** O sistema deve garantir isolamento lógico estrito entre diferentes CNPJs cadastrados.
- **NFR-03 (Desempenho do Speech-to-Text) `[ASSUMPTION]`:** A transcrição do áudio de refeição e extração inicial dos itens deve retornar ao usuário em até 5 segundos em condições normais de rede móvel.
- **NFR-04 (Usabilidade e Baixa Fricção):** O registro diário por voz não deve alterar a rotina do usuário, exigindo no máximo 3 interações na tela principal do aplicativo.
- **NFR-05 (Conformidade Ética / CFN):** Todo relatório disponibilizado ao usuário final deve conter a identificação da nutricionista responsável pela validação e referenciar o Guia Alimentar para a População Brasileira.
