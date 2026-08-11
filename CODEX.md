# CDCV — Contexto do Projeto

## Resumo

O CDCV (Cadastro de Clientes por Voz) é um sistema de autoatendimento em totem para que clientes realizem o próprio cadastro por voz ou por teclado virtual. Os dados confirmados ficam disponíveis apenas para funcionários autenticados em uma área administrativa.

## Problema que resolve

Reduz filas, tempo de atendimento, erros de digitação e a dependência de funcionários para coletar dados cadastrais em atendimentos presenciais.

## Decisões confirmadas

- Implementação em Python.
- Framework web: Flask.
- Banco de dados inicial: SQLite.
- Desenvolvimento local em Docker Compose, com um contêiner Flask e volume persistente para o SQLite.
- Dois ambientes separados: público (cadastro) e administrativo (gestão).
- A entrada por voz exige confirmação dos dados reconhecidos quando houver risco relevante de erro.
- A digitação é uma alternativa completa à voz.
- O MVP valida nome, CPF, data de nascimento, telefone e e-mail antes de salvar.
- O acesso administrativo exige autenticação; funcionários podem listar, pesquisar, editar e excluir clientes.
- A interface deve privilegiar acessibilidade: contraste, textos e botões grandes, instruções claras e uso possível sem voz.

## Fora de escopo do MVP

- Leitura ou fotografia de documentos.
- Reconhecimento facial ou outra biometria.
- Pagamentos, agendamento ou emissão de documentos.
- Chatbot e IA generativa para atendimento.
- Integração com WhatsApp, CRM, marketing ou sistemas externos.
- Relatórios, exportações, permissões avançadas e logs detalhados.
- Múltiplos totens, sincronização, múltiplos idiomas e configuração visual de fluxos.

## Estrutura inicial aprovada

O projeto terá uma aplicação Flask organizada em rotas públicas e administrativas, serviços de validação e fala, templates, recursos estáticos e testes. A implementação de cada funcionalidade deve respeitar o PRD e este escopo.
