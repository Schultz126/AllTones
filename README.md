# AllTones

Aplicativo para organizar bandas, repertórios e ensaios e apresentar o trabalho das bandas a contratantes.

## Primeira versão

- Cadastro e login de músicos e contratantes. Músicos podem usar a conta mesmo sem banda.
- Gestão de integrantes pelo criador da banda, com opção de promover integrantes a co-líder.
- Cadastro, consulta, edição, exclusão e filtros de músicas no repertório de cada banda.
- Agendamento de ensaios com verificação de disponibilidade dos integrantes, seleção e ordenação de músicas, cancelamento e histórico.
- Sugestões automáticas de músicas com base na quantidade desejada, no tempo disponível e nas músicas há mais tempo sem tocar.
- Vitrine para contratantes autenticados, com localidade, telefone, estilo musical e agenda pública da banda. O contato e o acerto são feitos diretamente entre as partes.
- Duas contas administrativas internas com acesso à gestão de toda a plataforma.

## Tecnologias

| Camada | Tecnologia |
| --- | --- |
| Backend e API | Python com FastAPI |
| Banco de dados | PostgreSQL |
| Aplicativo | React Native |
| Desenvolvimento no celular | Expo Go |

O aplicativo consome a API FastAPI. O backend aplica as regras de negócio e persiste os dados no PostgreSQL.

## Etapas futuras

Os planos, a cobrança pela vitrine e pela participação em várias bandas, os pagamentos do AllTones e o catálogo compartilhado de músicas ficam para etapas posteriores. O desenvolvimento inicial inclui a vitrine e o cadastro de repertório por banda.

## Documentação

Consulte os [requisitos do sistema](docs/requisitos.md) para os critérios de aceite, as permissões, as regras de agenda e o funcionamento das sugestões.
Os [diagramas do software](docs/diagramas.md) mostram a arquitetura da primeira versão e as relações entre os dados.

O [modelo lógico do banco](docs/modelo-logico.md) detalha as tabelas, os campos e as regras para o PostgreSQL.

## Executando o projeto

O repositório está na etapa de documentação. As instruções de instalação e execução serão adicionadas com a implementação do backend e do aplicativo.
