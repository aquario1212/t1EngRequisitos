# 9.1. Roteiro de Questões para a Entrevista com o Cliente

**Projeto:** Palpite (FoodTech baseada no perfil do consumidor para Assessorias de Corrida)  
**Cliente Entrevistada:** Belkis (Engenheira de Alimentos / Mestranda em Gestão de Negócios)

---

## 1. Questões Preparadas Antes da Entrevista (Roteiro Base)

1. **Propósito e Problema:** Qual é o problema central que o projeto (*Palpite*) busca resolver e qual foi a motivação para criá-lo?
2. **Público-Alvo e Usuários:** Quem são os usuários diretos do sistema e qual é o perfil socioeconômico e comportamental deles?
3. **Modelo de Negócio:** Como o produto será comercializado? Será vendido diretamente ao consumidor final (B2C) ou para empresas/organizações (B2B)?
4. **Funcionalidades Principais:** Quais são as funcionalidades essenciais que precisam estar presentes na primeira versão (MVP) do aplicativo mobile e do portal web?
5. **Dados de Entrada:** Quais informações o usuário precisa fornecer no cadastro inicial e no acompanhamento semanal?
6. **Base Técnica e Regras de Negócio:** Como o sistema analisa a alimentação do usuário? Existe alguma referência oficial ou regulamentação utilizada como base técnica?
7. **Fora de Escopo (Limitações):** O que já foi pensado para o futuro do produto, mas **não** entrará no MVP?
8. **Integrações:** O sistema precisará se integrar a outros aplicativos ou serviços externos (como aplicativos de corrida ou mapas)?

---

## 2. Questões Adicionais Surgidas Durante a Entrevista (Aprofundamento)

9. **Esclarecimento sobre White-Label vs. Controle de Acesso Restrito:** Inicialmente foi mencionado o termo *white-label* para as assessorias de corrida. Cada assessoria terá um aplicativo com sua própria marca, ou será um único aplicativo *Palpite* com controle de acesso?
   - *Síntese da resposta:* Esclareceu-se que **não será white-label**. A cliente colocará o sistema no ar com a marca *Palpite*, porém cada CNPJ (assessoria) estará vinculado a uma lista de CPFs (alunos cadastrados), de modo que apenas pessoas autorizadas pela assessoria terão acesso.
10. **Validação Profissional (Papel da Nutricionista):** Como garantir que a orientação nutricional gerada pelo sistema tenha respaldo técnico e legal?
    - *Síntese da resposta:* O sistema gera uma análise preliminar semanal (o "palpite" de o que consome vs. o que deveria consumir segundo o Guia Alimentar Brasileiro), e essa análise passa obrigatoriamente por uma **nutricionista** em um Portal Web, que pode editar e validar o relatório antes de ser entregue ao corredor.
11. **Precisão das Medidas e Entrada por Voz (*Speech-to-Text*):** Como o usuário vai registrar o que comeu sem precisar mudar sua rotina, e qual o maior desafio identificado?
    - *Síntese da resposta:* A cliente deseja entrada por voz (*speech-to-text*) para o usuário relatar o que comeu e as medidas caseiras, cruzando isso com a lista/quantidade de compras de alimentos da semana. O grande desafio apontado pela cliente é **passar credibilidade técnica para algo que não tem precisão exata na entrada (medida da comida)**.
12. **Relação com o Treino, Gasto Calórico e Exames Metabólicos:** Como os dados de treino da assessoria e exames laboratoriais entram no sistema?
    - *Síntese da resposta:* Saber o treino / gasto calórico semanal é um balizador importante junto com a compra de alimentos. Porém, integrações automáticas com **Strava e Google Maps** e a **estrutura para exames metabólicos/médicos** ficam **fora do MVP**.
