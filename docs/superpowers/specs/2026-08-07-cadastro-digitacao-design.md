# Design — Cadastro por Digitação

## Objetivo

Permitir que o cliente conclua o cadastro por toque, em um fluxo guiado e acessível, sem armazenar dados até a confirmação final.

## Fluxo

1. A tela inicial abre `/cadastro/digitando`.
2. O cliente informa, em ordem, nome completo, CPF, data de nascimento, telefone e e-mail.
3. Cada tela apresenta um único campo, com as ações **Voltar** e **Avançar**.
4. O servidor valida o campo antes de aceitar o avanço. A tela reapresenta o campo e uma mensagem clara quando o valor é inválido.
5. Os valores validados ficam exclusivamente na sessão Flask durante o fluxo.
6. A revisão final mostra todos os dados e permite voltar ao primeiro campo para corrigir.
7. A confirmação grava um cliente `ATIVO` no SQLite, exibe sucesso e elimina os dados da sessão.
8. Cancelar ou reiniciar o fluxo elimina os dados temporários e retorna à tela inicial.

## Dados e validações

| Campo | Obrigatório | Regra |
| --- | --- | --- |
| Nome completo | Sim | Não vazio; ao menos dois termos com letras. |
| CPF | Sim | Apenas 11 dígitos após remover pontuação; dígitos verificadores válidos. |
| Data de nascimento | Sim | Data real no formato `DD/MM/AAAA`, sem data futura. |
| Telefone | Sim | 10 ou 11 dígitos após remover pontuação. |
| E-mail | Sim | Estrutura `texto@domínio.extensão`. |

## Persistência

`instance/cdcv.sqlite3` conterá a tabela `clientes` com: `id`, `nome`, `cpf`, `data_nascimento`, `telefone`, `email`, `data_cadastro`, `data_atualizacao` e `status`.

O arquivo fica no diretório `instance`, que no Docker é um volume nomeado. O banco é inicializado automaticamente ao criar a aplicação. Não haverá edição, exclusão, pesquisa, autenticação ou área administrativa neste incremento.

## Limites explícitos

- Não haverá reconhecimento de voz neste fluxo.
- Não haverá teclado virtual neste incremento; o navegador/dispositivo fornece a entrada por toque.
- Não haverá retenção de cadastro incompleto.
- Não haverá verificação externa de CPF, telefone ou e-mail.

## Testes

Testes com o cliente Flask cobrirão: avanço com valores válidos, bloqueio com valores inválidos, retorno ao campo anterior, revisão final, gravação somente após confirmação e limpeza de sessão ao cancelar.
