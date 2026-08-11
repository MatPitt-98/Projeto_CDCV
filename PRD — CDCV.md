# PRD — CDCV
## Cadastro de Clientes por Voz

**Versão:** 2.0  
**Status:** Proposta de produto  
**Tipo:** Sistema de autoatendimento para cadastro de clientes  
**Plataforma principal:** Totem com tela sensível ao toque e microfone  
**Público-alvo:** Empresas que realizam atendimento presencial e necessitam cadastrar clientes antes do atendimento

---

# 1. Visão do Produto

O **CDCV — Cadastro de Clientes por Voz** é um sistema de autoatendimento destinado a reduzir o tempo gasto por funcionários no cadastro manual de clientes.

O cliente poderá realizar seu próprio cadastro utilizando **comandos e respostas por voz**, que serão convertidos em texto pelo sistema. Como alternativa, todos os dados poderão ser preenchidos manualmente através de um **teclado virtual na tela**.

Após concluir o cadastro, os dados ficam disponíveis para os funcionários através de uma **área administrativa protegida**.

A proposta central é transformar o processo:

> Cliente → funcionário pergunta → funcionário digita → cliente responde → funcionário digita novamente

em:

> Cliente → responde diretamente ao sistema → sistema registra → funcionário recebe o cadastro pronto.

O produto deve priorizar **velocidade, simplicidade, acessibilidade, confiabilidade e redução da intervenção humana**.

---

# 2. Problema

O processo tradicional de cadastro pode consumir uma quantidade significativa de tempo dos funcionários.

Em horários de pico, vários clientes podem precisar aguardar enquanto um funcionário coleta informações e registra manualmente cada dado.

Isso gera dois problemas principais:

### Para a empresa

- Funcionários gastam tempo com tarefas repetitivas.
- O atendimento pode ficar congestionado.
- O tempo médio de atendimento aumenta.
- Funcionários deixam de executar outras atividades.
- A possibilidade de erros de digitação aumenta.

### Para o cliente

- Precisa responder perguntas feitas pelo funcionário.
- Precisa aguardar enquanto seus dados são digitados.
- Pode precisar repetir informações.
- O processo pode ser cansativo e lento.
- Pessoas com dificuldades de comunicação ou interação tradicional podem encontrar barreiras.

---

# 3. Objetivo do Produto

O principal objetivo do CDCV é:

**Permitir que o cliente realize seu próprio cadastro de maneira rápida, simples e confiável, reduzindo a necessidade de intervenção de funcionários.**

## Objetivos secundários

1. Reduzir o tempo médio de cadastro.
2. Diminuir a quantidade de cadastros realizados manualmente por funcionários.
3. Reduzir erros de digitação.
4. Permitir que o cliente escolha entre voz e digitação.
5. Facilitar a consulta e manutenção dos cadastros pelos funcionários.
6. Criar uma interface suficientemente simples para pessoas com pouca familiaridade tecnológica.
7. Tornar o processo acessível para diferentes perfis de usuários.
8. Garantir que informações capturadas por voz sejam confirmadas antes de serem armazenadas.

---

# 4. Público-alvo

O CDCV pode ser utilizado por empresas ou instituições que realizam atendimento presencial e precisam registrar informações dos clientes antes do atendimento.

Exemplos:

- Clínicas;
- Hospitais;
- Consultórios;
- Bancos;
- Laboratórios;
- Hotéis;
- Academias;
- Empresas de serviços;
- Órgãos de atendimento;
- Recepções;
- Estabelecimentos comerciais;
- Outros locais com fluxo de clientes.

## Usuário primário — Cliente

Pessoa que utilizará o totem para realizar seu próprio cadastro.

O sistema deve assumir que o usuário:

- Pode não possuir familiaridade com computadores;
- Pode cometer erros;
- Pode falar de maneira diferente do esperado;
- Pode preferir não utilizar o microfone;
- Pode possuir alguma limitação visual, motora ou auditiva.

## Usuário secundário — Funcionário

Pessoa responsável por consultar e administrar os cadastros.

O funcionário deverá conseguir:

- Visualizar clientes;
- Pesquisar clientes;
- Editar dados;
- Excluir cadastros;
- Conferir informações;
- Corrigir eventuais erros;
- Administrar o sistema.

## Usuário administrador

Dependendo da implementação, o sistema poderá possuir um nível adicional de acesso para usuários responsáveis pela configuração do sistema.

---

# 5. Proposta de Valor

O CDCV não deve ser apenas um formulário com reconhecimento de voz.

Seu principal diferencial deve ser:

> **Permitir que o cliente conclua seu cadastro sozinho, enquanto o funcionário recebe os dados já estruturados e prontos para utilização.**

Isso transforma o sistema em uma ferramenta de **autoatendimento**, e não simplesmente em um formulário que possui entrada por voz.

---

# 6. Escopo do MVP

A primeira versão funcional deverá possuir apenas os recursos essenciais.

## 6.1 Cadastro do cliente

O sistema deverá solicitar os dados necessários através de uma sequência guiada.

Exemplo:

1. Nome completo;
2. CPF;
3. Data de nascimento;
4. Telefone;
5. E-mail;
6. Outros dados necessários definidos pela empresa.

**Observação:** os campos acima são exemplos. A empresa deverá poder definir quais informações são necessárias.

---

# 7. Fluxo principal do cliente

O fluxo deverá ser deliberadamente simples.

### Etapa 1 — Tela inicial

O totem apresenta:

**"Bem-vindo!"**

E duas opções principais:

- 🎤 **Cadastrar por voz**
- ⌨️ **Cadastrar digitando**

Também poderá existir uma opção secundária:

- **Acessibilidade**

---

### Etapa 2 — Escolha do método

O cliente escolhe como deseja realizar o cadastro.

### Voz

O sistema explica:

> "Você responderá algumas perguntas. Fale normalmente após o sinal."

### Digitação

O sistema apresenta o primeiro campo e o teclado virtual.

---

# 8. Cadastro por voz

O sistema deverá conduzir o cliente campo por campo.

Exemplo:

**Sistema:**

> "Qual é o seu nome completo?"

**Cliente:**

> "João Pedro da Silva."

**Sistema:**

> "Entendi: João Pedro da Silva. Está correto?"

Botões:

- **Sim**
- **Não, corrigir**

---

## 8.1 Confirmação obrigatória

Informações capturadas através de voz não deverão ser armazenadas imediatamente sem confirmação quando houver possibilidade significativa de erro.

O sistema deverá apresentar o valor reconhecido ao usuário.

Exemplo:

> Nome: João Pedro da Silva

**Está correto?**

[ SIM ] [ CORRIGIR ]

Isso é especialmente importante para:

- Nomes;
- CPF;
- Telefones;
- E-mails;
- Datas;
- Endereços;
- Números em geral.

---

# 9. Tratamento de reconhecimento incorreto

Caso o sistema não consiga compreender a resposta, deverá solicitar novamente.

Exemplo:

> "Não consegui entender. Por favor, repita."

Se houver várias falhas consecutivas:

> "Parece que estamos tendo dificuldade para reconhecer sua resposta. Você pode continuar digitando."

O sistema deverá então oferecer a opção de mudar para o modo de digitação.

### Regra recomendada

Após **3 tentativas consecutivas sem reconhecimento adequado**, disponibilizar automaticamente:

**"Prefere continuar digitando?"**

---

# 10. Entrada manual

A entrada manual deverá funcionar como alternativa completa, e não apenas como recurso de emergência.

O cliente poderá:

- Tocar no campo;
- Utilizar teclado virtual;
- Corrigir informações;
- Voltar para campos anteriores;
- Avançar para o próximo campo.

O sistema deverá impedir o avanço quando um campo obrigatório estiver inválido.

---

# 11. Validação dos dados

O CDCV deverá possuir validações antes de salvar o cadastro.

Exemplos:

### CPF

- Quantidade/formato válido;
- Verificação dos dígitos verificadores;
- Formatação automática.

### Telefone

- Validação do formato;
- Formatação automática.

### E-mail

- Verificação de estrutura básica;
- Aviso caso esteja aparentemente inválido.

### Data

- Verificação de formato;
- Impedir datas impossíveis.

### Nome

- Impedir campo vazio;
- Evitar entradas obviamente inválidas.

---

# 12. Revisão final

Antes de concluir o cadastro, o sistema deverá apresentar uma tela de resumo.

Exemplo:

## Confira seus dados

**Nome:** João Pedro da Silva  
**CPF:** 000.000.000-00  
**Telefone:** (00) 00000-0000  
**E-mail:** joao@email.com

Botões:

**[ VOLTAR E CORRIGIR ]**

**[ CONFIRMAR CADASTRO ]**

Essa etapa funcionará como uma última barreira contra erros de reconhecimento de voz.

---

# 13. Conclusão do cadastro

Após confirmação:

> **Cadastro realizado com sucesso!**

O sistema poderá apresentar:

> "Seu cadastro foi concluído. Aguarde o atendimento."

Depois de alguns segundos, o sistema deverá retornar automaticamente à tela inicial.

---

# 14. Identificação do cadastro

O sistema deverá gerar um identificador interno para cada cadastro.

Exemplo:

**ID: #000152**

Isso facilitará:

- Busca;
- Auditoria;
- Edição;
- Exclusão;
- Identificação de registros.

---

# 15. Área administrativa

A área administrativa deverá ficar separada do modo público.

O acesso poderá ser realizado através de uma pequena opção discreta na interface, conforme definido na proposta original, mas o acesso deverá exigir autenticação.

## Funções mínimas

### Dashboard

Apresentar informações resumidas:

- Total de clientes cadastrados;
- Cadastros realizados hoje;
- Cadastros realizados no período;
- Últimos cadastros;
- Possíveis erros ou pendências.

---

# 16. Listagem de clientes

A área administrativa deverá apresentar uma tabela contendo informações relevantes.

Exemplo:

| ID | Nome | Telefone | Data do cadastro | Ações |
|---|---|---|---|---|
| #001 | João Silva | (81) 99999-9999 | 07/08/2026 | Editar / Excluir |
| #002 | Maria Souza | (81) 98888-8888 | 07/08/2026 | Editar / Excluir |

---

# 17. Pesquisa

O funcionário deverá conseguir pesquisar clientes.

A pesquisa poderá utilizar:

- Nome;
- CPF;
- Telefone;
- E-mail;
- ID do cadastro.

A busca deverá ocorrer sem necessidade de navegar manualmente por todos os registros.

---

# 18. Edição

O funcionário poderá corrigir informações cadastradas incorretamente.

Ao editar um cadastro:

1. O sistema apresenta os dados atuais;
2. O funcionário modifica o campo desejado;
3. O sistema valida os dados;
4. O funcionário confirma;
5. O sistema salva a alteração.

---

# 19. Exclusão

A exclusão deverá exigir confirmação.

Exemplo:

> **Deseja realmente excluir o cadastro de João Pedro da Silva?**

[ CANCELAR ]

[ EXCLUIR ]

Isso evita exclusões acidentais.

---

# 20. Segurança administrativa

A área administrativa não deverá depender apenas de uma senha visível ou facilmente descoberta.

No MVP:

- Autenticação obrigatória;
- Senha armazenada de maneira segura;
- Sessão administrativa com expiração;
- Bloqueio temporário após várias tentativas incorretas;
- Botão para sair da área administrativa.

Em versões futuras:

- Diferentes níveis de usuário;
- Login individual;
- Registro de atividades;
- Autenticação multifator.

---

# 21. Proteção contra acesso indevido

O modo público deverá possuir acesso extremamente limitado.

Durante o cadastro, o cliente **não deverá conseguir acessar**:

- Lista de clientes;
- Dados de outros clientes;
- Configurações;
- Área administrativa;
- Banco de dados;
- Ferramentas internas.

A regra fundamental é:

> **O modo público somente pode criar e concluir o próprio cadastro.**

Isso mantém a separação entre o ambiente de atendimento e o ambiente administrativo, em linha com a restrição original do projeto.

---

# 22. Privacidade

Como o sistema trabalha com dados pessoais, a solução deverá considerar privacidade desde o início.

O sistema deverá:

- Armazenar somente os dados necessários;
- Restringir acesso aos dados;
- Evitar exibir dados de clientes anteriores na tela pública;
- Não deixar dados pessoais visíveis após a conclusão;
- Encerrar a sessão do cliente ao finalizar;
- Proteger o banco de dados;
- Possuir mecanismos de backup;
- Permitir exclusão dos dados através da área administrativa.

O produto deverá ser projetado para permitir adequação às regras de proteção de dados aplicáveis ao ambiente em que for implantado.

---

# 23. Microfone e reconhecimento de voz

O reconhecimento de voz deverá funcionar como uma camada de entrada de dados.

Fluxo conceitual:

**Microfone → Captura de áudio → Reconhecimento de fala → Texto → Validação → Confirmação → Banco de dados**

O sistema não deverá assumir que o texto reconhecido está correto apenas porque houve uma transcrição.

---

# 24. Ambientes com ruído

Como o produto será utilizado em locais públicos, deverá considerar:

- Conversas ao redor;
- Pessoas falando simultaneamente;
- Sons de máquinas;
- Música ambiente;
- Eco;
- Distância do microfone.

O sistema deverá possuir feedback visual indicando quando está ouvindo.

Exemplo:

🔴 **Não estou ouvindo**

🟢 **Estou ouvindo...**

Isso evita que o usuário fale sem perceber que o sistema ainda não iniciou a captura.

---

# 25. Acessibilidade

O sistema deverá possuir uma interface acessível.

Requisitos:

- Texto suficientemente grande;
- Alto contraste;
- Botões grandes;
- Poucas opções por tela;
- Instruções claras;
- Ícones acompanhados de texto;
- Feedback visual;
- Feedback sonoro quando apropriado;
- Possibilidade de utilização sem voz;
- Navegação simples.

A utilização por voz não deverá ser considerada a única forma de acessibilidade.

---

# 26. Interface

A interface deverá seguir o princípio:

> **Uma tela = uma decisão principal.**

Evitar:

- Menus complexos;
- Muitas informações;
- Pequenos botões;
- Textos extensos;
- Termos técnicos.

Priorizar:

- Botões grandes;
- Hierarquia visual clara;
- Poucos elementos;
- Feedback imediato;
- Fluxo previsível.

---

# 27. Máquina de estados do cadastro

Internamente, o cadastro deverá possuir estados bem definidos.

Exemplo:

```text
INÍCIO
   ↓
ESCOLHA DO MÉTODO
   ↓
COLETA DE DADOS
   ↓
VALIDAÇÃO
   ↓
CONFIRMAÇÃO DO CAMPO
   ↓
PRÓXIMO CAMPO
   ↓
REVISÃO FINAL
   ↓
CONFIRMAÇÃO
   ↓
CADASTRO SALVO
   ↓
RETORNO À TELA INICIAL
```

Em caso de erro:

```text
ERRO
 ↓
NOVA TENTATIVA
 ↓
ERRO NOVAMENTE
 ↓
ALTERNATIVA DE DIGITAÇÃO
```

Essa estrutura reduz comportamentos inesperados e facilita a manutenção do software.

---

# 28. Modelo conceitual dos dados

Uma entidade principal poderá ser:

### Cliente

```text
Cliente
---------
id
nome
cpf
data_nascimento
telefone
email
data_cadastro
data_atualizacao
status
```

Campos adicionais poderão ser incluídos de acordo com a empresa.

---

# 29. Status do cadastro

O sistema poderá utilizar estados como:

- `ATIVO`
- `INATIVO`
- `PENDENTE`

Isso permite futuras expansões sem precisar alterar completamente a estrutura do sistema.

---

# 30. Registro de alterações

Em versões posteriores, o sistema poderá registrar:

- Quem alterou;
- Qual registro foi alterado;
- Quando ocorreu;
- Qual informação foi modificada.

Isso será particularmente útil para empresas com vários funcionários.

---

# 31. Tratamento de falhas

O sistema deverá considerar que falhas podem acontecer.

### Falha no reconhecimento de voz

Oferecer repetição ou digitação.

### Falha de conexão

Informar claramente o problema e, se possível, permitir funcionamento local.

### Falha no banco de dados

Não informar ao cliente que o cadastro foi concluído se o registro não tiver sido salvo.

### Falha durante o salvamento

Exibir:

> "Não foi possível concluir o cadastro. Tente novamente."

O sistema não deverá apresentar "Cadastro realizado com sucesso" antes da confirmação real do armazenamento.

---

# 32. Recuperação de sessão

Se o sistema sofrer uma falha durante o preenchimento, o comportamento deverá ser definido de acordo com a política de privacidade.

Para o MVP, a opção mais segura é:

> Não manter dados pessoais parcialmente preenchidos após uma falha.

O usuário poderá reiniciar o cadastro.

---

# 33. Segurança do modo público

O totem deverá funcionar como um ambiente controlado.

O cliente não deverá conseguir:

- Abrir outras aplicações;
- Acessar o sistema operacional;
- Abrir ferramentas de desenvolvedor;
- Navegar pelos arquivos;
- Acessar o banco de dados;
- Alterar configurações.

O sistema deverá funcionar em um modelo semelhante a **kiosk mode**, restringindo o dispositivo à aplicação.

---

# 34. Métricas de sucesso

O projeto não deverá considerar que foi bem-sucedido simplesmente porque "funciona".

Deverá ser possível medir seus resultados.

## Indicadores principais

### Tempo médio de cadastro

Comparar:

**Antes:** cadastro realizado pelo funcionário.

**Depois:** cadastro realizado pelo cliente.

Meta inicial sugerida:

> Reduzir significativamente o tempo médio de cadastro.

---

### Taxa de conclusão

Percentual de usuários que iniciam e concluem o cadastro.

**Meta inicial:** ≥ 90%.

---

### Taxa de erro

Percentual de cadastros que precisam ser corrigidos posteriormente.

A meta deverá ser definida após testes reais.

---

### Taxa de utilização da voz

Percentual de usuários que escolhem:

- Voz;
- Digitação.

Essa métrica ajudará a entender se a funcionalidade principal realmente é utilizada.

---

### Intervenções do funcionário

Medir quantos cadastros precisam de ajuda humana.

Objetivo:

> Minimizar a necessidade de intervenção.

---

# 35. Critérios de sucesso do MVP

O MVP será considerado funcional quando:

- O cliente conseguir iniciar um cadastro;
- O cliente conseguir escolher voz ou digitação;
- O reconhecimento de voz funcionar;
- Os dados forem validados;
- O cliente conseguir corrigir informações;
- O cliente visualizar uma revisão final;
- Os dados forem armazenados corretamente;
- O funcionário conseguir autenticar-se;
- O funcionário conseguir visualizar clientes;
- O funcionário conseguir pesquisar clientes;
- O funcionário conseguir editar clientes;
- O funcionário conseguir excluir clientes;
- O sistema retornar ao modo público após o cadastro;
- O sistema lidar adequadamente com erros básicos.

Esses critérios ampliam os critérios originais de sucesso, que já estabeleciam como essenciais a correção dos registros, a estabilidade e o funcionamento das funções administrativas.

---

# 36. O que NÃO faz parte do MVP

Para evitar crescimento descontrolado do projeto, os seguintes recursos deverão ficar fora da primeira versão:

- Leitura de documentos;
- Fotografia de documentos;
- Reconhecimento facial;
- Pagamentos;
- Agendamento;
- Chatbot;
- Integração com WhatsApp;
- Sistema de atendimento completo;
- Emissão de documentos;
- Marketing;
- CRM completo;
- Inteligência artificial generativa para atendimento.

A ideia original já estabelece que o sistema não deverá solicitar documentos nem fotos e que o modo público deverá permanecer restrito ao cadastro.

---

# 37. Evolução futura

Depois que o MVP estiver estável, o CDCV poderá evoluir.

## Versão 2

- Dashboard avançado;
- Exportação de dados;
- Filtros;
- Relatórios;
- Mais opções de configuração;
- Cadastro de funcionários;
- Diferentes permissões.

## Versão 3

- Integração com sistemas existentes da empresa;
- Múltiplos totens;
- Sincronização entre dispositivos;
- Painel centralizado;
- Monitoramento remoto.

## Versão 4

- Suporte a múltiplos idiomas;
- Voz em diferentes idiomas;
- Configuração personalizada dos campos;
- Diferentes fluxos de cadastro por empresa.

---

# 38. Diferencial estratégico

Uma evolução importante da ideia é não tratar o CDCV como um sistema de cadastro fixo.

O produto pode evoluir para um:

> **Construtor de fluxos de cadastro por autoatendimento.**

Em vez de programar um sistema diferente para cada empresa, o administrador poderia definir:

```text
Nome → obrigatório
CPF → obrigatório
Telefone → obrigatório
E-mail → opcional
Data de nascimento → obrigatório
Endereço → opcional
```

E o CDCV automaticamente construiria o formulário e o fluxo de voz.

Isso transformaria o produto de um projeto específico para uma solução potencialmente reutilizável em diferentes empresas.

---

# 39. Visão futura do produto

A visão de longo prazo pode ser:

> **"Transformar qualquer processo simples de coleta de informações presenciais em uma experiência de autoatendimento rápida e acessível."**

O cadastro de clientes seria apenas o primeiro caso de uso.

No futuro, a mesma infraestrutura poderia permitir:

- Atualização cadastral;
- Check-in;
- Pré-atendimento;
- Questionários;
- Fichas;
- Pesquisas;
- Triagens administrativas;
- Confirmação de dados;
- Outros fluxos estruturados.

---

# 40. Arquitetura conceitual

Uma arquitetura possível:

```text
┌───────────────────────────┐
│          TOTEM            │
│                           │
│  Tela + Microfone         │
│           │               │
│           ▼               │
│     Interface CDCV        │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│     Motor de Cadastro     │
│                           │
│ • Fluxo                   │
│ • Validação               │
│ • Confirmação             │
│ • Tratamento de erros     │
└─────────────┬─────────────┘
              │
       ┌──────┴──────┐
       ▼             ▼
┌─────────────┐ ┌──────────────┐
│ Reconhec.   │ │ Banco de     │
│ de voz      │ │ dados        │
└─────────────┘ └──────┬───────┘
                       │
                       ▼
              ┌─────────────────┐
              │ Área Admin      │
              │                 │
              │ Consultar       │
              │ Editar          │
              │ Excluir         │
              │ Pesquisar       │
              └─────────────────┘
```

---

# 41. Princípios fundamentais do produto

O desenvolvimento deverá seguir seis princípios.

### 1. Simplicidade

O cliente não deve precisar aprender a utilizar o sistema.

### 2. Confiabilidade

Um dado reconhecido incorretamente não deve ser armazenado silenciosamente.

### 3. Privacidade

O cliente não deve ter acesso aos dados de outras pessoas.

### 4. Acessibilidade

Voz e digitação devem coexistir como métodos legítimos de interação.

### 5. Velocidade

O sistema existe para diminuir o tempo do processo, não para criar mais uma etapa.

### 6. Controle

O funcionário deve possuir ferramentas para corrigir problemas quando necessário.

---

# 42. Requisito fundamental de UX

O sistema deverá sempre deixar claro:

**O que aconteceu?**

**O que o sistema espera do usuário?**

**O que o usuário deve fazer agora?**

Por exemplo, nunca mostrar simplesmente:

> "Erro 302."

Preferir:

> "Não conseguimos reconhecer sua resposta. Tente falar novamente ou escolha a opção de digitar."

---

# 43. Definition of Done — MVP

Uma funcionalidade somente deverá ser considerada concluída quando:

- Funcionar no fluxo normal;
- Possuir tratamento para entradas inválidas;
- Possuir feedback visual;
- Não quebrar o fluxo de cadastro;
- Possuir validação;
- Ser testada com diferentes entradas;
- Não expor dados indevidamente;
- Funcionar após reiniciar o sistema;
- Não depender de comportamento manual do desenvolvedor.

---

# 44. Cenários essenciais de teste

Antes de considerar o MVP pronto, deverão ser testados pelo menos:

### Cenário 1
Cliente realiza cadastro completo utilizando voz.

### Cenário 2
Cliente realiza cadastro completo utilizando teclado.

### Cenário 3
Cliente mistura voz e digitação.

### Cenário 4
Reconhecimento de voz interpreta um dado incorretamente.

### Cenário 5
Cliente corrige um dado.

### Cenário 6
Cliente fornece um CPF inválido.

### Cenário 7
Cliente fornece um e-mail inválido.

### Cenário 8
Cliente abandona o cadastro.

### Cenário 9
Funcionário acessa a área administrativa.

### Cenário 10
Funcionário pesquisa cliente.

### Cenário 11
Funcionário edita cliente.

### Cenário 12
Funcionário exclui cliente.

### Cenário 13
Pessoa não consegue utilizar voz e conclui usando digitação.

### Cenário 14
Sistema perde conexão durante o processo.

### Cenário 15
Totem é reiniciado e nenhum dado de um cadastro incompleto fica exposto.

---

# 45. Resumo executivo

O **CDCV** deve ser desenvolvido inicialmente como um sistema de **autoatendimento para cadastro**, e não como um sistema empresarial completo.

Seu MVP deve resolver uma única dor muito bem:

> **Permitir que o cliente cadastre seus próprios dados rapidamente, utilizando voz ou digitação, reduzindo a carga de trabalho dos funcionários.**

A arquitetura deve separar claramente:

**Modo Público**
→ Cadastro

**Modo Administrativo**
→ Gerenciamento dos cadastros

O sistema deve validar e confirmar os dados antes do armazenamento, possuir tratamento para falhas de reconhecimento, oferecer alternativa de digitação e proteger os dados dos clientes.

A principal evolução estratégica é transformar posteriormente o CDCV de um simples "cadastro por voz" em uma **plataforma configurável de autoatendimento**, capaz de adaptar os campos e fluxos para diferentes empresas.

---

# 46. Prioridade de desenvolvimento

## 🔴 P0 — Obrigatório para o MVP

- Tela inicial;
- Cadastro por voz;
- Cadastro por teclado;
- Campos configuráveis inicialmente de forma fixa;
- Reconhecimento de voz;
- Confirmação dos dados;
- Validação;
- Banco de dados;
- Finalização do cadastro;
- Login administrativo;
- Listagem;
- Pesquisa;
- Edição;
- Exclusão;
- Proteção do modo público;
- Tratamento básico de erros.

## 🟡 P1 — Após MVP

- Dashboard;
- Exportação;
- Relatórios;
- Usuários administrativos;
- Permissões;
- Logs;
- Configuração de campos;
- Personalização visual.

## 🟢 P2 — Futuro

- Múltiplos totens;
- Sincronização;
- Integrações externas;
- Múltiplos idiomas;
- Construtor visual de formulários;
- Fluxos personalizados;
- Plataforma SaaS.

---

# 47. Definição final do produto

**CDCV é um sistema de autoatendimento que permite ao cliente realizar seu próprio cadastro utilizando voz ou toque, enquanto fornece aos funcionários uma área segura para administrar os registros.**

O produto será considerado bem-sucedido quando conseguir substituir uma parcela relevante do cadastro manual, mantendo **alta confiabilidade dos dados, baixo tempo de atendimento, baixa necessidade de intervenção humana e uma experiência simples para o cliente.**