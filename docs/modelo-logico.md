# Modelo lógico do banco do AllTones

Modelo inicial para PostgreSQL, baseado nos [requisitos da primeira versão](requisitos.md) e no [modelo conceitual](diagramas.md#modelo-conceitual-de-dados). Os tipos e as restrições abaixo servem de referência para as migrations.

**PK** é a chave primária. **FK** é uma referência a outra tabela. Os identificadores das tabelas principais usam `bigint` com geração automática.

## Usuários e bandas

| Tabela | Campo | Tipo no PostgreSQL | Regra |
| --- | --- | --- | --- |
| `usuarios` | `id` | `bigint` | PK |
| | `cpf` | `text` | Obrigatório e único. Armazenar 11 dígitos, preservando zeros à esquerda. |
| | `email` | `text` | Obrigatório. Comparar sem distinguir maiúsculas e minúsculas para login e unicidade. |
| | `senha_hash` | `text` | Obrigatório. Armazenar o hash da senha. |
| | `telefone` | `text` | Obrigatório. |
| | `nome` | `text` | Obrigatório. |
| | `cidade` | `text` | Obrigatório. Único campo de endereço do usuário. |
| | `perfil` | `text` | Obrigatório. Valores permitidos: `MUSICO`, `CONTRATANTE`, `ADMIN`. |
| `bandas` | `id` | `bigint` | PK |
| | `nome` | `text` | Obrigatório. Bandas distintas podem ter o mesmo nome. |
| | `cidade` | `text` | Único campo de endereço da banda. |
| `vinculos_banda` | `banda_id` | `bigint` | FK para `bandas`. Parte da PK composta. |
| | `usuario_id` | `bigint` | FK para `usuarios`. Parte da PK composta. |
| | `papel` | `text` | Obrigatório. Valores permitidos: `RESPONSAVEL`, `CO_LIDER`, `INTEGRANTE`. |

Os membros da banda vêm de `vinculos_banda`. As músicas e os ensaios apontam para a banda por `banda_id`. O criador recebe o papel de responsável ao cadastrar a banda. Um índice único parcial em `vinculos_banda(banda_id)` para o papel `RESPONSAVEL` garante no máximo um responsável por banda. A transferência troca os papéis em uma única transação. O backend bloqueia a saída do responsável e a exclusão da sua conta enquanto houver banda que ainda precise de transferência. O sucessor precisa ser outro integrante da banda.

O perfil de acesso pertence à conta. O papel na banda pertence ao vínculo. CPF, telefone e cidade são obrigatórios para músicos, contratantes e administradores. As duas contas com perfil `ADMIN` são criadas pela equipe e o cadastro público aceita somente os perfis de músico e contratante.

## Convites e solicitações

| Tabela | Campo | Tipo no PostgreSQL | Regra |
| --- | --- | --- | --- |
| `entradas_banda` | `id` | `bigint` | PK |
| | `banda_id` | `bigint` | Obrigatório. FK para `bandas`. |
| | `usuario_id` | `bigint` | Obrigatório. FK para `usuarios`. Identifica o músico que pediu entrada ou recebeu o convite. |
| | `criada_por_id` | `bigint` | Obrigatório. FK para `usuarios`. Identifica quem abriu a solicitação ou o convite. |
| | `tipo` | `text` | Obrigatório. `SOLICITACAO` ou `CONVITE`. |
| | `estado` | `text` | Obrigatório. `PENDENTE`, `ACEITA` ou `RECUSADA`. |
| | `criada_em` | `timestamptz` | Obrigatório. Momento de criação. |
| | `respondida_em` | `timestamptz` | Preenchido quando o convite ou a solicitação recebe resposta. |

1. **Solicitação de entrada.** O músico pede para entrar na banda. O responsável pode aprovar ou recusar o pedido.
2. **Convite.** O responsável seleciona um músico com conta existente e envia o convite. O convidado pode aceitar ou recusar.
3. **Aceite.** O backend confirma quem pode responder e, na mesma transação, marca a entrada como aceita e cria o vínculo como `INTEGRANTE`. A PK do vínculo impede cadastro duplicado.
4. **Pedidos simultâneos.** Um índice único parcial em `(banda_id, usuario_id)` para entradas pendentes mantém um único convite ou pedido aberto para o mesmo músico na mesma banda.

## Músicas e ensaios

| Tabela | Campo | Tipo no PostgreSQL | Regra |
| --- | --- | --- | --- |
| `musicas` | `id` | `bigint` | PK |
| | `banda_id` | `bigint` | Obrigatório. FK para `bandas`. |
| | `nome` | `text` | Obrigatório. |
| | `genero` | `text` | Obrigatório. |
| | `duracao_segundos` | `integer` | Obrigatório e maior que zero. |
| | `artistas` | `text[]` | Obrigatório. Lista com pelo menos um artista. |
| | `bpm` | `integer` | Obrigatório e maior que zero. |
| | `estado` | `text` | Obrigatório. `APRENDER`, `ENSAIAR` ou `PRONTA`. |
| | `observacao` | `text` | Opcional. |
| `ensaios` | `id` | `bigint` | PK |
| | `banda_id` | `bigint` | Obrigatório. FK para `bandas`. |
| | `inicio_em` | `timestamptz` | Obrigatório. Data e horário de início. |
| | `duracao_segundos` | `integer` | Obrigatório e maior que zero. |
| | `observacao` | `text` | Opcional. |
| | `estado` | `text` | Obrigatório. `EM_ABERTO` ou `CONCLUIDO`. |
| `musicas_ensaio` | `banda_id` | `bigint` | Obrigatório. Integra as duas FKs compostas abaixo. |
| | `ensaio_id` | `bigint` | Parte da PK composta com `musica_id`. |
| | `musica_id` | `bigint` | Parte da PK composta com `ensaio_id`. |
| | `posicao` | `integer` | Obrigatório, maior que zero e único em cada ensaio. |

Em `musicas_ensaio`, as FKs `(ensaio_id, banda_id)` e `(musica_id, banda_id)` apontam para pares únicos nas tabelas de ensaios e músicas. Assim, o próprio banco garante que a música pertence à banda do ensaio. A ordem pode mudar, e o histórico usa o ensaio concluído mais recente da música para calcular quando ela foi tocada pela última vez.

Quando a lista é definida no agendamento, a API salva as músicas escolhidas. Sem escolha manual, usa a quantidade desejada e a duração do ensaio para gerar a sugestão. A lista resultante é salva em `musicas_ensaio` com a ordem sugerida. Se a sugestão retornar menos músicas que o solicitado, o aplicativo informa essa diferença e permite editar a lista.

O horário ocupa o intervalo do início até o início mais a duração. A criação e a remarcação devem verificar sobreposições com ensaios em aberto da mesma banda ou de outra banda com integrante em comum. A checagem e a gravação precisam ser protegidas contra agendamentos simultâneos. A estratégia de concorrência será definida na implementação.

## Vitrine

| Tabela | Campo | Tipo no PostgreSQL | Regra |
| --- | --- | --- | --- |
| `vitrines` | `banda_id` | `bigint` | PK e FK para `bandas`. Permite no máximo uma vitrine por banda. |
| | `localidade` | `text` | Obrigatório na vitrine. Informação pública para contratantes autenticados. |
| | `telefone` | `text` | Obrigatório na vitrine. Número escolhido pela banda para receber contatos. |
| | `estilo_musical` | `text` | Obrigatório na vitrine. |
| `compromissos_publicos` | `id` | `bigint` | PK |
| | `vitrine_banda_id` | `bigint` | Obrigatório. FK para `vitrines(banda_id)`. |
| | `titulo` | `text` | Obrigatório. Nome divulgado na agenda. |
| | `inicio_em` | `timestamptz` | Obrigatório. Data e horário do compromisso. |
| | `descricao` | `text` | Opcional. Complemento para a divulgação. |

A vitrine publica o telefone e a cidade escolhidos para divulgação. O responsável cadastra os compromissos públicos diretamente na vitrine. A API consulta `compromissos_publicos` por data e horário para exibi-los aos contratantes autenticados. Os ensaios ficam em uma agenda interna.

## Alterações e exclusões

- Atualizações afetam apenas os campos solicitados.
- Excluir uma música remove as entradas correspondentes em `musicas_ensaio`. Excluir ou cancelar um ensaio remove a sua lista de músicas. O repertório permanece.
- Excluir uma banda remove vínculos, entradas, repertório, ensaios, vitrine e compromissos públicos. As contas dos integrantes são preservadas.
- Excluir uma conta remove os dados da conta, seus vínculos e entradas de banda associadas. A conta responsável precisa transferir cada banda antes de ser excluída.

