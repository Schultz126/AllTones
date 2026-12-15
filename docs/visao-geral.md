# AllTones --- Visão geral e funcionamento do aplicativo

**Documento de visão do produto**\
**Status:** proposta inicial para orientar o desenvolvimento\
**Projeto:** AllTones

## 1. Visão do produto

O AllTones é uma plataforma para aproximar músicos, bandas e
contratantes, reunindo em um único aplicativo a organização da atividade
musical e a descoberta de oportunidades.

O produto deve atender a três necessidades principais:

1.  **Organizar bandas:** administrar integrantes, repertórios, ensaios
    e agendas.
2.  **Encontrar oportunidades para tocar:** permitir que músicos
    encontrem bandas, e que bandas encontrem músicos para completar sua
    formação.
3.  **Encontrar bandas para contratar:** permitir que contratantes
    descubram bandas adequadas a eventos e entrem em contato com elas.

A experiência deve ser útil tanto para quem já participa de uma banda
quanto para músicos independentes que ainda procuram pessoas com quem
tocar.

## 2. Tipos de usuário

### 2.1. Músico

É a pessoa que utiliza o aplicativo para organizar sua atividade
musical. Pode:

- criar uma conta mesmo sem participar de uma banda;
- cadastrar informações sobre si, como instrumentos, estilos musicais
  e cidade;
- criar uma banda ou solicitar entrada em uma banda existente;
- participar de mais de uma banda, conforme as regras definidas para a
  versão em desenvolvimento;
- consultar ensaios, repertórios e compromissos das bandas das quais
  participa;
- procurar bandas que estejam abertas a novos integrantes;
- demonstrar interesse em oportunidades divulgadas por bandas.

O perfil do músico deve permitir que ele apresente suas habilidades e
preferências musicais. Informações como biografia, instrumentos, nível
de experiência, estilos, disponibilidade e links de apresentações podem
ser consideradas. Os campos definitivos ainda devem ser especificados
nos requisitos.

### 2.2. Responsável pela banda

É o músico que cria a banda ou recebe a transferência de
responsabilidade. Além das funções comuns de integrante, pode:

- editar as informações e a apresentação pública da banda;
- convidar músicos cadastrados;
- aceitar ou recusar solicitações de entrada;
- remover integrantes;
- conceder ou retirar o papel de co-líder;
- transferir a responsabilidade da banda;
- gerenciar o repertório e os ensaios;
- publicar compromissos na agenda pública;
- divulgar que a banda está procurando músicos.

### 2.3. Co-líder

É um integrante que recebe permissões adicionais do responsável. Na
primeira versão especificada, pode administrar o repertório e os
ensaios, mas não gerenciar integrantes nem editar a vitrine pública da
banda.

### 2.4. Contratante

É a pessoa ou organização que procura bandas para apresentações. Deve
poder:

- criar uma conta de contratante;
- pesquisar e consultar bandas disponíveis na vitrine;
- filtrar bandas por cidade e estilo musical;
- visualizar informações públicas, como descrição, estilos, telefone e
  agenda de apresentações;
- entrar em contato diretamente com a banda para negociar uma
  contratação.

Na primeira versão documentada, o contato e a negociação acontecem
diretamente entre contratante e banda, fora do aplicativo. O AllTones
não intermedeia pagamentos nessa etapa.

### 2.5. Administração do AllTones

A equipe responsável pela plataforma possui duas contas administrativas
internas. Essas contas têm acesso global para gerenciar usuários,
bandas, vínculos, repertórios, ensaios e vitrines.

## 3. Funcionamento geral

Após criar uma conta e entrar no aplicativo, o usuário deve visualizar
as funcionalidades compatíveis com seu perfil e suas permissões.

O músico deve encontrar uma área pessoal, suas bandas e as oportunidades
de descoberta. O responsável pela banda deve ter acesso às ferramentas
de administração da banda. O contratante deve ter acesso à área de busca
e consulta de bandas.

Uma mesma pessoa pode exercer mais de um papel no produto. Por exemplo,
um músico pode também ser responsável por uma banda. As permissões devem
ser verificadas de acordo com a ação e o contexto, e não apenas pelo
tipo geral de conta.

## 4. Gestão de bandas

Cada banda deve possuir uma página própria com suas informações e
ferramentas de organização.

### 4.1. Cadastro da banda

O responsável informa os dados básicos da banda, como:

- nome;
- cidade;
- descrição;
- estilos musicais;
- telefone ou outro canal de contato;
- imagem de perfil ou identidade visual, caso esse recurso seja
  adotado.

Ao criar a banda, o usuário passa a ser seu responsável e primeiro
integrante.

### 4.2. Integrantes e convites

O responsável pode convidar músicos que já possuam cadastro no AllTones.
Também pode analisar solicitações de músicos interessados em entrar na
banda.

O aplicativo deve deixar claro o estado de cada convite ou solicitação,
por exemplo: pendente, aceito ou recusado. Quando o convite é aceito ou
a solicitação aprovada, o vínculo entre músico e banda é criado.

O responsável pode promover integrantes a co-líderes, remover
integrantes e transferir a responsabilidade da banda. Um responsável não
pode simplesmente abandonar a banda: antes disso, deve transferir a
função para outro integrante.

### 4.3. Repertório

Cada banda mantém seu próprio repertório. Uma música deve possuir, no
mínimo, informações como:

- nome;
- gênero;
- duração;
- artistas;
- BPM;
- estado de preparação.

Os estados previstos são:

- **Aprender:** música ainda em fase inicial de aprendizado;
- **Ensaiar:** música que precisa ser praticada;
- **Pronta:** música que a banda já consegue executar.

O responsável e os co-líderes podem cadastrar, editar e excluir músicas.
Todos os integrantes podem consultar o repertório.

A primeira versão utiliza repertórios independentes por banda. Um
catálogo compartilhado de músicas pode ser desenvolvido futuramente.

## 5. Organização dos ensaios

O módulo de ensaios deve facilitar o planejamento e evitar conflitos de
horário.

### 5.1. Agendamento

O responsável ou um co-líder pode criar um ensaio informando:

- data;
- horário de início;
- duração;
- músicas selecionadas;
- observações opcionais.

O ensaio começa com o estado **Em aberto**. Caso seja concluído, seu
estado passa para **Concluído**. Se for cancelado, deve ser removido da
agenda e deixar de bloquear o horário.

### 5.2. Verificação de disponibilidade

Antes de confirmar um ensaio, o sistema verifica se existe conflito:

- com outro ensaio da mesma banda;
- com ensaios de outras bandas que tenham integrantes em comum.

A verificação considera o intervalo completo do compromisso, do horário
de início até o horário de término. Dois ensaios podem ser consecutivos,
desde que um termine exatamente quando o outro começa.

Quando houver conflito, o aplicativo deve informar que o horário não
está disponível, sem revelar informações privadas de outras bandas.

### 5.3. Sugestão automática de músicas

Se o responsável não escolher as músicas manualmente, poderá informar
quantas deseja ensaiar. O sistema deve sugerir uma lista considerando a
duração total disponível.

A sugestão deve:

1.  utilizar músicas nos estados **Pronta** e **Ensaiar**;
2.  excluir músicas no estado **Aprender**;
3.  priorizar músicas que estão há mais tempo sem serem tocadas;
4.  considerar músicas que nunca foram tocadas antes das que já foram;
5.  buscar, quando possível, metade das músicas em cada estado elegível;
6.  respeitar o tempo total disponível, sem ultrapassá-lo.

O responsável ou co-líder pode ajustar a lista sugerida e alterar a
ordem das músicas. A seleção e a ordem devem permanecer salvas no
ensaio.

### 5.4. Histórico

Os integrantes podem consultar os ensaios concluídos. Ao concluir um
ensaio, as músicas presentes na lista passam a ser consideradas tocadas
naquela data, influenciando as próximas sugestões.

## 6. Descoberta de bandas e oportunidades para músicos

Este é um dos eixos centrais da proposta do AllTones: ajudar músicos a
encontrar pessoas e projetos musicais com os quais possam tocar.

O aplicativo deve oferecer uma área de descoberta de bandas. Nela, o
músico poderá pesquisar por critérios como:

- cidade ou região;
- estilo musical;
- instrumentos ou funções procuradas;
- disponibilidade para ensaios;
- bandas que estejam aceitando novos integrantes.

Cada banda poderá manter uma apresentação com nome, descrição, cidade,
estilos musicais e informações sobre sua formação. Quando estiver
procurando integrantes, poderá publicar uma oportunidade informando qual
instrumento ou função deseja preencher e outras condições relevantes.

O músico poderá consultar essas oportunidades e demonstrar interesse. A
banda deverá conseguir analisar os perfis dos interessados e decidir se
deseja iniciar uma conversa, convidá-los ou encerrar a oportunidade.

O fluxo desejado é:

1.  A banda publica que procura um novo integrante.
2.  O músico encontra a oportunidade por meio da busca ou dos filtros.
3.  O músico consulta as informações da banda e da vaga.
4.  O músico demonstra interesse e apresenta seu perfil.
5.  A banda analisa o interessado e pode iniciar contato.
6.  Se houver acordo, o responsável envia um convite para integrar a
    banda.
7.  O músico aceita ou recusa o convite.

Também deve ser possível que o músico encontre bandas sem que elas
tenham publicado uma vaga específica. Nesse caso, poderá consultar as
informações públicas e manifestar interesse, caso a banda permita esse
tipo de contato.

**Observação de escopo:** a descoberta de bandas por músicos e a
publicação de vagas são funcionalidades da visão do produto, mas não
aparecem como requisitos funcionais definidos no documento de requisitos
atual. Antes da implementação, devem ser detalhadas e incorporadas
formalmente aos requisitos, às permissões e ao modelo de dados.

## 7. Vitrine de bandas para contratantes

O AllTones também deve funcionar como uma vitrine para bandas que
desejam conseguir apresentações.

O contratante autenticado poderá pesquisar bandas e consultar suas
páginas públicas. A busca deve permitir encontrar opções relevantes por
localidade e estilo musical.

A página pública da banda deve apresentar, conforme os dados
cadastrados:

- nome e descrição;
- cidade;
- estilos musicais;
- telefone ou canal de contato;
- agenda pública de apresentações;
- outros materiais de divulgação que venham a ser definidos, como
  fotos, vídeos e links externos.

O responsável pela banda administra as informações da vitrine e os
compromissos da agenda pública.

### 7.1. Agenda pública e agenda interna

É importante manter as duas agendas separadas:

- **Agenda interna:** contém ensaios e informações de organização,
  acessíveis aos integrantes e à administração.
- **Agenda pública:** apresenta compromissos divulgados pela banda,
  como shows e apresentações, acessíveis aos contratantes
  autenticados.

Um ensaio não deve aparecer automaticamente na vitrine pública.

### 7.2. Contato e contratação

Na primeira versão, o contratante consulta o telefone disponibilizado
pela banda e negocia diretamente com seus responsáveis. O aplicativo
apresenta as informações, mas não precisa gerenciar propostas, contratos
ou pagamentos.

A intermediação de pagamentos e a cobrança de recursos da plataforma
ficam para etapas futuras.

## 8. Administração e segurança

O sistema deve proteger os dados e garantir que cada usuário acesse
somente as informações e operações permitidas.

As regras de permissão devem ser aplicadas pelo backend, mesmo quando a
interface não exibir determinada ação. Não basta esconder um botão no
aplicativo.

Entre os cuidados necessários estão:

- autenticação para acessar funções privadas;
- verificação de permissões em cada operação;
- proteção das credenciais;
- confirmação antes de exclusões e cancelamentos;
- validação de conflitos de agenda no servidor;
- preservação da integridade dos vínculos entre contas, bandas,
  repertórios e ensaios;
- registro de operações administrativas para auditoria.

As exclusões previstas para a primeira versão são definitivas,
respeitando as regras de dependência de cada registro.

## 9. Modelo de navegação sugerido

A organização das telas pode seguir uma estrutura semelhante a esta:

### Área do músico

- **Início:** resumo das bandas, próximos ensaios e oportunidades
  relevantes.
- **Minhas bandas:** lista das bandas das quais participa.
- **Descobrir bandas:** busca por bandas e oportunidades para novos
  integrantes.
- **Meu perfil:** instrumentos, estilos, cidade e informações
  pessoais.
- **Convites e solicitações:** acompanhamento das entradas em bandas.

### Área da banda

- **Visão geral:** informações da banda e próximos compromissos.
- **Integrantes:** membros, convites, solicitações e permissões.
- **Repertório:** músicas e seus estados.
- **Ensaios:** agendamento, organização, disponibilidade e histórico.
- **Oportunidades:** publicação e gerenciamento de vagas para músicos.
- **Vitrine:** apresentação pública e agenda de shows.

### Área do contratante

- **Descobrir bandas:** pesquisa e filtros.
- **Página da banda:** informações, estilos, localidade e agenda
  pública.
- **Contato:** acesso ao canal disponibilizado pela banda.

Essa estrutura é uma sugestão funcional. A disposição final das telas e
a navegação devem ser definidas durante o desenvolvimento da interface.

## 10. Etapas de desenvolvimento

Para manter o projeto viável, recomenda-se dividir o desenvolvimento em
etapas.

### Etapa 1 --- Núcleo de gestão musical

- cadastro e autenticação;
- criação e gerenciamento de bandas;
- integrantes, convites e permissões;
- cadastro e organização de repertórios;
- agendamento de ensaios;
- verificação de conflitos;
- sugestão automática de músicas;
- histórico de ensaios.

### Etapa 2 --- Vitrine e contratação

- perfil público da banda;
- agenda pública;
- cadastro de contratantes;
- busca e filtros de bandas;
- consulta das informações e contato direto.

### Etapa 3 --- Descoberta e formação de bandas

- perfis musicais mais completos;
- busca de bandas por músicos;
- publicação de vagas por bandas;
- manifestação de interesse;
- análise de candidatos e convites;
- filtros por instrumentos, estilos e disponibilidade.

### Etapa 4 --- Expansões futuras

- planos e assinaturas;
- cobrança por recursos da plataforma;
- pagamentos integrados;
- catálogo compartilhado de músicas;
- ferramentas adicionais de divulgação e comunicação.

A ordem pode ser ajustada conforme as prioridades dos desenvolvedores,
mas as funcionalidades de cada etapa devem ser especificadas antes de
serem tratadas como parte da versão correspondente.

## 11. Diretrizes de produto

Durante o desenvolvimento, algumas diretrizes devem orientar as
decisões:

1.  **A banda é o centro da organização musical:** repertório, ensaios e
    integrantes devem estar associados a uma banda.
2.  **O músico não precisa pertencer a uma banda:** o aplicativo também
    deve ser útil para quem está procurando onde tocar.
3.  **As permissões precisam ser claras:** responsável, co-líder e
    integrante possuem capacidades diferentes.
4.  **A privacidade deve ser preservada:** informações internas da banda
    não devem ser expostas na vitrine.
5.  **A agenda deve ser confiável:** conflitos precisam ser verificados
    no backend.
6.  **A descoberta deve aproximar pessoas:** músicos precisam encontrar
    bandas e bandas precisam encontrar músicos.
7.  **A contratação deve ser simples:** contratantes devem conseguir
    encontrar bandas adequadas e entrar em contato sem etapas
    desnecessárias.
8.  **O escopo deve ser controlado:** funcionalidades futuras não devem
    ser confundidas com requisitos já definidos para a primeira versão.

## 12. Relação com a documentação técnica

Este documento apresenta a visão geral de funcionamento e a direção do
produto. Ele deve ser lido em conjunto com os documentos técnicos do
projeto:

- `requisitos.md`: requisitos funcionais, critérios de aceite,
  permissões e regras de negócio;
- `diagramas.md`: arquitetura inicial e modelo conceitual;
- `modelo-logico.md`: estrutura das tabelas, campos e relacionamentos
  do banco de dados.

Quando uma funcionalidade descrita nesta visão ainda não estiver
especificada nos requisitos, ela deve ser tratada como proposta, e não
como comportamento já implementado ou regra já aprovada.
