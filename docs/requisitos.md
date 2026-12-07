# AllTones — Requisitos do sistema

Versão 0.4. Escopo da primeira versão e decisões para etapas futuras.

## 1. Escopo

A primeira versão permite que músicos gerenciem bandas, repertórios e ensaios. Contratantes autenticados consultam a vitrine e entram em contato pelo telefone da banda. A negociação e qualquer pagamento por um show ocorrem diretamente entre as partes, fora do AllTones.

Planos, cobrança pelos recursos do AllTones e integração com provedor de pagamentos ficam para uma etapa posterior. Para a primeira versão, a vitrine funciona sem cobrança e o vínculo com várias bandas fica disponível sem plano, de modo a atender à regra de conflito de agenda entre bandas.

## 2. Papéis e permissões

As permissões de criador, co-líder e integrante são avaliadas por banda. As duas contas administrativas da equipe têm acesso global.

| Ação | Criador ou responsável atual | Co-líder | Integrante |
| --- | --- | --- | --- |
| Convidar integrantes, gerenciar solicitações de entrada, aprovar entradas e remover integrantes | Sim | | |
| Conceder ou retirar acesso de co-líder | Sim | | |
| Transferir a responsabilidade da banda para um integrante | Sim | | |
| Cadastrar, editar e excluir músicas do repertório | Sim | Sim | |
| Agendar, editar, concluir ou cancelar ensaios e organizar a lista de músicas | Sim | Sim | |
| Consultar repertório, agenda interna e histórico da banda | Sim | Sim | Sim |
| Editar a vitrine e gerenciar a agenda pública | Sim | | |
| Excluir a banda | Sim | | |
| Sair da banda por conta própria | Após transferir | Sim | Sim |

O criador assume a responsabilidade no cadastro da banda. Após uma transferência, as permissões de responsável passam para o integrante escolhido. Para sair ou excluir a conta, quem estiver responsável deve primeiro transferir o papel para outro integrante da banda. Se a conta for responsável por mais de uma banda, deve transferir o papel em todas antes de excluir a conta.

## 3. Requisitos funcionais

### 3.1. Contas e bandas

| ID | Requisito | Critério de aceite |
| --- | --- | --- |
| RF-01 | Cadastrar contas de músicos e contratantes. | O cadastro exige CPF, telefone e cidade em ambos os perfis. A cidade é o único campo de endereço. |
| RF-02 | Autenticar usuários. | O usuário consegue entrar e sair. A API exige autenticação nas funções privadas e na vitrine para contratantes. |
| RF-03 | Permitir conta sem banda. | O músico consegue acessar sua conta antes de criar ou ingressar em uma banda e depois de sair da última. |
| RF-04 | Excluir conta. | Após confirmação, a conta e seus vínculos e dados próprios são removidos. Antes de excluir uma conta responsável por alguma banda, a API exige que a responsabilidade seja transferida em cada uma delas. |
| RF-05 | Cadastrar banda. | Ao salvar o cadastro, o músico passa a ser integrante e responsável pela banda criada. A cidade é o único campo de endereço da banda. |
| RF-06 | Gerenciar entradas na banda. | Somente o responsável pode convidar músicos já cadastrados ou responder a solicitações de entrada. Quando um músico aceita o convite, ou quando o responsável aprova a solicitação, é criado o vínculo de integrante. |
| RF-09 | Excluir banda. | O responsável ou um administrador da plataforma consegue excluir a banda após confirmação. São removidos os dados próprios da banda, como vínculos, repertório, ensaios e vitrine. |
| RF-28 | Gerenciar integrantes e co-líderes. | O responsável consegue remover integrantes e conceder ou retirar o papel de co-líder. Uma mudança de papel passa a valer nas próximas operações. |
| RF-29 | Transferir a responsabilidade da banda. | Ao confirmar a transferência para um integrante, o sistema atualiza quem pode executar as operações reservadas ao responsável. |
| RF-30 | Sair da banda. | Qualquer integrante pode encerrar o próprio vínculo. O responsável precisa transferir o papel para outro integrante antes de sair. Após a saída, o acesso aos dados privados da banda é revogado. |

### 3.2. Repertório

| ID | Requisito | Critério de aceite |
| --- | --- | --- |
| RF-10 | Cadastrar músicas no repertório da banda. | A música é cadastrada pela própria banda, com nome, gênero, duração, artistas e BPM. Seu estado é **Aprender**, **Ensaiar** ou **Pronta**. |
| RF-11 | Consultar as músicas da banda. | Integrantes conseguem listar as músicas e consultar seus campos e estado. |
| RF-12 | Editar músicas do repertório. | O criador ou co-líder consegue atualizar os campos ou o estado de uma música. Os demais campos são preservados. |
| RF-13 | Excluir música do repertório. | Depois da confirmação, a música e suas referências em sugestões e listas de ensaio são removidas. Os ensaios e suas demais músicas continuam registrados. |
| RF-14 | Filtrar o repertório. | Os filtros restringem a listagem, podem ser removidos e exibem um estado vazio quando não há resultados. Os filtros da primeira versão ainda serão escolhidos. |

Cada banda mantém seu próprio repertório e os estados de suas músicas. O catálogo compartilhado fica para uma versão futura.

### 3.3. Ensaios

| ID | Requisito | Critério de aceite |
| --- | --- | --- |
| RF-15 | Agendar ensaio com data, horário de início, duração, lista de músicas e observação opcional. | O criador ou co-líder consegue registrar o ensaio em estado **Em aberto**. Se não selecionar músicas, informa a quantidade desejada e o sistema gera e salva a lista sugerida com base na duração do ensaio. A API rejeita horários conflitantes com a própria banda ou com ensaios de outra banda de qualquer integrante. |
| RF-16 | Sugerir músicas automaticamente para o ensaio. | A partir da quantidade de músicas e do tempo disponível, o sistema monta uma sugestão conforme a seção 5. |
| RF-17 | Alterar a seleção de músicas do ensaio. | O criador ou co-líder consegue adicionar e retirar músicas do repertório da banda e usar ou ajustar a sugestão recebida. |
| RF-18 | Alterar a ordem das músicas. | A ordem escolhida continua a mesma ao reabrir o ensaio. |
| RF-19 | Cancelar ensaio. | Após confirmação, o ensaio é removido da agenda e deixa de bloquear o horário. |
| RF-20 | Consultar histórico de ensaios. | Integrantes conseguem consultar ensaios concluídos e seus dados atuais. Quando uma música é excluída, ela também some da lista do ensaio histórico. |
| RF-31 | Concluir um ensaio. | O criador ou co-líder consegue mudar o estado de **Em aberto** para **Concluído**. As músicas da lista passam a contar como tocadas na data do ensaio para as próximas sugestões. |

Cada horário reservado vai do início ao início mais a duração. A checagem usa a sobreposição desses intervalos, tanto no cadastro quanto ao editar o horário ou a duração. Ensaios consecutivos podem compartilhar a hora de término e início. Exemplo: um ensaio das 19h às 20h impede outro às 19h30 para a mesma banda ou um integrante em comum. Um ensaio às 20h pode ser agendado.

Os estados são **Em aberto** e **Concluído**. Como o cancelamento não é um terceiro estado, a proposta para a primeira versão é remover o ensaio cancelado e liberar o horário.

### 3.4. Vitrine

| ID | Requisito | Critério de aceite |
| --- | --- | --- |
| RF-21 | Exibir a vitrine para contratantes autenticados. | O contratante consegue consultar a localidade, o telefone, o estilo musical e a agenda pública da banda após fazer login. O telefone exibido é o canal de contato para negociar diretamente com a banda. |
| RF-32 | Gerenciar os compromissos da agenda pública. | O responsável cadastra, edita e remove compromissos da vitrine. Cada compromisso tem título, data e horário, com descrição opcional. A vitrine lista os compromissos por data e horário para contratantes autenticados. |

A agenda da vitrine reúne compromissos que o responsável cadastra para divulgação, como shows e apresentações. Os ensaios e seus detalhes ficam na agenda interna, acessível aos integrantes e à equipe administrativa.

### 3.5. Administração da plataforma

| ID | Requisito | Critério de aceite |
| --- | --- | --- |
| RF-26 | Disponibilizar exatamente duas contas administrativas internas. | A equipe cria as duas contas fora do cadastro público. A criação exige CPF, telefone e cidade de cada administrador. Somente essas contas têm acesso às funções administrativas globais. |
| RF-27 | Permitir a gestão global da plataforma. | As duas contas possuem as mesmas permissões para consultar e gerenciar contas, bandas, vínculos, repertórios, ensaios e vitrines. As operações administrativas funcionam independentemente do vínculo com uma banda. |

## 4. Regras de alteração e exclusão

- Uma edição altera somente os campos solicitados. Os demais campos e registros associados são preservados.
- A exclusão é definitiva. O sistema remove o registro e seus dados dependentes, sem guardar versões antigas ou cópias no histórico do aplicativo.
- A remoção alcança os dados do item excluído. Excluir uma banda remove os seus vínculos e compromissos públicos, preservando as contas dos integrantes. Excluir uma música remove suas referências, preservando o ensaio e suas demais músicas. Excluir uma conta remove seus dados pessoais e vínculos, preservando os dados compartilhados da banda. Se a conta responder por uma banda, a transferência deve acontecer antes da exclusão.

## 5. Sugestão automática de músicas

1. Receber a quantidade de músicas solicitada e o tempo total disponível.
2. Usar somente músicas da banda nos estados **Pronta** e **Ensaiar**. Músicas em **Aprender** ficam de fora em todos os casos.
3. Priorizar, dentro de cada estado, as músicas que estão há mais tempo sem tocar. A referência é o ensaio concluído mais recente que incluiu a música. Para a primeira versão, músicas que nunca foram tocadas entram antes das que já foram.
4. Buscar metade das músicas em **Pronta** e metade em **Ensaiar**. Para uma quantidade ímpar, a vaga extra é de **Pronta**. Se faltarem músicas em **Ensaiar** que caibam no tempo disponível, completar a seleção com músicas em **Pronta**.
5. Selecionar músicas distintas respeitando o total de duração. Dentro dessas regras, tentar atingir a quantidade pedida, manter a proporção desejada e priorizar as mais antigas. Se o repertório elegível ou o tempo só comportar uma lista menor, retornar a quantidade possível e informar o motivo.

| Cenário | Resultado esperado |
| --- | --- |
| 6 músicas, com repertório e tempo suficientes | 3 em **Pronta** e 3 em **Ensaiar**, priorizando as há mais tempo sem tocar. |
| 6 músicas e apenas 1 em **Ensaiar** que cabe no tempo | 1 em **Ensaiar** e até 5 em **Pronta**. |
| 5 músicas, com repertório e tempo suficientes | 3 em **Pronta** e 2 em **Ensaiar**. |
| Uma música em **Aprender** é a única que cabe no tempo restante | A música fica fora da sugestão. |
| Nenhuma combinação elegível alcança a quantidade pedida no tempo disponível | A sugestão retorna a quantidade possível sem ultrapassar o tempo. |

A regra informada prevê completar vagas de **Ensaiar** com **Pronta**. Para esta versão do documento, a falta de músicas **Prontas** pode resultar em uma lista menor. A possibilidade de completar no sentido inverso fica para validação.

## 6. Requisitos não funcionais

| ID | Categoria | Requisito e verificação |
| --- | --- | --- |
| RNF-01 | Usabilidade | Usar ações com rótulos claros e orientar o usuário em telas vazias e erros de preenchimento. Verificar nos fluxos de cadastro, banda e ensaio. |
| RNF-02 | Prevenção de erros | Confirmar exclusões e cancelamentos. Em conflitos de agenda, informar que o horário está indisponível sem expor os detalhes privados de outra banda. |
| RNF-03 | Controle de acesso | A API valida identidade e permissões de cada operação. Verificar a separação entre contas comuns, contratantes, papéis de banda e as duas contas administrativas. |
| RNF-04 | Proteção de dados | Armazenar credenciais com segurança e manter segredos fora do código versionado. |
| RNF-05 | Integridade | Preservar as regras de horário e os vínculos mesmo com operações simultâneas. Verificar que duas solicitações concorrentes por um horário incompatível não podem ambas ser aceitas. |
| RNF-08 | Acessibilidade | Usar rótulos compreensíveis, contraste legível e estados que não dependam só de cor. Os critérios de validação para distribuição serão definidos depois. |
| RNF-10 | Backend | Implementar a API em Python com FastAPI. |
| RNF-11 | Banco | Usar PostgreSQL como banco principal. |
| RNF-12 | Aplicativo | Desenvolver o frontend em React Native e usar Expo Go no desenvolvimento. |
| RNF-13 | Manutenibilidade | Documentar a configuração e execução dos componentes quando forem implementados. |
| RNF-14 | Auditoria administrativa | Registrar quem executou uma alteração administrativa, quando e sobre qual registro. A auditoria não guarda versões dos dados e segue as regras de exclusão definitiva. |

Metas de desempenho (RNF-07), disponibilidade, backup e recuperação (RNF-09), plataformas suportadas e critérios de distribuição serão definidos quando o aplicativo estiver pronto para ser distribuído.

## 7. Etapas futuras

| Itens | Escopo adiado |
| --- | --- |
| RF-07 e RF-08 | Limitar o plano gratuito a uma banda e habilitar múltiplos vínculos em plano pago. |
| RF-22 e RF-23 | Cobrar pelo uso da vitrine e pela participação em várias bandas. |
| RF-24, RF-25 e RNF-06 | Implementar os pagamentos do AllTones, a validação de confirmações e a liberação de recursos conforme a contratação. Definir preços, limites, mudanças de plano e provedor nessa etapa. |
| Catálogo compartilhado | Permitir reaproveitar músicas entre bandas, mantendo os dados próprios de cada repertório. |

## 8. Pontos a validar durante o desenvolvimento

- Escolher os filtros iniciais do repertório.
- Confirmar o tratamento de quantidades ímpares, músicas nunca tocadas e falta de músicas prontas nas sugestões.
